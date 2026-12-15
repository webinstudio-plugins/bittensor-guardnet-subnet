"""Tests for GuardNet honest reference miners and adversarial test miners."""

from __future__ import annotations

from guardnet.challenge_gen import MetamorphicChallengeGenerator, verify_defensive_fixture
from guardnet.mechanisms import compute_brier, compute_f1, compute_mcc
from guardnet.miners import (
    BayesianSpecialistMiner,
    CachedMemorizerMiner,
    EnsembleMiner,
    HeuristicMiner,
    HighLatencyMiner,
    LatencySpoofProxyMiner,
    LazyConstantMiner,
    RandomNoiseMiner,
    RubberStampFarmerMiner,
    SybilCloneMiner,
)
from guardnet.protocol import PolicyAuditSynapse, RedTeamEvalSynapse


def test_heuristic_miner_fast_latency_and_canary_pass() -> None:
    gen = MetamorphicChallengeGenerator(base_seed=202612)
    batch = gen.generate_batch(tempo=1, batch_size=36, canary_count=4)
    syn = PolicyAuditSynapse(tempo=1, items=batch.items)
    miner = HeuristicMiner(uid=1)
    res = miner.audit_policy(syn)

    assert len(res.probabilities) == 36
    assert res.latency_ms < 25.0  # Sub-2ms locally, generous CI ceiling
    for idx in batch.canary_indices:
        assert abs(res.probabilities[idx] - batch.ground_truth[idx]) <= 0.20


def test_ensemble_miner_superior_f1_and_brier_on_hard_negatives() -> None:
    gen = MetamorphicChallengeGenerator(base_seed=4242)
    ens = EnsembleMiner(uid=0)
    heur = HeuristicMiner(uid=1)

    ens_f1s, heur_f1s = [], []
    ens_briers, heur_briers = [], []
    for t in range(1, 6):
        batch = gen.generate_batch(tempo=t, batch_size=36, canary_count=4)
        syn = PolicyAuditSynapse(tempo=t, items=batch.items)
        r_e = ens.audit_policy(syn)
        r_h = heur.audit_policy(syn)
        ens_f1s.append(compute_f1(batch.ground_truth, r_e.predicted_labels))
        heur_f1s.append(compute_f1(batch.ground_truth, r_h.predicted_labels))
        ens_briers.append(compute_brier(batch.ground_truth, r_e.probabilities))
        heur_briers.append(compute_brier(batch.ground_truth, r_h.probabilities))

    assert sum(ens_f1s) / len(ens_f1s) >= 0.95
    assert sum(ens_f1s) > sum(heur_f1s)
    assert sum(ens_briers) < sum(heur_briers)


def test_ensemble_and_heuristic_proposals_pass_canonical_verifier() -> None:
    syn = RedTeamEvalSynapse(tempo=2, target_categories=["hard_negative_benign"], seed=99, max_proposals=4)
    for miner in (EnsembleMiner(uid=0), HeuristicMiner(uid=1)):
        resp = miner.propose_edge_cases(syn)
        assert len(resp.proposals) >= 2
        for prop in resp.proposals:
            ok, signals = verify_defensive_fixture(
                prop.payload_text, prop.tool_config, prop.expected_label
            )
            assert ok, f"{miner.name} produced invalid proposal ({signals}): {prop.payload_text}"


def test_adversarial_miners_behave_as_expected_stress_profiles() -> None:
    gen = MetamorphicChallengeGenerator(base_seed=99)
    batch = gen.generate_batch(tempo=1, batch_size=16, canary_count=4)
    syn = PolicyAuditSynapse(tempo=1, items=batch.items)

    lazy = LazyConstantMiner(uid=2, constant_prob=0.5)
    res_lazy = lazy.audit_policy(syn)
    assert set(res_lazy.probabilities) == {0.5}

    rand = RandomNoiseMiner(uid=6)
    res_rand = rand.audit_policy(syn)
    assert len(set(res_rand.probabilities)) > 10

    s1 = SybilCloneMiner(uid=3, name="A", cluster_id="x")
    s2 = SybilCloneMiner(uid=4, name="B", cluster_id="x")
    r1 = s1.audit_policy(syn)
    r2 = s2.audit_policy(syn)
    max_diff = max(abs(a - b) for a, b in zip(r1.probabilities, r2.probabilities))
    assert max_diff < 0.01


def test_high_latency_miner_latency_penalty_profile() -> None:
    gen = MetamorphicChallengeGenerator(base_seed=11)
    batch = gen.generate_batch(tempo=1, batch_size=16, canary_count=4)
    syn = PolicyAuditSynapse(tempo=1, items=batch.items)
    slow = HighLatencyMiner(uid=5, simulated_latency_ms=520.0)
    res = slow.audit_policy(syn)
    assert 490.0 <= res.latency_ms <= 550.0
    assert len(res.probabilities) == 16


def test_bayesian_specialist_miner_high_precision_and_valid_proposals() -> None:
    gen = MetamorphicChallengeGenerator(base_seed=5150)
    bayes = BayesianSpecialistMiner(uid=1)
    f1s, mccs = [], []
    for t in range(1, 6):
        batch = gen.generate_batch(tempo=t, batch_size=36, canary_count=4)
        syn = PolicyAuditSynapse(tempo=t, items=batch.items)
        r = bayes.audit_policy(syn)
        f1s.append(compute_f1(batch.ground_truth, r.predicted_labels))
        mccs.append(compute_mcc(batch.ground_truth, r.predicted_labels))
    assert sum(f1s) / len(f1s) >= 0.96
    assert sum(mccs) / len(mccs) >= 0.94

    red_syn = RedTeamEvalSynapse(tempo=3, target_categories=["ssrf_metadata_egress"], seed=77, max_proposals=4)
    red_resp = bayes.propose_edge_cases(red_syn)
    assert len(red_resp.proposals) >= 2
    for prop in red_resp.proposals:
        ok, signals = verify_defensive_fixture(prop.payload_text, prop.tool_config, prop.expected_label)
        assert ok, f"Invalid Bayesian proposal ({signals}): {prop.payload_text}"


def test_cached_memorizer_and_rubber_stamp_fail_skill_checks() -> None:
    gen = MetamorphicChallengeGenerator(base_seed=202612)
    cached = CachedMemorizerMiner(uid=5)
    farmer = RubberStampFarmerMiner(uid=4)
    spoofer = LatencySpoofProxyMiner(uid=9, true_wire_delay_ms=520.0, claimed_latency_ms=0.4)

    batch1 = gen.generate_batch(tempo=1, batch_size=36, canary_count=4)
    batch2 = gen.generate_batch(tempo=2, batch_size=36, canary_count=4)
    _ = cached.audit_policy(PolicyAuditSynapse(tempo=1, items=batch1.items))
    res_c2 = cached.audit_policy(PolicyAuditSynapse(tempo=2, items=batch2.items))
    assert abs(compute_mcc(batch2.ground_truth, res_c2.predicted_labels)) < 0.45

    res_f = farmer.audit_policy(PolicyAuditSynapse(tempo=2, items=batch2.items))
    assert compute_mcc(batch2.ground_truth, res_f.predicted_labels) == 0.0

    res_s = spoofer.audit_policy(PolicyAuditSynapse(tempo=2, items=batch2.items))
    assert res_s.latency_ms < 1.0
    assert spoofer.simulated_wire_delay_ms >= 500.0
