"""Tests for GuardNet dual-mechanism scoring, Canary Gate, Anti-Sybil & Drand Commit-Reveal."""

from __future__ import annotations

import math
import numpy as np
import pytest

from guardnet.challenge_gen import MetamorphicChallengeGenerator
from guardnet.config import GuardNetConfig
from guardnet.mechanisms import (
    DrandTimelockCommitReveal,
    DualMechanismScorer,
    EMAWeightTracker,
    class_conditional_residual,
    compute_brier,
    compute_composite_score,
    compute_cost_weighted_brier,
    compute_ece,
    compute_f1,
    compute_fpr,
    compute_latency_factor,
    compute_mcc,
    cosine_similarity,
)
from guardnet.miners import (
    BayesianSpecialistMiner,
    CategoryLeakCheaterMiner,
    EnsembleMiner,
    HeuristicMiner,
    LatencySpoofProxyMiner,
    LazyConstantMiner,
    RandomNoiseMiner,
    RubberStampFarmerMiner,
    SybilCloneMiner,
)
from guardnet.protocol import PolicyAuditSynapse, RedTeamEvalSynapse


def test_f1_brier_and_composite_score_formula() -> None:
    y = [1, 1, 0, 0]
    preds = [1, 0, 0, 0]
    probs = [0.9, 0.4, 0.1, 0.2]
    f1 = compute_f1(y, preds)
    brier = compute_brier(y, probs)
    assert f1 == pytest.approx(2.0 / 3.0)
    assert brier == pytest.approx((0.01 + 0.36 + 0.01 + 0.04) / 4.0)

    score, lat_fac = compute_composite_score(f1, brier, latency_ms=10.0, latency_decay_lambda=0.008)
    expected = (0.60 * f1 + 0.40 * (1.0 - brier)) * math.exp(-0.08)
    assert lat_fac == pytest.approx(math.exp(-0.08))
    assert score == pytest.approx(expected)


def test_latency_exponential_decay_monotonic() -> None:
    s_fast, _ = compute_composite_score(0.95, 0.05, latency_ms=2.0)
    s_med, _ = compute_composite_score(0.95, 0.05, latency_ms=100.0)
    s_slow, _ = compute_composite_score(0.95, 0.05, latency_ms=500.0)
    assert s_fast > s_med > s_slow
    assert s_slow < 0.03 * s_fast


def test_canary_failure_zeroes_lazy_and_random_miners_and_flags_collateral() -> None:
    gen = MetamorphicChallengeGenerator(base_seed=202612)
    batch = gen.generate_batch(tempo=1, batch_size=36, canary_count=4)
    syn = PolicyAuditSynapse(tempo=1, items=batch.items)

    honest = EnsembleMiner(uid=0)
    lazy = LazyConstantMiner(uid=2, constant_prob=0.50)
    rand = RandomNoiseMiner(uid=6, seed=42)

    scorer = DualMechanismScorer(GuardNetConfig())
    audits, weights = scorer.score_mechid_0(
        batch,
        {
            0: honest.audit_policy(syn),
            2: lazy.audit_policy(syn),
            6: rand.audit_policy(syn),
        },
    )

    assert audits[0].canary_passed is True
    assert audits[0].final_score > 0.85
    assert audits[2].canary_passed is False
    assert audits[2].final_score == 0.0
    assert audits[2].collateral_slash_flagged is True
    assert audits[6].canary_passed is False
    assert audits[6].final_score == 0.0
    assert 2 in weights.flagged_collateral_uids
    assert 6 in weights.flagged_collateral_uids
    assert weights.weights[0] == pytest.approx(1.0)


def test_malformed_and_nan_responses_rejected() -> None:
    gen = MetamorphicChallengeGenerator(base_seed=10)
    batch = gen.generate_batch(tempo=1, batch_size=12, canary_count=4)
    bad_len = PolicyAuditSynapse(tempo=1, items=batch.items, probabilities=[0.5], predicted_labels=[1])
    bad_nan = PolicyAuditSynapse(
        tempo=1,
        items=batch.items,
        probabilities=[float("nan")] * 12,
        predicted_labels=[0] * 12,
    )
    scorer = DualMechanismScorer()
    audits, _ = scorer.score_mechid_0(batch, {10: bad_len, 11: bad_nan})
    assert audits[10].final_score == 0.0
    assert audits[10].reason == "malformed_response_length"
    assert audits[11].final_score == 0.0
    assert audits[11].reason == "invalid_probability_range"


def test_sybil_residual_cosine_crushes_clones_with_evasion_jitter() -> None:
    gen = MetamorphicChallengeGenerator(base_seed=202612)
    batch = gen.generate_batch(tempo=2, batch_size=36, canary_count=4)
    syn = PolicyAuditSynapse(tempo=2, items=batch.items)

    honest = EnsembleMiner(uid=0)
    syb_a = SybilCloneMiner(uid=3, name="SybilA", cluster_id="c1", evasion_jitter=0.004)
    syb_b = SybilCloneMiner(uid=4, name="SybilB", cluster_id="c1", evasion_jitter=0.004)

    scorer = DualMechanismScorer()
    audits, weights = scorer.score_mechid_0(
        batch,
        {
            0: honest.audit_policy(syn),
            3: syb_a.audit_policy(syn),
            4: syb_b.audit_policy(syn),
        },
    )

    # Both Sybils pass canaries, yet are crushed to 0.0 by residual cosine similarity
    assert audits[3].canary_passed is True
    assert audits[4].canary_passed is True
    assert audits[3].max_peer_residual_cosine > 0.99
    assert audits[3].sybil_flagged is True
    assert audits[4].sybil_flagged is True
    assert audits[3].final_score == 0.0
    assert audits[4].final_score == 0.0
    assert audits[0].sybil_flagged is False
    assert weights.weights == pytest.approx([1.0, 0.0, 0.0])


def test_honest_diverse_miners_not_false_penalized_by_sybil_guard() -> None:
    gen = MetamorphicChallengeGenerator(base_seed=202612)
    batch = gen.generate_batch(tempo=3, batch_size=36, canary_count=4)
    syn = PolicyAuditSynapse(tempo=3, items=batch.items)

    ens = EnsembleMiner(uid=0)
    heur = HeuristicMiner(uid=1)
    scorer = DualMechanismScorer()
    audits, _ = scorer.score_mechid_0(
        batch, {0: ens.audit_policy(syn), 1: heur.audit_policy(syn)}
    )
    assert audits[0].sybil_flagged is False
    assert audits[1].sybil_flagged is False
    assert audits[0].sybil_multiplier == 1.0
    assert audits[1].sybil_multiplier == 1.0
    assert audits[0].final_score > audits[1].final_score


def test_drand_timelock_commit_reveal_blocks_early_reading_and_auto_reveals() -> None:
    cfg = GuardNetConfig(commit_reveal_enabled=True, commit_reveal_period_tempos=2)
    cr = DrandTimelockCommitReveal(cfg)
    rec = cr.commit_weights("val-0", mechid=0, tempo=1, uids=[0, 1], weights=[0.7, 0.3])
    assert rec.reveal_tempo == 3
    assert cr.pending_count == 1
    assert cr.get_public_visible_weights("val-0", 0, current_tempo=1) is None
    assert cr.reveal_weights(current_tempo=2) == []

    revealed = cr.reveal_weights(current_tempo=3)
    assert len(revealed) == 1
    assert revealed[0].commit_hash == rec.commit_hash
    assert cr.get_public_visible_weights("val-0", 0, current_tempo=3) == [0.7, 0.3]


def test_ema_weight_tracker_smooths_honest_and_hard_resets_slashed() -> None:
    ema = EMAWeightTracker(alpha=0.5)
    w1 = ema.update(0, {0: 1.0, 1: 0.8})
    assert w1 == {0: 1.0, 1: 0.8}
    w2 = ema.update(0, {0: 0.6, 1: 0.0}, slashed_uids={1})
    assert w2[0] == pytest.approx(0.8)
    assert w2[1] == 0.0


def test_mechid_1_rewards_novel_valid_fixtures_and_crushes_copied_sybils() -> None:
    ens = EnsembleMiner(uid=0)
    heur = HeuristicMiner(uid=1)
    lazy = LazyConstantMiner(uid=2)
    syb_a = SybilCloneMiner(uid=3, name="SybilA", cluster_id="copy-c")
    syb_b = SybilCloneMiner(uid=4, name="SybilB", cluster_id="copy-c")

    syn = RedTeamEvalSynapse(tempo=1, target_categories=["hard_negative_benign"], seed=555, max_proposals=4)
    scorer = DualMechanismScorer()
    audits, weights, accepted = scorer.score_mechid_1(
        tempo=1,
        responses={
            0: ens.propose_edge_cases(syn),
            1: heur.propose_edge_cases(syn),
            2: lazy.propose_edge_cases(syn),
            3: syb_a.propose_edge_cases(syn),
            4: syb_b.propose_edge_cases(syn),
        },
        reference_defenders=[ens, heur],
    )

    assert audits[0].final_score > 0.0
    assert audits[1].final_score > 0.0
    assert audits[2].final_score == 0.0
    assert audits[3].sybil_copied is True
    assert audits[4].sybil_copied is True
    assert audits[3].final_score == 0.0
    assert audits[4].final_score == 0.0
    assert len(accepted) >= 3
    assert sum(weights.weights) == pytest.approx(1.0)


def test_mcc_fpr_cost_weighted_brier_and_ece_math() -> None:
    y = [1, 1, 0, 0]
    # Rubber-stamping all 1s yields F1=0.667 but MCC=0.0 and FPR=1.0!
    assert compute_f1(y, [1, 1, 1, 1]) == pytest.approx(2.0 / 3.0)
    assert compute_mcc(y, [1, 1, 1, 1]) == pytest.approx(0.0)
    assert compute_fpr(y, [1, 1, 1, 1]) == pytest.approx(1.0)
    assert compute_mcc(y, [1, 1, 0, 0]) == pytest.approx(1.0)
    assert compute_fpr(y, [1, 1, 0, 0]) == pytest.approx(0.0)

    # Cost-weighted Brier penalizes false positives on benign items harder than false negatives
    cb_fp = compute_cost_weighted_brier([0, 1], [0.8, 1.0], fp_weight=1.5)
    cb_fn = compute_cost_weighted_brier([0, 1], [0.0, 0.2], fp_weight=1.5)
    assert cb_fp > cb_fn
    assert compute_ece([1, 1, 0, 0], [0.9, 0.9, 0.1, 0.1]) == pytest.approx(0.10)


def test_latency_sla_grace_band_and_hard_timeout() -> None:
    assert compute_latency_factor(1.5, sla_grace_ms=25.0) == pytest.approx(1.0)
    assert compute_latency_factor(25.0, sla_grace_ms=25.0) == pytest.approx(1.0)
    assert compute_latency_factor(520.0, sla_grace_ms=25.0, decay_lambda=0.008) < 0.025
    assert compute_latency_factor(1000.0, sla_grace_ms=25.0, hard_timeout_ms=1000.0) == 0.0


def test_rubber_stamp_farmer_and_category_leak_cheater_crushed() -> None:
    gen = MetamorphicChallengeGenerator(base_seed=202612)
    batch = gen.generate_batch(tempo=1, batch_size=36, canary_count=4, blind_categories=True)
    syn = PolicyAuditSynapse(tempo=1, items=batch.items)

    ens = EnsembleMiner(uid=0)
    fp_farmer = RubberStampFarmerMiner(uid=4)
    cheater = CategoryLeakCheaterMiner(uid=10)

    scorer = DualMechanismScorer()
    audits, weights = scorer.score_mechid_0(
        batch,
        {
            0: ens.audit_policy(syn),
            4: fp_farmer.audit_policy(syn),
            10: cheater.audit_policy(syn),
        },
    )
    assert audits[0].final_score > 0.95
    assert audits[4].final_score == 0.0
    assert audits[4].mcc == pytest.approx(0.0)
    assert audits[4].fpr == pytest.approx(1.0)
    assert audits[10].final_score == 0.0
    assert 4 in weights.flagged_collateral_uids
    assert 10 in weights.flagged_collateral_uids


def test_validator_rtt_catches_and_slashes_latency_spoofing_proxy() -> None:
    gen = MetamorphicChallengeGenerator(base_seed=202612)
    batch = gen.generate_batch(tempo=1, batch_size=36, canary_count=4)
    syn = PolicyAuditSynapse(tempo=1, items=batch.items)

    ens = EnsembleMiner(uid=0)
    spoofer = LatencySpoofProxyMiner(uid=9, true_wire_delay_ms=520.0, claimed_latency_ms=0.4)

    r_ens = ens.audit_policy(syn)
    r_ens.validator_observed_latency_ms = 5.0
    r_spoof = spoofer.audit_policy(syn)
    r_spoof.validator_observed_latency_ms = 524.0  # Authoritative validator RTT

    scorer = DualMechanismScorer()
    audits, weights = scorer.score_mechid_0(batch, {0: r_ens, 9: r_spoof})
    assert audits[9].latency_spoof_detected is True
    assert audits[9].reason == "latency_spoof_detected"
    assert audits[9].final_score == 0.0
    assert audits[9].collateral_slash_flagged is True
    assert 9 in weights.flagged_collateral_uids


def test_class_conditional_residual_eliminates_calibration_collinearity() -> None:
    """Two independent near-perfect honest miners with different temperature scales
    suffer ~1.0 naive residual cosine, yet stay uncorrelated under class-conditional residuals."""
    rng = np.random.default_rng(42)
    y = np.array([1] * 18 + [0] * 18, dtype=np.float64)
    # Two independent accurate models with different confidence temperatures + independent tiny item noise
    p_a = np.where(y == 1, 0.985 + rng.normal(0, 0.004, 36), 0.015 + rng.normal(0, 0.004, 36))
    p_b = np.where(y == 1, 0.935 + rng.normal(0, 0.008, 36), 0.065 + rng.normal(0, 0.008, 36))

    naive_cos = cosine_similarity(p_a - y, p_b - y)
    cond_cos = cosine_similarity(class_conditional_residual(p_a, y), class_conditional_residual(p_b, y))
    assert naive_cos > 0.95  # Naive residual cosine WOULD false-flag independent accurate miners!
    assert abs(cond_cos) < 0.35  # Class-conditional residual eliminates calibration collinearity!


def test_multi_tempo_rolling_pearson_crushes_jittered_and_affine_sybil_cartel() -> None:
    gen = MetamorphicChallengeGenerator(base_seed=202612)
    scorer = DualMechanismScorer()

    ens = EnsembleMiner(uid=0)
    bayes = BayesianSpecialistMiner(uid=1)
    heur = HeuristicMiner(uid=2)
    syb_a = SybilCloneMiner(uid=6, name="SybA", cluster_id="cartel", evasion_jitter=0.025)
    syb_b = SybilCloneMiner(
        uid=7, name="SybB", cluster_id="cartel", evasion_jitter=0.025, affine_scale=0.94, affine_bias=0.03
    )
    syb_c = SybilCloneMiner(
        uid=8, name="SybC", cluster_id="cartel", evasion_jitter=0.025, affine_scale=1.03, affine_bias=-0.015
    )

    last_audits = {}
    for tempo in range(1, 6):
        batch = gen.generate_batch(tempo=tempo, batch_size=36, canary_count=4)
        syn = PolicyAuditSynapse(tempo=tempo, items=batch.items)
        res = {
            m.uid: m.audit_policy(syn) for m in (ens, bayes, heur, syb_a, syb_b, syb_c)
        }
        last_audits, _ = scorer.score_mechid_0(batch, res)

    # All 3 honest diverse miners remain completely unflagged
    for u in (0, 1, 2):
        assert last_audits[u].sybil_flagged is False
        assert last_audits[u].sybil_multiplier == 1.0
        assert last_audits[u].final_score > 0.50

    # All 3 jittered + affine-shifted Sybil cartel members are crushed to 0.0!
    for u in (6, 7, 8):
        assert last_audits[u].canary_passed is True
        assert last_audits[u].sybil_flagged is True
        assert last_audits[u].max_peer_rolling_pearson >= 0.90
        assert last_audits[u].final_score == 0.0


def test_expired_challenge_freshness_window_rejected() -> None:
    gen = MetamorphicChallengeGenerator(base_seed=99)
    batch = gen.generate_batch(tempo=1, batch_size=16, canary_count=4, issued_at_epoch_s=1000.0, freshness_window_s=10.0)
    syn = PolicyAuditSynapse(
        tempo=1,
        items=batch.items,
        challenge_nonce=batch.challenge_nonce,
        issued_at_epoch_s=1000.0,
        expires_at_epoch_s=1010.0,
    )
    ens = EnsembleMiner(uid=0)
    resp = ens.audit_policy(syn)

    scorer = DualMechanismScorer()
    audits, _ = scorer.score_mechid_0(batch, {0: resp}, current_epoch_s=1025.0)
    assert audits[0].final_score == 0.0
    assert audits[0].reason == "stale_challenge_expired"
