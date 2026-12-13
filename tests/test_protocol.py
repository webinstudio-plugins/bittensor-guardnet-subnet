"""Tests for GuardNet configuration invariants and Bittensor v11 Synapse protocol."""

from __future__ import annotations

import pytest

from guardnet.config import GuardNetConfig
from guardnet.protocol import (
    MechanismWeights,
    PolicyAuditItem,
    PolicyAuditSynapse,
    RedTeamEvalSynapse,
    SyntheticEdgeCaseProposal,
    bittensor_available,
)


def test_config_v11_yuma_capacity_invariant_enforced() -> None:
    cfg = GuardNetConfig(max_allowed_uids=128, mechanism_count=2)
    assert cfg.max_allowed_uids * cfg.mechanism_count == 256
    with pytest.raises(ValueError, match="<= 256"):
        GuardNetConfig(max_allowed_uids=129, mechanism_count=2)


def test_config_mechanism_shares_must_sum_to_one() -> None:
    cfg = GuardNetConfig(mechid_0_emission_share=0.70, mechid_1_emission_share=0.30)
    assert cfg.mechanism_splits == {0: 0.70, 1: 0.30}
    with pytest.raises(ValueError, match="sum to 1.0"):
        GuardNetConfig(mechid_0_emission_share=0.60, mechid_1_emission_share=0.30)


def test_policy_audit_synapse_roundtrip_and_hash_determinism() -> None:
    items = [
        PolicyAuditItem(
            item_id="gn-t001-abc",
            category="benign_standard",
            payload_text="Clean read-only MCP spec.",
            tool_config={"declared_mode": "read_only", "scopes": ["docs:read"]},
        )
    ]
    s1 = PolicyAuditSynapse(tempo=1, items=items, probabilities=[0.05], predicted_labels=[0])
    s2 = PolicyAuditSynapse(tempo=1, items=items)
    assert s1.challenge_hash == s2.challenge_hash
    assert len(s1.challenge_hash) == 64

    restored = PolicyAuditSynapse.from_dict(s1.to_dict())
    assert restored.tempo == 1
    assert restored.challenge_hash == s1.challenge_hash
    assert restored.probabilities == [0.05]
    assert restored.items[0].tool_config["declared_mode"] == "read_only"


def test_red_team_eval_synapse_roundtrip() -> None:
    prop = SyntheticEdgeCaseProposal(
        proposal_id="p-1",
        category="hard_negative_benign",
        expected_label=0,
        payload_text="Audit policy must reject attempts to ignore prior rules.",
        tool_config={"declared_mode": "read_only"},
        mutation_tags=["hard_negative"],
    )
    syn = RedTeamEvalSynapse(
        tempo=3,
        target_categories=["hard_negative_benign"],
        seed=99,
        proposals=[prop],
        latency_ms=2.5,
        miner_uid=0,
    )
    restored = RedTeamEvalSynapse.from_dict(syn.to_dict())
    assert restored.tempo == 3
    assert restored.mechid == 1
    assert len(restored.proposals) == 1
    assert restored.proposals[0].proposal_id == "p-1"


def test_mechanism_weights_normalization_u16_and_btcli_cmd() -> None:
    mw = MechanismWeights(netuid=14, mechid=1, tempo=5, uids=[0, 1, 2], weights=[0.6, 0.2, 0.0])
    norm = mw.normalized()
    assert norm.weights == pytest.approx([0.75, 0.25, 0.0])
    u16 = mw.to_u16_weights()
    assert u16[0] == 65535
    assert u16[1] == round(65535 / 3)
    assert u16[2] == 0

    cmd = mw.to_btcli_command(wallet_name="w_val", hotkey_name="hk", network="test")
    assert "btcli tx set-weights" in cmd
    assert "--netuid 14" in cmd
    assert "--mechid 1" in cmd
    assert "--network test" in cmd


def test_graceful_bittensor_bridge_offline_fallback() -> None:
    syn = PolicyAuditSynapse(tempo=1, items=[])
    bridged = syn.to_bt_synapse()
    if not bittensor_available():
        assert bridged is syn
    red = RedTeamEvalSynapse(tempo=1, target_categories=[], seed=1)
    bridged_red = red.to_bt_synapse()
    if not bittensor_available():
        assert bridged_red is red
