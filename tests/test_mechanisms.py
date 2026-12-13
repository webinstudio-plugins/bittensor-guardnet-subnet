"""Tests for GuardNet dual-mechanism scoring, Canary Gate, Anti-Sybil & Drand Commit-Reveal."""

from __future__ import annotations

import math
import pytest

from guardnet.challenge_gen import MetamorphicChallengeGenerator
from guardnet.config import GuardNetConfig
from guardnet.mechanisms import (
    DrandTimelockCommitReveal,
    DualMechanismScorer,
    EMAWeightTracker,
    compute_brier,
    compute_composite_score,
    compute_f1,
)
from guardnet.miners import (
    EnsembleMiner,
    HeuristicMiner,
    LazyConstantMiner,
    RandomNoiseMiner,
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
