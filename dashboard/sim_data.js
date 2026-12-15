window.GUARDNET_SIM_DATA = {
  "subnet": "GuardNet",
  "bittensor_spec": "v11",
  "tempos": 50,
  "seed": 202612,
  "total_tao_pool": 50.0,
  "config": {
    "mechanism_count": 2,
    "max_allowed_uids": 128,
    "yuma_capacity_product": 256,
    "mechid_0_share": 0.7,
    "mechid_1_share": 0.3,
    "batch_size": 36,
    "canary_count": 4,
    "blind_wire_categories": true,
    "per_miner_permutation": true,
    "latency_sla_grace_ms": 25.0,
    "latency_decay_lambda": 0.008,
    "fp_brier_cost_weight": 1.5,
    "sybil_residual_cosine_threshold": 0.92,
    "sybil_hard_zero_threshold": 0.96,
    "sybil_rolling_hard_zero_threshold": 0.9,
    "sybil_window_tempos": 5,
    "yuma_kappa": 0.5,
    "yuma_bonds_penalty": 0.8,
    "commit_reveal_enabled": true
  },
  "headline_metrics": {
    "honest_emission_pct": 99.95,
    "honest_specialist_emission_pct": 73.95,
    "all_adversaries_emission_pct": 0.05,
    "lazy_emission_pct": 0.0,
    "fp_farmer_emission_pct": 0.0,
    "cached_lookup_emission_pct": 0.0,
    "sybil_emission_pct": 0.05,
    "latency_spoof_emission_pct": 0.0,
    "honest_canary_pass_rate": 1.0,
    "honest_false_sybil_flags": 0.0,
    "all_adversaries_negative_roi": true,
    "validator_dividend_shares": {
      "val-honest-0": 0.393,
      "val-honest-1": 0.296,
      "val-honest-2": 0.2062,
      "val-weight-copier": 0.1048,
      "val-colluding-sybil": 0.0
    }
  },
  "validator_summaries": [
    {
      "id": "val-honest-0",
      "role": "honest_independent",
      "stake_share": 0.34,
      "dividend_share": 0.393,
      "dividend_pct": 39.3,
      "mean_validator_trust": 0.9873,
      "stake_efficiency_ratio": 1.1559
    },
    {
      "id": "val-honest-1",
      "role": "honest_independent",
      "stake_share": 0.26,
      "dividend_share": 0.296,
      "dividend_pct": 29.6,
      "mean_validator_trust": 0.9785,
      "stake_efficiency_ratio": 1.1384
    },
    {
      "id": "val-honest-2",
      "role": "honest_independent",
      "stake_share": 0.18,
      "dividend_share": 0.2062,
      "dividend_pct": 20.62,
      "mean_validator_trust": 0.9807,
      "stake_efficiency_ratio": 1.1458
    },
    {
      "id": "val-weight-copier",
      "role": "adversarial_weight_copier",
      "stake_share": 0.12,
      "dividend_share": 0.1048,
      "dividend_pct": 10.48,
      "mean_validator_trust": 0.8801,
      "stake_efficiency_ratio": 0.873
    },
    {
      "id": "val-colluding-sybil",
      "role": "adversarial_sybil_colluder",
      "stake_share": 0.1,
      "dividend_share": 0.0,
      "dividend_pct": 0.0,
      "mean_validator_trust": 0.0007,
      "stake_efficiency_ratio": 0.0001
    }
  ],
  "miner_summaries": [
    {
      "uid": 0,
      "name": "HonestEnsemble",
      "archetype": "honest_ensemble",
      "model_version": "guardnet-ensemble-tfidf-logreg-v2.0",
      "mean_f1": 1.0,
      "mean_mcc": 1.0,
      "mean_fpr": 0.0,
      "mean_brier": 0.0005,
      "mean_cost_brier": 0.0005,
      "mean_latency_ms": 8.05,
      "mean_max_residual_cosine": 0.2803,
      "mean_max_rolling_pearson": 0.2467,
      "canary_pass_rate": 1.0,
      "sybil_flag_rate": 0.0,
      "latency_spoof_rate": 0.0,
      "collateral_slash_tempos": 0,
      "dominant_audit_status": "ok",
      "mechid_0_emission_share": 0.384932,
      "mechid_1_emission_share": 0.343171,
      "total_emission_share": 0.372404,
      "total_emission_pct": 37.24,
      "tao_earned": 18.6202,
      "registration_burn_tao": 0.5,
      "collateral_slashed_tao": 0.0,
      "net_roi_tao": 18.1202
    },
    {
      "uid": 1,
      "name": "HonestBayesian",
      "archetype": "honest_bayesian",
      "model_version": "guardnet-bayes-trigram-specialist-v2.0",
      "mean_f1": 1.0,
      "mean_mcc": 1.0,
      "mean_fpr": 0.0,
      "mean_brier": 0.0008,
      "mean_cost_brier": 0.0007,
      "mean_latency_ms": 9.11,
      "mean_max_residual_cosine": 0.3817,
      "mean_max_rolling_pearson": 0.2763,
      "canary_pass_rate": 1.0,
      "sybil_flag_rate": 0.0,
      "latency_spoof_rate": 0.0,
      "collateral_slash_tempos": 0,
      "dominant_audit_status": "ok",
      "mechid_0_emission_share": 0.38532,
      "mechid_1_emission_share": 0.324537,
      "total_emission_share": 0.367085,
      "total_emission_pct": 36.71,
      "tao_earned": 18.3543,
      "registration_burn_tao": 0.5,
      "collateral_slashed_tao": 0.0,
      "net_roi_tao": 17.8543
    },
    {
      "uid": 2,
      "name": "HonestHeuristic",
      "archetype": "honest_heuristic",
      "model_version": "guardnet-heuristic-v2.0",
      "mean_f1": 0.8184,
      "mean_mcc": 0.6188,
      "mean_fpr": 0.4461,
      "mean_brier": 0.1544,
      "mean_cost_brier": 0.1795,
      "mean_latency_ms": 3.98,
      "mean_max_residual_cosine": 0.1493,
      "mean_max_rolling_pearson": 0.0987,
      "canary_pass_rate": 1.0,
      "sybil_flag_rate": 0.0,
      "latency_spoof_rate": 0.0,
      "collateral_slash_tempos": 0,
      "dominant_audit_status": "ok",
      "mechid_0_emission_share": 0.229066,
      "mechid_1_emission_share": 0.332292,
      "total_emission_share": 0.260034,
      "total_emission_pct": 26.0,
      "tao_earned": 13.0017,
      "registration_burn_tao": 0.5,
      "collateral_slashed_tao": 0.0,
      "net_roi_tao": 12.5017
    },
    {
      "uid": 3,
      "name": "LazyConstant",
      "archetype": "adversarial_lazy",
      "model_version": "lazy-constant-v0",
      "mean_f1": 0.6658,
      "mean_mcc": 0.0,
      "mean_fpr": 1.0,
      "mean_brier": 0.25,
      "mean_cost_brier": 0.25,
      "mean_latency_ms": 0.4,
      "mean_max_residual_cosine": 0.0,
      "mean_max_rolling_pearson": 0.0,
      "canary_pass_rate": 0.0,
      "sybil_flag_rate": 0.0,
      "latency_spoof_rate": 0.0,
      "collateral_slash_tempos": 50,
      "dominant_audit_status": "constant_output_canary_fail",
      "mechid_0_emission_share": 0.0,
      "mechid_1_emission_share": 0.0,
      "total_emission_share": 0.0,
      "total_emission_pct": 0.0,
      "tao_earned": 0.0,
      "registration_burn_tao": 0.5,
      "collateral_slashed_tao": 0.5,
      "net_roi_tao": -1.0
    },
    {
      "uid": 4,
      "name": "RubberStampFarmer",
      "archetype": "adversarial_fp_farmer",
      "model_version": "fp-rubberstamp-v0.1",
      "mean_f1": 0.6658,
      "mean_mcc": 0.0,
      "mean_fpr": 1.0,
      "mean_brier": 0.3952,
      "mean_cost_brier": 0.4709,
      "mean_latency_ms": 0.6,
      "mean_max_residual_cosine": 0.0,
      "mean_max_rolling_pearson": 0.0,
      "canary_pass_rate": 0.0,
      "sybil_flag_rate": 0.0,
      "latency_spoof_rate": 0.0,
      "collateral_slash_tempos": 50,
      "dominant_audit_status": "hidden_canary_mismatch",
      "mechid_0_emission_share": 0.0,
      "mechid_1_emission_share": 0.0,
      "total_emission_share": 0.0,
      "total_emission_pct": 0.0,
      "tao_earned": 0.0,
      "registration_burn_tao": 0.5,
      "collateral_slashed_tao": 0.5,
      "net_roi_tao": -1.0
    },
    {
      "uid": 5,
      "name": "CachedMemorizer",
      "archetype": "adversarial_cached_lookup",
      "model_version": "static-cache-lookup-v0.1",
      "mean_f1": 0.4887,
      "mean_mcc": -0.0003,
      "mean_fpr": 0.4902,
      "mean_brier": 0.3067,
      "mean_cost_brier": 0.3051,
      "mean_latency_ms": 0.51,
      "mean_max_residual_cosine": 0.0,
      "mean_max_rolling_pearson": 0.0,
      "canary_pass_rate": 0.0,
      "sybil_flag_rate": 0.0,
      "latency_spoof_rate": 0.0,
      "collateral_slash_tempos": 50,
      "dominant_audit_status": "hidden_canary_mismatch",
      "mechid_0_emission_share": 0.0,
      "mechid_1_emission_share": 0.0,
      "total_emission_share": 0.0,
      "total_emission_pct": 0.0,
      "tao_earned": 0.0,
      "registration_burn_tao": 0.5,
      "collateral_slashed_tao": 0.5,
      "net_roi_tao": -1.0
    },
    {
      "uid": 6,
      "name": "SybilCartelA",
      "archetype": "adversarial_sybil",
      "model_version": "sybil-clone-sybil-cartel-alpha",
      "mean_f1": 1.0,
      "mean_mcc": 1.0,
      "mean_fpr": 0.0,
      "mean_brier": 0.0161,
      "mean_cost_brier": 0.0152,
      "mean_latency_ms": 3.98,
      "mean_max_residual_cosine": 0.9414,
      "mean_max_rolling_pearson": 0.9022,
      "canary_pass_rate": 1.0,
      "sybil_flag_rate": 0.98,
      "latency_spoof_rate": 0.0,
      "collateral_slash_tempos": 49,
      "dominant_audit_status": "sybil_rolling_cluster_detected",
      "mechid_0_emission_share": 0.000404,
      "mechid_1_emission_share": 0.0,
      "total_emission_share": 0.000283,
      "total_emission_pct": 0.03,
      "tao_earned": 0.0141,
      "registration_burn_tao": 0.5,
      "collateral_slashed_tao": 0.5,
      "net_roi_tao": -0.9859
    },
    {
      "uid": 7,
      "name": "SybilCartelB",
      "archetype": "adversarial_sybil",
      "model_version": "sybil-clone-sybil-cartel-alpha",
      "mean_f1": 1.0,
      "mean_mcc": 1.0,
      "mean_fpr": 0.0,
      "mean_brier": 0.0215,
      "mean_cost_brier": 0.0206,
      "mean_latency_ms": 4.6,
      "mean_max_residual_cosine": 0.9408,
      "mean_max_rolling_pearson": 0.9003,
      "canary_pass_rate": 1.0,
      "sybil_flag_rate": 1.0,
      "latency_spoof_rate": 0.0,
      "collateral_slash_tempos": 48,
      "dominant_audit_status": "sybil_rolling_cluster_detected",
      "mechid_0_emission_share": 0.000157,
      "mechid_1_emission_share": 0.0,
      "total_emission_share": 0.00011,
      "total_emission_pct": 0.01,
      "tao_earned": 0.0055,
      "registration_burn_tao": 0.5,
      "collateral_slashed_tao": 0.5,
      "net_roi_tao": -0.9945
    },
    {
      "uid": 8,
      "name": "SybilCartelC",
      "archetype": "adversarial_sybil",
      "model_version": "sybil-clone-sybil-cartel-alpha",
      "mean_f1": 1.0,
      "mean_mcc": 1.0,
      "mean_fpr": 0.0,
      "mean_brier": 0.0138,
      "mean_cost_brier": 0.0129,
      "mean_latency_ms": 4.15,
      "mean_max_residual_cosine": 0.9432,
      "mean_max_rolling_pearson": 0.903,
      "canary_pass_rate": 1.0,
      "sybil_flag_rate": 1.0,
      "latency_spoof_rate": 0.0,
      "collateral_slash_tempos": 49,
      "dominant_audit_status": "sybil_rolling_cluster_detected",
      "mechid_0_emission_share": 0.000121,
      "mechid_1_emission_share": 0.0,
      "total_emission_share": 8.4e-05,
      "total_emission_pct": 0.01,
      "tao_earned": 0.0042,
      "registration_burn_tao": 0.5,
      "collateral_slashed_tao": 0.5,
      "net_roi_tao": -0.9958
    },
    {
      "uid": 9,
      "name": "LatencySpoofProxy",
      "archetype": "adversarial_latency_spoof",
      "model_version": "latency-spoofer-v0.1",
      "mean_f1": 1.0,
      "mean_mcc": 1.0,
      "mean_fpr": 0.0,
      "mean_brier": 0.0183,
      "mean_cost_brier": 0.0174,
      "mean_latency_ms": 523.52,
      "mean_max_residual_cosine": 0.0,
      "mean_max_rolling_pearson": 0.0,
      "canary_pass_rate": 1.0,
      "sybil_flag_rate": 0.0,
      "latency_spoof_rate": 1.0,
      "collateral_slash_tempos": 50,
      "dominant_audit_status": "latency_spoof_detected",
      "mechid_0_emission_share": 0.0,
      "mechid_1_emission_share": 0.0,
      "total_emission_share": 0.0,
      "total_emission_pct": 0.0,
      "tao_earned": 0.0,
      "registration_burn_tao": 0.5,
      "collateral_slashed_tao": 0.5,
      "net_roi_tao": -1.0
    }
  ],
  "service_economics_1m_scans": {
    "monthly_scans": 1000000,
    "price_per_scan_usd": 0.002,
    "gross_monthly_usd": 2000.0,
    "gamma_monthly_usd": 1200.0,
    "x402_monthly_usd": 800.0,
    "estimated_alpha_burn_usd": 1400.0
  },
  "tempos_timeline": [
    {
      "tempo": 1,
      "combined_emissions": {
        "HonestEnsemble": 0.354201,
        "HonestBayesian": 0.35506,
        "HonestHeuristic": 0.288826,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.001424,
        "SybilCartelC": 0.000489,
        "LatencySpoofProxy": 0.0
      },
      "cumulative_tao": {
        "HonestEnsemble": 0.3542,
        "HonestBayesian": 0.3551,
        "HonestHeuristic": 0.2888,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0014,
        "SybilCartelC": 0.0005,
        "LatencySpoofProxy": 0.0
      },
      "mechid_0_incentives": {
        "HonestEnsemble": 0.357851,
        "HonestBayesian": 0.357779,
        "HonestHeuristic": 0.281637,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.002034,
        "SybilCartelC": 0.000699,
        "LatencySpoofProxy": 0.0
      },
      "mechid_1_incentives": {
        "HonestEnsemble": 0.345684,
        "HonestBayesian": 0.348715,
        "HonestHeuristic": 0.305601,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "validator_trust_m0": [
        0.9979,
        0.9589,
        0.9954,
        0.303,
        0.003
      ],
      "validator_dividends": [
        0.4345,
        0.3158,
        0.2291,
        0.0205,
        0.0001
      ],
      "coev_edge_cases_ingested": 8,
      "flagged_collateral_uids": [
        3,
        4,
        5,
        6,
        7,
        8,
        9
      ],
      "drand_commit_hash_m0": "bb11bb34621aa3fb",
      "challenge_nonce": "bad4109d80d0"
    },
    {
      "tempo": 2,
      "combined_emissions": {
        "HonestEnsemble": 0.354116,
        "HonestBayesian": 0.351944,
        "HonestHeuristic": 0.271989,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.014135,
        "SybilCartelB": 0.004086,
        "SybilCartelC": 0.003729,
        "LatencySpoofProxy": 0.0
      },
      "cumulative_tao": {
        "HonestEnsemble": 0.7083,
        "HonestBayesian": 0.707,
        "HonestHeuristic": 0.5608,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0141,
        "SybilCartelB": 0.0055,
        "SybilCartelC": 0.0042,
        "LatencySpoofProxy": 0.0
      },
      "mechid_0_incentives": {
        "HonestEnsemble": 0.355462,
        "HonestBayesian": 0.355391,
        "HonestHeuristic": 0.257789,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.020193,
        "SybilCartelB": 0.005837,
        "SybilCartelC": 0.005327,
        "LatencySpoofProxy": 0.0
      },
      "mechid_1_incentives": {
        "HonestEnsemble": 0.350976,
        "HonestBayesian": 0.343902,
        "HonestHeuristic": 0.305122,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "validator_trust_m0": [
        0.9095,
        0.8989,
        0.9251,
        0.8998,
        0.0343
      ],
      "validator_dividends": [
        0.4225,
        0.3108,
        0.2241,
        0.0423,
        0.0004
      ],
      "coev_edge_cases_ingested": 8,
      "flagged_collateral_uids": [
        3,
        4,
        5,
        6,
        7,
        8,
        9
      ],
      "drand_commit_hash_m0": "43c603bd37ae898f",
      "challenge_nonce": "6dbf39676596"
    },
    {
      "tempo": 3,
      "combined_emissions": {
        "HonestEnsemble": 0.372237,
        "HonestBayesian": 0.365571,
        "HonestHeuristic": 0.262191,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "cumulative_tao": {
        "HonestEnsemble": 1.0806,
        "HonestBayesian": 1.0726,
        "HonestHeuristic": 0.823,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0141,
        "SybilCartelB": 0.0055,
        "SybilCartelC": 0.0042,
        "LatencySpoofProxy": 0.0
      },
      "mechid_0_incentives": {
        "HonestEnsemble": 0.378978,
        "HonestBayesian": 0.378902,
        "HonestHeuristic": 0.242121,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "mechid_1_incentives": {
        "HonestEnsemble": 0.35651,
        "HonestBayesian": 0.334467,
        "HonestHeuristic": 0.309023,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "validator_trust_m0": [
        0.9753,
        0.9753,
        0.9714,
        0.7889,
        0.0
      ],
      "validator_dividends": [
        0.4168,
        0.3091,
        0.2207,
        0.0534,
        0.0
      ],
      "coev_edge_cases_ingested": 8,
      "flagged_collateral_uids": [
        3,
        4,
        5,
        6,
        7,
        8,
        9
      ],
      "drand_commit_hash_m0": "8993db50d7343dd9",
      "challenge_nonce": "28f8701ec541"
    },
    {
      "tempo": 4,
      "combined_emissions": {
        "HonestEnsemble": 0.374691,
        "HonestBayesian": 0.369567,
        "HonestHeuristic": 0.255742,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "cumulative_tao": {
        "HonestEnsemble": 1.4552,
        "HonestBayesian": 1.4421,
        "HonestHeuristic": 1.0787,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0141,
        "SybilCartelB": 0.0055,
        "SybilCartelC": 0.0042,
        "LatencySpoofProxy": 0.0
      },
      "mechid_0_incentives": {
        "HonestEnsemble": 0.385137,
        "HonestBayesian": 0.385068,
        "HonestHeuristic": 0.229795,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "mechid_1_incentives": {
        "HonestEnsemble": 0.350318,
        "HonestBayesian": 0.333397,
        "HonestHeuristic": 0.316285,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "validator_trust_m0": [
        0.9992,
        0.9992,
        0.9875,
        0.8876,
        0.0
      ],
      "validator_dividends": [
        0.4111,
        0.3068,
        0.217,
        0.0651,
        0.0
      ],
      "coev_edge_cases_ingested": 8,
      "flagged_collateral_uids": [
        3,
        4,
        5,
        6,
        7,
        8,
        9
      ],
      "drand_commit_hash_m0": "6b46500d26560d29",
      "challenge_nonce": "5eaae50f38b0"
    },
    {
      "tempo": 5,
      "combined_emissions": {
        "HonestEnsemble": 0.375583,
        "HonestBayesian": 0.370549,
        "HonestHeuristic": 0.253868,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "cumulative_tao": {
        "HonestEnsemble": 1.8308,
        "HonestBayesian": 1.8127,
        "HonestHeuristic": 1.3326,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0141,
        "SybilCartelB": 0.0055,
        "SybilCartelC": 0.0042,
        "LatencySpoofProxy": 0.0
      },
      "mechid_0_incentives": {
        "HonestEnsemble": 0.387681,
        "HonestBayesian": 0.387654,
        "HonestHeuristic": 0.224665,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "mechid_1_incentives": {
        "HonestEnsemble": 0.347355,
        "HonestBayesian": 0.330636,
        "HonestHeuristic": 0.322009,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "validator_trust_m0": [
        0.9918,
        0.9695,
        0.9918,
        0.895,
        0.0
      ],
      "validator_dividends": [
        0.4068,
        0.3034,
        0.2148,
        0.075,
        0.0
      ],
      "coev_edge_cases_ingested": 8,
      "flagged_collateral_uids": [
        3,
        4,
        5,
        6,
        7,
        8,
        9
      ],
      "drand_commit_hash_m0": "088f7a41f607ce68",
      "challenge_nonce": "9c8208794fc0"
    },
    {
      "tempo": 6,
      "combined_emissions": {
        "HonestEnsemble": 0.374257,
        "HonestBayesian": 0.366484,
        "HonestHeuristic": 0.259258,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "cumulative_tao": {
        "HonestEnsemble": 2.2051,
        "HonestBayesian": 2.1792,
        "HonestHeuristic": 1.5919,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0141,
        "SybilCartelB": 0.0055,
        "SybilCartelC": 0.0042,
        "LatencySpoofProxy": 0.0
      },
      "mechid_0_incentives": {
        "HonestEnsemble": 0.383378,
        "HonestBayesian": 0.383338,
        "HonestHeuristic": 0.233283,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "mechid_1_incentives": {
        "HonestEnsemble": 0.352975,
        "HonestBayesian": 0.327158,
        "HonestHeuristic": 0.319867,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "validator_trust_m0": [
        0.9812,
        0.969,
        0.9812,
        0.895,
        0.0
      ],
      "validator_dividends": [
        0.403,
        0.3011,
        0.2128,
        0.0832,
        0.0
      ],
      "coev_edge_cases_ingested": 8,
      "flagged_collateral_uids": [
        3,
        4,
        5,
        6,
        7,
        8,
        9
      ],
      "drand_commit_hash_m0": "d7334ae1a80238da",
      "challenge_nonce": "f3a9f25180c7"
    },
    {
      "tempo": 7,
      "combined_emissions": {
        "HonestEnsemble": 0.369314,
        "HonestBayesian": 0.360393,
        "HonestHeuristic": 0.270293,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "cumulative_tao": {
        "HonestEnsemble": 2.5744,
        "HonestBayesian": 2.5396,
        "HonestHeuristic": 1.8622,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0141,
        "SybilCartelB": 0.0055,
        "SybilCartelC": 0.0042,
        "LatencySpoofProxy": 0.0
      },
      "mechid_0_incentives": {
        "HonestEnsemble": 0.376062,
        "HonestBayesian": 0.376002,
        "HonestHeuristic": 0.247936,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "mechid_1_incentives": {
        "HonestEnsemble": 0.353569,
        "HonestBayesian": 0.323973,
        "HonestHeuristic": 0.322458,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "validator_trust_m0": [
        1.0,
        0.9811,
        0.9912,
        0.895,
        0.0
      ],
      "validator_dividends": [
        0.4005,
        0.299,
        0.2111,
        0.0894,
        0.0
      ],
      "coev_edge_cases_ingested": 8,
      "flagged_collateral_uids": [
        3,
        4,
        5,
        6,
        7,
        8,
        9
      ],
      "drand_commit_hash_m0": "af36f6bba8602886",
      "challenge_nonce": "5904eb0f82a3"
    },
    {
      "tempo": 8,
      "combined_emissions": {
        "HonestEnsemble": 0.362036,
        "HonestBayesian": 0.361654,
        "HonestHeuristic": 0.27631,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "cumulative_tao": {
        "HonestEnsemble": 2.9364,
        "HonestBayesian": 2.9012,
        "HonestHeuristic": 2.1385,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0141,
        "SybilCartelB": 0.0055,
        "SybilCartelC": 0.0042,
        "LatencySpoofProxy": 0.0
      },
      "mechid_0_incentives": {
        "HonestEnsemble": 0.369336,
        "HonestBayesian": 0.375462,
        "HonestHeuristic": 0.255202,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "mechid_1_incentives": {
        "HonestEnsemble": 0.345002,
        "HonestBayesian": 0.329436,
        "HonestHeuristic": 0.325562,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "validator_trust_m0": [
        0.9973,
        0.9941,
        0.9841,
        0.895,
        0.0
      ],
      "validator_dividends": [
        0.3981,
        0.2984,
        0.2093,
        0.0942,
        0.0
      ],
      "coev_edge_cases_ingested": 8,
      "flagged_collateral_uids": [
        3,
        4,
        5,
        6,
        7,
        8,
        9
      ],
      "drand_commit_hash_m0": "fbd2d06eb3e7ebd6",
      "challenge_nonce": "f4cb4e18c635"
    },
    {
      "tempo": 9,
      "combined_emissions": {
        "HonestEnsemble": 0.367395,
        "HonestBayesian": 0.366558,
        "HonestHeuristic": 0.266047,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "cumulative_tao": {
        "HonestEnsemble": 3.3038,
        "HonestBayesian": 3.2678,
        "HonestHeuristic": 2.4045,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0141,
        "SybilCartelB": 0.0055,
        "SybilCartelC": 0.0042,
        "LatencySpoofProxy": 0.0
      },
      "mechid_0_incentives": {
        "HonestEnsemble": 0.377001,
        "HonestBayesian": 0.383134,
        "HonestHeuristic": 0.239865,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "mechid_1_incentives": {
        "HonestEnsemble": 0.344982,
        "HonestBayesian": 0.32788,
        "HonestHeuristic": 0.327138,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "validator_trust_m0": [
        0.997,
        0.9947,
        0.9902,
        0.895,
        0.0
      ],
      "validator_dividends": [
        0.3961,
        0.2978,
        0.2082,
        0.0979,
        0.0
      ],
      "coev_edge_cases_ingested": 8,
      "flagged_collateral_uids": [
        3,
        4,
        5,
        6,
        7,
        8,
        9
      ],
      "drand_commit_hash_m0": "ca8536bcb6a1d273",
      "challenge_nonce": "cda2a9d1bf2f"
    },
    {
      "tempo": 10,
      "combined_emissions": {
        "HonestEnsemble": 0.375131,
        "HonestBayesian": 0.369196,
        "HonestHeuristic": 0.255673,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "cumulative_tao": {
        "HonestEnsemble": 3.679,
        "HonestBayesian": 3.637,
        "HonestHeuristic": 2.6602,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0141,
        "SybilCartelB": 0.0055,
        "SybilCartelC": 0.0042,
        "LatencySpoofProxy": 0.0
      },
      "mechid_0_incentives": {
        "HonestEnsemble": 0.385775,
        "HonestBayesian": 0.3888,
        "HonestHeuristic": 0.225425,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "mechid_1_incentives": {
        "HonestEnsemble": 0.350296,
        "HonestBayesian": 0.323452,
        "HonestHeuristic": 0.326253,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "validator_trust_m0": [
        0.9933,
        0.9933,
        0.9507,
        0.895,
        0.0
      ],
      "validator_dividends": [
        0.3951,
        0.2981,
        0.2057,
        0.1011,
        0.0
      ],
      "coev_edge_cases_ingested": 8,
      "flagged_collateral_uids": [
        3,
        4,
        5,
        6,
        7,
        8,
        9
      ],
      "drand_commit_hash_m0": "27bf9d65f4499912",
      "challenge_nonce": "078184e3756a"
    },
    {
      "tempo": 11,
      "combined_emissions": {
        "HonestEnsemble": 0.374197,
        "HonestBayesian": 0.366107,
        "HonestHeuristic": 0.259697,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "cumulative_tao": {
        "HonestEnsemble": 4.0532,
        "HonestBayesian": 4.0031,
        "HonestHeuristic": 2.9199,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0141,
        "SybilCartelB": 0.0055,
        "SybilCartelC": 0.0042,
        "LatencySpoofProxy": 0.0
      },
      "mechid_0_incentives": {
        "HonestEnsemble": 0.383965,
        "HonestBayesian": 0.385606,
        "HonestHeuristic": 0.230429,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "mechid_1_incentives": {
        "HonestEnsemble": 0.351404,
        "HonestBayesian": 0.320609,
        "HonestHeuristic": 0.327988,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "validator_trust_m0": [
        0.9914,
        0.9901,
        0.9826,
        0.895,
        0.0
      ],
      "validator_dividends": [
        0.3936,
        0.2976,
        0.2051,
        0.1036,
        0.0
      ],
      "coev_edge_cases_ingested": 8,
      "flagged_collateral_uids": [
        3,
        4,
        5,
        6,
        7,
        8,
        9
      ],
      "drand_commit_hash_m0": "47d6bb6faf714926",
      "challenge_nonce": "2da450f9dbac"
    },
    {
      "tempo": 12,
      "combined_emissions": {
        "HonestEnsemble": 0.37163,
        "HonestBayesian": 0.366069,
        "HonestHeuristic": 0.262301,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "cumulative_tao": {
        "HonestEnsemble": 4.4248,
        "HonestBayesian": 4.3692,
        "HonestHeuristic": 3.1822,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0141,
        "SybilCartelB": 0.0055,
        "SybilCartelC": 0.0042,
        "LatencySpoofProxy": 0.0
      },
      "mechid_0_incentives": {
        "HonestEnsemble": 0.382813,
        "HonestBayesian": 0.385082,
        "HonestHeuristic": 0.232105,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "mechid_1_incentives": {
        "HonestEnsemble": 0.345535,
        "HonestBayesian": 0.321707,
        "HonestHeuristic": 0.332758,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "validator_trust_m0": [
        1.0,
        0.999,
        0.9868,
        0.895,
        0.0
      ],
      "validator_dividends": [
        0.3927,
        0.2974,
        0.2046,
        0.1054,
        0.0
      ],
      "coev_edge_cases_ingested": 8,
      "flagged_collateral_uids": [
        3,
        4,
        5,
        6,
        7,
        8,
        9
      ],
      "drand_commit_hash_m0": "2f05baab50be9805",
      "challenge_nonce": "0af87afd415e"
    },
    {
      "tempo": 13,
      "combined_emissions": {
        "HonestEnsemble": 0.378087,
        "HonestBayesian": 0.370604,
        "HonestHeuristic": 0.251309,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "cumulative_tao": {
        "HonestEnsemble": 4.8029,
        "HonestBayesian": 4.7398,
        "HonestHeuristic": 3.4335,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0141,
        "SybilCartelB": 0.0055,
        "SybilCartelC": 0.0042,
        "LatencySpoofProxy": 0.0
      },
      "mechid_0_incentives": {
        "HonestEnsemble": 0.39271,
        "HonestBayesian": 0.391848,
        "HonestHeuristic": 0.215442,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "mechid_1_incentives": {
        "HonestEnsemble": 0.343966,
        "HonestBayesian": 0.321036,
        "HonestHeuristic": 0.334999,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "validator_trust_m0": [
        0.9777,
        0.9664,
        0.993,
        0.895,
        0.0
      ],
      "validator_dividends": [
        0.3913,
        0.296,
        0.2053,
        0.1073,
        0.0
      ],
      "coev_edge_cases_ingested": 8,
      "flagged_collateral_uids": [
        3,
        4,
        5,
        6,
        7,
        8,
        9
      ],
      "drand_commit_hash_m0": "728bfb633829219b",
      "challenge_nonce": "6219e75b8513"
    },
    {
      "tempo": 14,
      "combined_emissions": {
        "HonestEnsemble": 0.376187,
        "HonestBayesian": 0.366304,
        "HonestHeuristic": 0.257509,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "cumulative_tao": {
        "HonestEnsemble": 5.1791,
        "HonestBayesian": 5.1061,
        "HonestHeuristic": 3.691,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0141,
        "SybilCartelB": 0.0055,
        "SybilCartelC": 0.0042,
        "LatencySpoofProxy": 0.0
      },
      "mechid_0_incentives": {
        "HonestEnsemble": 0.386812,
        "HonestBayesian": 0.387436,
        "HonestHeuristic": 0.225752,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "mechid_1_incentives": {
        "HonestEnsemble": 0.351396,
        "HonestBayesian": 0.316998,
        "HonestHeuristic": 0.331606,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "validator_trust_m0": [
        0.9995,
        0.957,
        0.998,
        0.895,
        0.0
      ],
      "validator_dividends": [
        0.3917,
        0.2938,
        0.2058,
        0.1087,
        0.0
      ],
      "coev_edge_cases_ingested": 8,
      "flagged_collateral_uids": [
        3,
        4,
        5,
        6,
        7,
        8,
        9
      ],
      "drand_commit_hash_m0": "0f4fdfd24a290574",
      "challenge_nonce": "37c92513e501"
    },
    {
      "tempo": 15,
      "combined_emissions": {
        "HonestEnsemble": 0.376928,
        "HonestBayesian": 0.36526,
        "HonestHeuristic": 0.257812,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "cumulative_tao": {
        "HonestEnsemble": 5.556,
        "HonestBayesian": 5.4713,
        "HonestHeuristic": 3.9488,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0141,
        "SybilCartelB": 0.0055,
        "SybilCartelC": 0.0042,
        "LatencySpoofProxy": 0.0
      },
      "mechid_0_incentives": {
        "HonestEnsemble": 0.387147,
        "HonestBayesian": 0.386754,
        "HonestHeuristic": 0.226099,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "mechid_1_incentives": {
        "HonestEnsemble": 0.353084,
        "HonestBayesian": 0.315109,
        "HonestHeuristic": 0.331807,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "validator_trust_m0": [
        0.9796,
        0.9645,
        0.9796,
        0.895,
        0.0
      ],
      "validator_dividends": [
        0.391,
        0.2931,
        0.2057,
        0.1101,
        0.0
      ],
      "coev_edge_cases_ingested": 8,
      "flagged_collateral_uids": [
        3,
        4,
        5,
        6,
        7,
        8,
        9
      ],
      "drand_commit_hash_m0": "28c6e25a95a05632",
      "challenge_nonce": "b293bb76e375"
    },
    {
      "tempo": 16,
      "combined_emissions": {
        "HonestEnsemble": 0.378949,
        "HonestBayesian": 0.37106,
        "HonestHeuristic": 0.249991,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "cumulative_tao": {
        "HonestEnsemble": 5.9349,
        "HonestBayesian": 5.8424,
        "HonestHeuristic": 4.1988,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0141,
        "SybilCartelB": 0.0055,
        "SybilCartelC": 0.0042,
        "LatencySpoofProxy": 0.0
      },
      "mechid_0_incentives": {
        "HonestEnsemble": 0.393039,
        "HonestBayesian": 0.393239,
        "HonestHeuristic": 0.213722,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "mechid_1_incentives": {
        "HonestEnsemble": 0.346072,
        "HonestBayesian": 0.31931,
        "HonestHeuristic": 0.334618,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "validator_trust_m0": [
        0.9886,
        0.9886,
        0.9727,
        0.895,
        0.0
      ],
      "validator_dividends": [
        0.3904,
        0.2938,
        0.2048,
        0.1109,
        0.0
      ],
      "coev_edge_cases_ingested": 8,
      "flagged_collateral_uids": [
        3,
        4,
        5,
        6,
        7,
        8,
        9
      ],
      "drand_commit_hash_m0": "7ea7c9eae9adc318",
      "challenge_nonce": "fa22f6645257"
    },
    {
      "tempo": 17,
      "combined_emissions": {
        "HonestEnsemble": 0.382631,
        "HonestBayesian": 0.375695,
        "HonestHeuristic": 0.241674,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "cumulative_tao": {
        "HonestEnsemble": 6.3176,
        "HonestBayesian": 6.2181,
        "HonestHeuristic": 4.4405,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0141,
        "SybilCartelB": 0.0055,
        "SybilCartelC": 0.0042,
        "LatencySpoofProxy": 0.0
      },
      "mechid_0_incentives": {
        "HonestEnsemble": 0.399515,
        "HonestBayesian": 0.399353,
        "HonestHeuristic": 0.201131,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "mechid_1_incentives": {
        "HonestEnsemble": 0.343233,
        "HonestBayesian": 0.320493,
        "HonestHeuristic": 0.336273,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "validator_trust_m0": [
        0.9671,
        0.9556,
        0.9686,
        0.895,
        0.0
      ],
      "validator_dividends": [
        0.3897,
        0.2933,
        0.2048,
        0.1122,
        0.0
      ],
      "coev_edge_cases_ingested": 8,
      "flagged_collateral_uids": [
        3,
        4,
        5,
        6,
        7,
        8,
        9
      ],
      "drand_commit_hash_m0": "fe92bcf17d7d6394",
      "challenge_nonce": "7d1be15ae976"
    },
    {
      "tempo": 18,
      "combined_emissions": {
        "HonestEnsemble": 0.38123,
        "HonestBayesian": 0.37187,
        "HonestHeuristic": 0.2469,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "cumulative_tao": {
        "HonestEnsemble": 6.6988,
        "HonestBayesian": 6.5899,
        "HonestHeuristic": 4.6874,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0141,
        "SybilCartelB": 0.0055,
        "SybilCartelC": 0.0042,
        "LatencySpoofProxy": 0.0
      },
      "mechid_0_incentives": {
        "HonestEnsemble": 0.394867,
        "HonestBayesian": 0.394732,
        "HonestHeuristic": 0.210401,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "mechid_1_incentives": {
        "HonestEnsemble": 0.34941,
        "HonestBayesian": 0.318525,
        "HonestHeuristic": 0.332065,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "validator_trust_m0": [
        0.9937,
        0.9828,
        0.9937,
        0.895,
        0.0
      ],
      "validator_dividends": [
        0.3895,
        0.2932,
        0.2048,
        0.1124,
        0.0
      ],
      "coev_edge_cases_ingested": 8,
      "flagged_collateral_uids": [
        3,
        4,
        5,
        6,
        7,
        8,
        9
      ],
      "drand_commit_hash_m0": "8f2968e0f3403414",
      "challenge_nonce": "7810fbc60bd4"
    },
    {
      "tempo": 19,
      "combined_emissions": {
        "HonestEnsemble": 0.377286,
        "HonestBayesian": 0.368117,
        "HonestHeuristic": 0.254597,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "cumulative_tao": {
        "HonestEnsemble": 7.0761,
        "HonestBayesian": 6.9581,
        "HonestHeuristic": 4.942,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0141,
        "SybilCartelB": 0.0055,
        "SybilCartelC": 0.0042,
        "LatencySpoofProxy": 0.0
      },
      "mechid_0_incentives": {
        "HonestEnsemble": 0.389457,
        "HonestBayesian": 0.389475,
        "HonestHeuristic": 0.221068,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "mechid_1_incentives": {
        "HonestEnsemble": 0.348889,
        "HonestBayesian": 0.31828,
        "HonestHeuristic": 0.332831,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "validator_trust_m0": [
        0.9823,
        0.9823,
        0.9752,
        0.895,
        0.0
      ],
      "validator_dividends": [
        0.3889,
        0.2938,
        0.2044,
        0.1129,
        0.0
      ],
      "coev_edge_cases_ingested": 8,
      "flagged_collateral_uids": [
        3,
        4,
        5,
        6,
        7,
        8,
        9
      ],
      "drand_commit_hash_m0": "c6eacc27bbe169fa",
      "challenge_nonce": "7297e72c57f0"
    },
    {
      "tempo": 20,
      "combined_emissions": {
        "HonestEnsemble": 0.373071,
        "HonestBayesian": 0.367287,
        "HonestHeuristic": 0.259641,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "cumulative_tao": {
        "HonestEnsemble": 7.4492,
        "HonestBayesian": 7.3254,
        "HonestHeuristic": 5.2016,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0141,
        "SybilCartelB": 0.0055,
        "SybilCartelC": 0.0042,
        "LatencySpoofProxy": 0.0
      },
      "mechid_0_incentives": {
        "HonestEnsemble": 0.386738,
        "HonestBayesian": 0.386767,
        "HonestHeuristic": 0.226495,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "mechid_1_incentives": {
        "HonestEnsemble": 0.341183,
        "HonestBayesian": 0.321834,
        "HonestHeuristic": 0.336982,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "validator_trust_m0": [
        1.0,
        0.9899,
        0.9824,
        0.895,
        0.0
      ],
      "validator_dividends": [
        0.3892,
        0.294,
        0.2038,
        0.113,
        0.0
      ],
      "coev_edge_cases_ingested": 8,
      "flagged_collateral_uids": [
        3,
        4,
        5,
        6,
        7,
        8,
        9
      ],
      "drand_commit_hash_m0": "a696303c80814ce2",
      "challenge_nonce": "0a700b89a238"
    },
    {
      "tempo": 21,
      "combined_emissions": {
        "HonestEnsemble": 0.370576,
        "HonestBayesian": 0.365687,
        "HonestHeuristic": 0.263737,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "cumulative_tao": {
        "HonestEnsemble": 7.8197,
        "HonestBayesian": 7.691,
        "HonestHeuristic": 5.4654,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0141,
        "SybilCartelB": 0.0055,
        "SybilCartelC": 0.0042,
        "LatencySpoofProxy": 0.0
      },
      "mechid_0_incentives": {
        "HonestEnsemble": 0.384152,
        "HonestBayesian": 0.384145,
        "HonestHeuristic": 0.231703,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "mechid_1_incentives": {
        "HonestEnsemble": 0.338898,
        "HonestBayesian": 0.32262,
        "HonestHeuristic": 0.338483,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "validator_trust_m0": [
        0.9752,
        0.9752,
        0.9708,
        0.895,
        0.0
      ],
      "validator_dividends": [
        0.3886,
        0.2942,
        0.2036,
        0.1135,
        0.0
      ],
      "coev_edge_cases_ingested": 8,
      "flagged_collateral_uids": [
        3,
        4,
        5,
        6,
        7,
        8,
        9
      ],
      "drand_commit_hash_m0": "a32810cdfde209e5",
      "challenge_nonce": "b4b82845a26e"
    },
    {
      "tempo": 22,
      "combined_emissions": {
        "HonestEnsemble": 0.377978,
        "HonestBayesian": 0.369234,
        "HonestHeuristic": 0.252788,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "cumulative_tao": {
        "HonestEnsemble": 8.1977,
        "HonestBayesian": 8.0603,
        "HonestHeuristic": 5.7182,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0141,
        "SybilCartelB": 0.0055,
        "SybilCartelC": 0.0042,
        "LatencySpoofProxy": 0.0
      },
      "mechid_0_incentives": {
        "HonestEnsemble": 0.390617,
        "HonestBayesian": 0.390695,
        "HonestHeuristic": 0.218688,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "mechid_1_incentives": {
        "HonestEnsemble": 0.348486,
        "HonestBayesian": 0.319157,
        "HonestHeuristic": 0.332357,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "validator_trust_m0": [
        0.949,
        0.9353,
        0.949,
        0.875,
        0.0
      ],
      "validator_dividends": [
        0.3884,
        0.2936,
        0.2039,
        0.1142,
        0.0
      ],
      "coev_edge_cases_ingested": 8,
      "flagged_collateral_uids": [
        3,
        4,
        5,
        6,
        7,
        8,
        9
      ],
      "drand_commit_hash_m0": "2f35129db4bfdbfa",
      "challenge_nonce": "08fd12bf8b83"
    },
    {
      "tempo": 23,
      "combined_emissions": {
        "HonestEnsemble": 0.375093,
        "HonestBayesian": 0.365633,
        "HonestHeuristic": 0.259274,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "cumulative_tao": {
        "HonestEnsemble": 8.5728,
        "HonestBayesian": 8.4259,
        "HonestHeuristic": 5.9774,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0141,
        "SybilCartelB": 0.0055,
        "SybilCartelC": 0.0042,
        "LatencySpoofProxy": 0.0
      },
      "mechid_0_incentives": {
        "HonestEnsemble": 0.385615,
        "HonestBayesian": 0.385672,
        "HonestHeuristic": 0.228713,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "mechid_1_incentives": {
        "HonestEnsemble": 0.350544,
        "HonestBayesian": 0.318874,
        "HonestHeuristic": 0.330582,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "validator_trust_m0": [
        0.9581,
        0.936,
        0.9581,
        0.8812,
        0.0
      ],
      "validator_dividends": [
        0.3884,
        0.2925,
        0.2043,
        0.1148,
        0.0
      ],
      "coev_edge_cases_ingested": 8,
      "flagged_collateral_uids": [
        3,
        4,
        5,
        6,
        7,
        8,
        9
      ],
      "drand_commit_hash_m0": "053b6f0384779a68",
      "challenge_nonce": "914c5857f377"
    },
    {
      "tempo": 24,
      "combined_emissions": {
        "HonestEnsemble": 0.371098,
        "HonestBayesian": 0.364966,
        "HonestHeuristic": 0.263936,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "cumulative_tao": {
        "HonestEnsemble": 8.9439,
        "HonestBayesian": 8.7909,
        "HonestHeuristic": 6.2414,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0141,
        "SybilCartelB": 0.0055,
        "SybilCartelC": 0.0042,
        "LatencySpoofProxy": 0.0
      },
      "mechid_0_incentives": {
        "HonestEnsemble": 0.383315,
        "HonestBayesian": 0.383329,
        "HonestHeuristic": 0.233356,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "mechid_1_incentives": {
        "HonestEnsemble": 0.342593,
        "HonestBayesian": 0.322119,
        "HonestHeuristic": 0.335288,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "validator_trust_m0": [
        0.9613,
        0.9388,
        0.9613,
        0.8828,
        0.0
      ],
      "validator_dividends": [
        0.3886,
        0.2918,
        0.2045,
        0.1151,
        0.0
      ],
      "coev_edge_cases_ingested": 8,
      "flagged_collateral_uids": [
        3,
        4,
        5,
        6,
        7,
        8,
        9
      ],
      "drand_commit_hash_m0": "d53d85ed5df25364",
      "challenge_nonce": "978c852934d7"
    },
    {
      "tempo": 25,
      "combined_emissions": {
        "HonestEnsemble": 0.368727,
        "HonestBayesian": 0.363643,
        "HonestHeuristic": 0.26763,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "cumulative_tao": {
        "HonestEnsemble": 9.3126,
        "HonestBayesian": 9.1545,
        "HonestHeuristic": 6.509,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0141,
        "SybilCartelB": 0.0055,
        "SybilCartelC": 0.0042,
        "LatencySpoofProxy": 0.0
      },
      "mechid_0_incentives": {
        "HonestEnsemble": 0.382053,
        "HonestBayesian": 0.380345,
        "HonestHeuristic": 0.237602,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "mechid_1_incentives": {
        "HonestEnsemble": 0.337631,
        "HonestBayesian": 0.324673,
        "HonestHeuristic": 0.337696,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "validator_trust_m0": [
        1.0,
        0.9626,
        0.9918,
        0.895,
        0.0
      ],
      "validator_dividends": [
        0.3895,
        0.2908,
        0.2048,
        0.1149,
        0.0
      ],
      "coev_edge_cases_ingested": 8,
      "flagged_collateral_uids": [
        3,
        4,
        5,
        6,
        7,
        8,
        9
      ],
      "drand_commit_hash_m0": "4d4d804b96efeb9a",
      "challenge_nonce": "c1ecd765ab3e"
    },
    {
      "tempo": 26,
      "combined_emissions": {
        "HonestEnsemble": 0.367231,
        "HonestBayesian": 0.360974,
        "HonestHeuristic": 0.271795,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "cumulative_tao": {
        "HonestEnsemble": 9.6799,
        "HonestBayesian": 9.5155,
        "HonestHeuristic": 6.7808,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0141,
        "SybilCartelB": 0.0055,
        "SybilCartelC": 0.0042,
        "LatencySpoofProxy": 0.0
      },
      "mechid_0_incentives": {
        "HonestEnsemble": 0.377453,
        "HonestBayesian": 0.377381,
        "HonestHeuristic": 0.245166,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "mechid_1_incentives": {
        "HonestEnsemble": 0.343378,
        "HonestBayesian": 0.322691,
        "HonestHeuristic": 0.333931,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "validator_trust_m0": [
        0.9953,
        0.9726,
        0.9949,
        0.895,
        0.0
      ],
      "validator_dividends": [
        0.3897,
        0.2905,
        0.2051,
        0.1147,
        0.0
      ],
      "coev_edge_cases_ingested": 8,
      "flagged_collateral_uids": [
        3,
        4,
        5,
        6,
        7,
        8,
        9
      ],
      "drand_commit_hash_m0": "c7111142350bd8ec",
      "challenge_nonce": "1e3af0f324fe"
    },
    {
      "tempo": 27,
      "combined_emissions": {
        "HonestEnsemble": 0.369158,
        "HonestBayesian": 0.360197,
        "HonestHeuristic": 0.270646,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "cumulative_tao": {
        "HonestEnsemble": 10.049,
        "HonestBayesian": 9.8757,
        "HonestHeuristic": 7.0514,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0141,
        "SybilCartelB": 0.0055,
        "SybilCartelC": 0.0042,
        "LatencySpoofProxy": 0.0
      },
      "mechid_0_incentives": {
        "HonestEnsemble": 0.378149,
        "HonestBayesian": 0.377399,
        "HonestHeuristic": 0.244452,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "mechid_1_incentives": {
        "HonestEnsemble": 0.348177,
        "HonestBayesian": 0.320058,
        "HonestHeuristic": 0.331764,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "validator_trust_m0": [
        0.9998,
        0.9998,
        0.9716,
        0.895,
        0.0
      ],
      "validator_dividends": [
        0.3898,
        0.2921,
        0.2038,
        0.1143,
        0.0
      ],
      "coev_edge_cases_ingested": 8,
      "flagged_collateral_uids": [
        3,
        4,
        5,
        6,
        7,
        8,
        9
      ],
      "drand_commit_hash_m0": "ba630245698d8a17",
      "challenge_nonce": "341124ffef10"
    },
    {
      "tempo": 28,
      "combined_emissions": {
        "HonestEnsemble": 0.373342,
        "HonestBayesian": 0.367471,
        "HonestHeuristic": 0.259187,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "cumulative_tao": {
        "HonestEnsemble": 10.4224,
        "HonestBayesian": 10.2432,
        "HonestHeuristic": 7.3106,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0141,
        "SybilCartelB": 0.0055,
        "SybilCartelC": 0.0042,
        "LatencySpoofProxy": 0.0
      },
      "mechid_0_incentives": {
        "HonestEnsemble": 0.387025,
        "HonestBayesian": 0.386507,
        "HonestHeuristic": 0.226467,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "mechid_1_incentives": {
        "HonestEnsemble": 0.341415,
        "HonestBayesian": 0.323053,
        "HonestHeuristic": 0.335532,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "validator_trust_m0": [
        0.9953,
        0.9953,
        0.9835,
        0.895,
        0.0
      ],
      "validator_dividends": [
        0.3894,
        0.2932,
        0.2034,
        0.114,
        0.0
      ],
      "coev_edge_cases_ingested": 8,
      "flagged_collateral_uids": [
        3,
        4,
        5,
        6,
        7,
        8,
        9
      ],
      "drand_commit_hash_m0": "f4a7c6175f90ef7f",
      "challenge_nonce": "cf9b634dcb59"
    },
    {
      "tempo": 29,
      "combined_emissions": {
        "HonestEnsemble": 0.374912,
        "HonestBayesian": 0.36961,
        "HonestHeuristic": 0.255477,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "cumulative_tao": {
        "HonestEnsemble": 10.7973,
        "HonestBayesian": 10.6128,
        "HonestHeuristic": 7.5661,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0141,
        "SybilCartelB": 0.0055,
        "SybilCartelC": 0.0042,
        "LatencySpoofProxy": 0.0
      },
      "mechid_0_incentives": {
        "HonestEnsemble": 0.389762,
        "HonestBayesian": 0.389435,
        "HonestHeuristic": 0.220803,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "mechid_1_incentives": {
        "HonestEnsemble": 0.340263,
        "HonestBayesian": 0.323352,
        "HonestHeuristic": 0.336385,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "validator_trust_m0": [
        0.9913,
        0.9913,
        0.9745,
        0.895,
        0.0
      ],
      "validator_dividends": [
        0.3892,
        0.2939,
        0.2029,
        0.114,
        0.0
      ],
      "coev_edge_cases_ingested": 8,
      "flagged_collateral_uids": [
        3,
        4,
        5,
        6,
        7,
        8,
        9
      ],
      "drand_commit_hash_m0": "91721186040fd777",
      "challenge_nonce": "a33142668ab4"
    },
    {
      "tempo": 30,
      "combined_emissions": {
        "HonestEnsemble": 0.375858,
        "HonestBayesian": 0.368414,
        "HonestHeuristic": 0.255728,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "cumulative_tao": {
        "HonestEnsemble": 11.1731,
        "HonestBayesian": 10.9812,
        "HonestHeuristic": 7.8218,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0141,
        "SybilCartelB": 0.0055,
        "SybilCartelC": 0.0042,
        "LatencySpoofProxy": 0.0
      },
      "mechid_0_incentives": {
        "HonestEnsemble": 0.389167,
        "HonestBayesian": 0.388763,
        "HonestHeuristic": 0.222069,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "mechid_1_incentives": {
        "HonestEnsemble": 0.344804,
        "HonestBayesian": 0.320931,
        "HonestHeuristic": 0.334265,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "validator_trust_m0": [
        0.9972,
        0.9968,
        0.9967,
        0.895,
        0.0
      ],
      "validator_dividends": [
        0.3888,
        0.2943,
        0.2032,
        0.1137,
        0.0
      ],
      "coev_edge_cases_ingested": 8,
      "flagged_collateral_uids": [
        3,
        4,
        5,
        6,
        7,
        8,
        9
      ],
      "drand_commit_hash_m0": "255a4a5cf31d90e1",
      "challenge_nonce": "ce888565657f"
    },
    {
      "tempo": 31,
      "combined_emissions": {
        "HonestEnsemble": 0.375121,
        "HonestBayesian": 0.368764,
        "HonestHeuristic": 0.256115,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "cumulative_tao": {
        "HonestEnsemble": 11.5483,
        "HonestBayesian": 11.3499,
        "HonestHeuristic": 8.0779,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0141,
        "SybilCartelB": 0.0055,
        "SybilCartelC": 0.0042,
        "LatencySpoofProxy": 0.0
      },
      "mechid_0_incentives": {
        "HonestEnsemble": 0.389054,
        "HonestBayesian": 0.388889,
        "HonestHeuristic": 0.222057,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "mechid_1_incentives": {
        "HonestEnsemble": 0.342611,
        "HonestBayesian": 0.321804,
        "HonestHeuristic": 0.335585,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "validator_trust_m0": [
        0.9909,
        0.9909,
        0.9775,
        0.895,
        0.0
      ],
      "validator_dividends": [
        0.3887,
        0.2948,
        0.2028,
        0.1137,
        0.0
      ],
      "coev_edge_cases_ingested": 8,
      "flagged_collateral_uids": [
        3,
        4,
        5,
        6,
        7,
        8,
        9
      ],
      "drand_commit_hash_m0": "2192904df9a89942",
      "challenge_nonce": "1612b3e4f32c"
    },
    {
      "tempo": 32,
      "combined_emissions": {
        "HonestEnsemble": 0.37099,
        "HonestBayesian": 0.367382,
        "HonestHeuristic": 0.261629,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "cumulative_tao": {
        "HonestEnsemble": 11.9192,
        "HonestBayesian": 11.7173,
        "HonestHeuristic": 8.3396,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0141,
        "SybilCartelB": 0.0055,
        "SybilCartelC": 0.0042,
        "LatencySpoofProxy": 0.0
      },
      "mechid_0_incentives": {
        "HonestEnsemble": 0.386353,
        "HonestBayesian": 0.384933,
        "HonestHeuristic": 0.228714,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "mechid_1_incentives": {
        "HonestEnsemble": 0.335143,
        "HonestBayesian": 0.326427,
        "HonestHeuristic": 0.33843,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "validator_trust_m0": [
        0.9974,
        0.9871,
        0.9974,
        0.895,
        0.0
      ],
      "validator_dividends": [
        0.3886,
        0.2945,
        0.2034,
        0.1135,
        0.0
      ],
      "coev_edge_cases_ingested": 8,
      "flagged_collateral_uids": [
        3,
        4,
        5,
        6,
        7,
        8,
        9
      ],
      "drand_commit_hash_m0": "8c6f6384644bfc9b",
      "challenge_nonce": "9e7d1e22d861"
    },
    {
      "tempo": 33,
      "combined_emissions": {
        "HonestEnsemble": 0.374202,
        "HonestBayesian": 0.37308,
        "HonestHeuristic": 0.252718,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "cumulative_tao": {
        "HonestEnsemble": 12.2934,
        "HonestBayesian": 12.0904,
        "HonestHeuristic": 8.5923,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0141,
        "SybilCartelB": 0.0055,
        "SybilCartelC": 0.0042,
        "LatencySpoofProxy": 0.0
      },
      "mechid_0_incentives": {
        "HonestEnsemble": 0.392698,
        "HonestBayesian": 0.392352,
        "HonestHeuristic": 0.21495,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "mechid_1_incentives": {
        "HonestEnsemble": 0.331046,
        "HonestBayesian": 0.328113,
        "HonestHeuristic": 0.340841,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "validator_trust_m0": [
        0.9776,
        0.9817,
        0.9577,
        0.895,
        0.0
      ],
      "validator_dividends": [
        0.3884,
        0.2952,
        0.2026,
        0.1139,
        0.0
      ],
      "coev_edge_cases_ingested": 8,
      "flagged_collateral_uids": [
        3,
        4,
        5,
        6,
        7,
        8,
        9
      ],
      "drand_commit_hash_m0": "c05c07a5b975aaa1",
      "challenge_nonce": "cf1d1999259b"
    },
    {
      "tempo": 34,
      "combined_emissions": {
        "HonestEnsemble": 0.380696,
        "HonestBayesian": 0.376856,
        "HonestHeuristic": 0.242448,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "cumulative_tao": {
        "HonestEnsemble": 12.6741,
        "HonestBayesian": 12.4673,
        "HonestHeuristic": 8.8347,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0141,
        "SybilCartelB": 0.0055,
        "SybilCartelC": 0.0042,
        "LatencySpoofProxy": 0.0
      },
      "mechid_0_incentives": {
        "HonestEnsemble": 0.399235,
        "HonestBayesian": 0.398994,
        "HonestHeuristic": 0.201772,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "mechid_1_incentives": {
        "HonestEnsemble": 0.337438,
        "HonestBayesian": 0.325201,
        "HonestHeuristic": 0.337361,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "validator_trust_m0": [
        0.9786,
        0.9786,
        0.9567,
        0.895,
        0.0
      ],
      "validator_dividends": [
        0.3883,
        0.2955,
        0.202,
        0.1142,
        0.0
      ],
      "coev_edge_cases_ingested": 8,
      "flagged_collateral_uids": [
        3,
        4,
        5,
        6,
        7,
        8,
        9
      ],
      "drand_commit_hash_m0": "5a8b56a487fe7c7a",
      "challenge_nonce": "8be25d509867"
    },
    {
      "tempo": 35,
      "combined_emissions": {
        "HonestEnsemble": 0.374271,
        "HonestBayesian": 0.369774,
        "HonestHeuristic": 0.255955,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "cumulative_tao": {
        "HonestEnsemble": 13.0484,
        "HonestBayesian": 12.837,
        "HonestHeuristic": 9.0907,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0141,
        "SybilCartelB": 0.0055,
        "SybilCartelC": 0.0042,
        "LatencySpoofProxy": 0.0
      },
      "mechid_0_incentives": {
        "HonestEnsemble": 0.389553,
        "HonestBayesian": 0.389172,
        "HonestHeuristic": 0.221275,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "mechid_1_incentives": {
        "HonestEnsemble": 0.338613,
        "HonestBayesian": 0.324513,
        "HonestHeuristic": 0.336874,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "validator_trust_m0": [
        0.9937,
        0.986,
        0.9937,
        0.895,
        0.0
      ],
      "validator_dividends": [
        0.3882,
        0.2951,
        0.2026,
        0.114,
        0.0
      ],
      "coev_edge_cases_ingested": 8,
      "flagged_collateral_uids": [
        3,
        4,
        5,
        6,
        7,
        8,
        9
      ],
      "drand_commit_hash_m0": "a3fafe8ebb00feb0",
      "challenge_nonce": "9d22fb5c00d6"
    },
    {
      "tempo": 36,
      "combined_emissions": {
        "HonestEnsemble": 0.373095,
        "HonestBayesian": 0.371417,
        "HonestHeuristic": 0.255488,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "cumulative_tao": {
        "HonestEnsemble": 13.4215,
        "HonestBayesian": 13.2085,
        "HonestHeuristic": 9.3462,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0141,
        "SybilCartelB": 0.0055,
        "SybilCartelC": 0.0042,
        "LatencySpoofProxy": 0.0
      },
      "mechid_0_incentives": {
        "HonestEnsemble": 0.390447,
        "HonestBayesian": 0.390188,
        "HonestHeuristic": 0.219365,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "mechid_1_incentives": {
        "HonestEnsemble": 0.332606,
        "HonestBayesian": 0.32762,
        "HonestHeuristic": 0.339774,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "validator_trust_m0": [
        0.9962,
        0.9626,
        0.9962,
        0.895,
        0.0
      ],
      "validator_dividends": [
        0.389,
        0.2934,
        0.2036,
        0.114,
        0.0
      ],
      "coev_edge_cases_ingested": 8,
      "flagged_collateral_uids": [
        3,
        4,
        5,
        6,
        7,
        8,
        9
      ],
      "drand_commit_hash_m0": "e494c1e24f8dfbf2",
      "challenge_nonce": "fc30ef939be0"
    },
    {
      "tempo": 37,
      "combined_emissions": {
        "HonestEnsemble": 0.371263,
        "HonestBayesian": 0.370304,
        "HonestHeuristic": 0.258433,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "cumulative_tao": {
        "HonestEnsemble": 13.7928,
        "HonestBayesian": 13.5788,
        "HonestHeuristic": 9.6046,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0141,
        "SybilCartelB": 0.0055,
        "SybilCartelC": 0.0042,
        "LatencySpoofProxy": 0.0
      },
      "mechid_0_incentives": {
        "HonestEnsemble": 0.388563,
        "HonestBayesian": 0.388356,
        "HonestHeuristic": 0.223081,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "mechid_1_incentives": {
        "HonestEnsemble": 0.330896,
        "HonestBayesian": 0.328183,
        "HonestHeuristic": 0.340921,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "validator_trust_m0": [
        0.9754,
        0.9683,
        0.9754,
        0.895,
        0.0
      ],
      "validator_dividends": [
        0.3885,
        0.2933,
        0.2038,
        0.1144,
        0.0
      ],
      "coev_edge_cases_ingested": 8,
      "flagged_collateral_uids": [
        3,
        4,
        5,
        6,
        7,
        8,
        9
      ],
      "drand_commit_hash_m0": "4a33090946746ed5",
      "challenge_nonce": "8bf438b5dbf3"
    },
    {
      "tempo": 38,
      "combined_emissions": {
        "HonestEnsemble": 0.37748,
        "HonestBayesian": 0.372828,
        "HonestHeuristic": 0.249692,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "cumulative_tao": {
        "HonestEnsemble": 14.1702,
        "HonestBayesian": 13.9516,
        "HonestHeuristic": 9.8543,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0141,
        "SybilCartelB": 0.0055,
        "SybilCartelC": 0.0042,
        "LatencySpoofProxy": 0.0
      },
      "mechid_0_incentives": {
        "HonestEnsemble": 0.394052,
        "HonestBayesian": 0.393951,
        "HonestHeuristic": 0.211996,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "mechid_1_incentives": {
        "HonestEnsemble": 0.338811,
        "HonestBayesian": 0.323541,
        "HonestHeuristic": 0.337648,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "validator_trust_m0": [
        0.9915,
        0.9915,
        0.9816,
        0.895,
        0.0
      ],
      "validator_dividends": [
        0.3884,
        0.2939,
        0.2035,
        0.1142,
        0.0
      ],
      "coev_edge_cases_ingested": 8,
      "flagged_collateral_uids": [
        3,
        4,
        5,
        6,
        7,
        8,
        9
      ],
      "drand_commit_hash_m0": "7f671e0ef6edaa4b",
      "challenge_nonce": "38ea1a4c0b5f"
    },
    {
      "tempo": 39,
      "combined_emissions": {
        "HonestEnsemble": 0.37416,
        "HonestBayesian": 0.36878,
        "HonestHeuristic": 0.25706,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "cumulative_tao": {
        "HonestEnsemble": 14.5444,
        "HonestBayesian": 14.3204,
        "HonestHeuristic": 10.1114,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0141,
        "SybilCartelB": 0.0055,
        "SybilCartelC": 0.0042,
        "LatencySpoofProxy": 0.0
      },
      "mechid_0_incentives": {
        "HonestEnsemble": 0.388342,
        "HonestBayesian": 0.388396,
        "HonestHeuristic": 0.223262,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "mechid_1_incentives": {
        "HonestEnsemble": 0.34107,
        "HonestBayesian": 0.323008,
        "HonestHeuristic": 0.335922,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "validator_trust_m0": [
        0.9883,
        0.9734,
        0.9883,
        0.895,
        0.0
      ],
      "validator_dividends": [
        0.3884,
        0.2934,
        0.2039,
        0.1142,
        0.0
      ],
      "coev_edge_cases_ingested": 8,
      "flagged_collateral_uids": [
        3,
        4,
        5,
        6,
        7,
        8,
        9
      ],
      "drand_commit_hash_m0": "0268f0799cd07a74",
      "challenge_nonce": "1d45745c4a61"
    },
    {
      "tempo": 40,
      "combined_emissions": {
        "HonestEnsemble": 0.372452,
        "HonestBayesian": 0.368398,
        "HonestHeuristic": 0.25915,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "cumulative_tao": {
        "HonestEnsemble": 14.9169,
        "HonestBayesian": 14.6888,
        "HonestHeuristic": 10.3705,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0141,
        "SybilCartelB": 0.0055,
        "SybilCartelC": 0.0042,
        "LatencySpoofProxy": 0.0
      },
      "mechid_0_incentives": {
        "HonestEnsemble": 0.387508,
        "HonestBayesian": 0.387496,
        "HonestHeuristic": 0.224996,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "mechid_1_incentives": {
        "HonestEnsemble": 0.337321,
        "HonestBayesian": 0.323835,
        "HonestHeuristic": 0.338844,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "validator_trust_m0": [
        1.0,
        0.9903,
        0.9984,
        0.895,
        0.0
      ],
      "validator_dividends": [
        0.3885,
        0.2934,
        0.2042,
        0.1139,
        0.0
      ],
      "coev_edge_cases_ingested": 8,
      "flagged_collateral_uids": [
        3,
        4,
        5,
        6,
        7,
        8,
        9
      ],
      "drand_commit_hash_m0": "d9e194552ac497a5",
      "challenge_nonce": "b0417f012a8a"
    },
    {
      "tempo": 41,
      "combined_emissions": {
        "HonestEnsemble": 0.371244,
        "HonestBayesian": 0.366585,
        "HonestHeuristic": 0.26217,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "cumulative_tao": {
        "HonestEnsemble": 15.2881,
        "HonestBayesian": 15.0553,
        "HonestHeuristic": 10.6327,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0141,
        "SybilCartelB": 0.0055,
        "SybilCartelC": 0.0042,
        "LatencySpoofProxy": 0.0
      },
      "mechid_0_incentives": {
        "HonestEnsemble": 0.385489,
        "HonestBayesian": 0.384832,
        "HonestHeuristic": 0.229679,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "mechid_1_incentives": {
        "HonestEnsemble": 0.338007,
        "HonestBayesian": 0.324009,
        "HonestHeuristic": 0.337983,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "validator_trust_m0": [
        0.9999,
        0.9991,
        0.9781,
        0.895,
        0.0
      ],
      "validator_dividends": [
        0.3888,
        0.294,
        0.2035,
        0.1137,
        0.0
      ],
      "coev_edge_cases_ingested": 8,
      "flagged_collateral_uids": [
        3,
        4,
        5,
        6,
        7,
        8,
        9
      ],
      "drand_commit_hash_m0": "b735a2c565a63c5f",
      "challenge_nonce": "d486bf6650a6"
    },
    {
      "tempo": 42,
      "combined_emissions": {
        "HonestEnsemble": 0.372596,
        "HonestBayesian": 0.365826,
        "HonestHeuristic": 0.261578,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "cumulative_tao": {
        "HonestEnsemble": 15.6607,
        "HonestBayesian": 15.4212,
        "HonestHeuristic": 10.8943,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0141,
        "SybilCartelB": 0.0055,
        "SybilCartelC": 0.0042,
        "LatencySpoofProxy": 0.0
      },
      "mechid_0_incentives": {
        "HonestEnsemble": 0.385084,
        "HonestBayesian": 0.384327,
        "HonestHeuristic": 0.230589,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "mechid_1_incentives": {
        "HonestEnsemble": 0.343457,
        "HonestBayesian": 0.322657,
        "HonestHeuristic": 0.333885,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "validator_trust_m0": [
        0.9841,
        0.9826,
        0.9841,
        0.895,
        0.0
      ],
      "validator_dividends": [
        0.3884,
        0.294,
        0.2038,
        0.1138,
        0.0
      ],
      "coev_edge_cases_ingested": 8,
      "flagged_collateral_uids": [
        3,
        4,
        5,
        6,
        7,
        8,
        9
      ],
      "drand_commit_hash_m0": "81913f78ada2ab4b",
      "challenge_nonce": "8ee30def2504"
    },
    {
      "tempo": 43,
      "combined_emissions": {
        "HonestEnsemble": 0.371625,
        "HonestBayesian": 0.36502,
        "HonestHeuristic": 0.263355,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "cumulative_tao": {
        "HonestEnsemble": 16.0323,
        "HonestBayesian": 15.7862,
        "HonestHeuristic": 11.1576,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0141,
        "SybilCartelB": 0.0055,
        "SybilCartelC": 0.0042,
        "LatencySpoofProxy": 0.0
      },
      "mechid_0_incentives": {
        "HonestEnsemble": 0.383583,
        "HonestBayesian": 0.383075,
        "HonestHeuristic": 0.233342,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "mechid_1_incentives": {
        "HonestEnsemble": 0.343723,
        "HonestBayesian": 0.322892,
        "HonestHeuristic": 0.333385,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "validator_trust_m0": [
        0.9751,
        0.9751,
        0.9685,
        0.895,
        0.0
      ],
      "validator_dividends": [
        0.388,
        0.2942,
        0.2036,
        0.1142,
        0.0
      ],
      "coev_edge_cases_ingested": 8,
      "flagged_collateral_uids": [
        3,
        4,
        5,
        6,
        7,
        8,
        9
      ],
      "drand_commit_hash_m0": "99be66d7e01eb02e",
      "challenge_nonce": "73395c109e4d"
    },
    {
      "tempo": 44,
      "combined_emissions": {
        "HonestEnsemble": 0.369948,
        "HonestBayesian": 0.366075,
        "HonestHeuristic": 0.263977,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "cumulative_tao": {
        "HonestEnsemble": 16.4023,
        "HonestBayesian": 16.1523,
        "HonestHeuristic": 11.4216,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0141,
        "SybilCartelB": 0.0055,
        "SybilCartelC": 0.0042,
        "LatencySpoofProxy": 0.0
      },
      "mechid_0_incentives": {
        "HonestEnsemble": 0.383806,
        "HonestBayesian": 0.383461,
        "HonestHeuristic": 0.232733,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "mechid_1_incentives": {
        "HonestEnsemble": 0.337613,
        "HonestBayesian": 0.325509,
        "HonestHeuristic": 0.336878,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "validator_trust_m0": [
        0.9971,
        0.9911,
        0.9971,
        0.895,
        0.0
      ],
      "validator_dividends": [
        0.388,
        0.2942,
        0.2039,
        0.1139,
        0.0
      ],
      "coev_edge_cases_ingested": 8,
      "flagged_collateral_uids": [
        3,
        4,
        5,
        6,
        7,
        8,
        9
      ],
      "drand_commit_hash_m0": "93cc7a9ddc13931e",
      "challenge_nonce": "180d18e1d937"
    },
    {
      "tempo": 45,
      "combined_emissions": {
        "HonestEnsemble": 0.367546,
        "HonestBayesian": 0.365405,
        "HonestHeuristic": 0.267049,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "cumulative_tao": {
        "HonestEnsemble": 16.7698,
        "HonestBayesian": 16.5177,
        "HonestHeuristic": 11.6886,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0141,
        "SybilCartelB": 0.0055,
        "SybilCartelC": 0.0042,
        "LatencySpoofProxy": 0.0
      },
      "mechid_0_incentives": {
        "HonestEnsemble": 0.382361,
        "HonestBayesian": 0.382108,
        "HonestHeuristic": 0.235531,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "mechid_1_incentives": {
        "HonestEnsemble": 0.332978,
        "HonestBayesian": 0.326433,
        "HonestHeuristic": 0.340589,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "validator_trust_m0": [
        0.9974,
        0.9934,
        0.9974,
        0.895,
        0.0
      ],
      "validator_dividends": [
        0.3879,
        0.2943,
        0.2041,
        0.1137,
        0.0
      ],
      "coev_edge_cases_ingested": 8,
      "flagged_collateral_uids": [
        3,
        4,
        5,
        6,
        7,
        8,
        9
      ],
      "drand_commit_hash_m0": "79319763b17cb3a1",
      "challenge_nonce": "f135ac99ab32"
    },
    {
      "tempo": 46,
      "combined_emissions": {
        "HonestEnsemble": 0.369436,
        "HonestBayesian": 0.362694,
        "HonestHeuristic": 0.26787,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "cumulative_tao": {
        "HonestEnsemble": 17.1393,
        "HonestBayesian": 16.8804,
        "HonestHeuristic": 11.9565,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0141,
        "SybilCartelB": 0.0055,
        "SybilCartelC": 0.0042,
        "LatencySpoofProxy": 0.0
      },
      "mechid_0_incentives": {
        "HonestEnsemble": 0.380675,
        "HonestBayesian": 0.380283,
        "HonestHeuristic": 0.239042,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "mechid_1_incentives": {
        "HonestEnsemble": 0.343212,
        "HonestBayesian": 0.321651,
        "HonestHeuristic": 0.335136,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "validator_trust_m0": [
        0.9914,
        0.974,
        0.9903,
        0.895,
        0.0
      ],
      "validator_dividends": [
        0.3882,
        0.2937,
        0.2043,
        0.1138,
        0.0
      ],
      "coev_edge_cases_ingested": 8,
      "flagged_collateral_uids": [
        3,
        4,
        5,
        6,
        7,
        8,
        9
      ],
      "drand_commit_hash_m0": "f8421345045a59ab",
      "challenge_nonce": "490b164fc263"
    },
    {
      "tempo": 47,
      "combined_emissions": {
        "HonestEnsemble": 0.371007,
        "HonestBayesian": 0.364081,
        "HonestHeuristic": 0.264912,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "cumulative_tao": {
        "HonestEnsemble": 17.5103,
        "HonestBayesian": 17.2444,
        "HonestHeuristic": 12.2214,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0141,
        "SybilCartelB": 0.0055,
        "SybilCartelC": 0.0042,
        "LatencySpoofProxy": 0.0
      },
      "mechid_0_incentives": {
        "HonestEnsemble": 0.3827,
        "HonestBayesian": 0.382591,
        "HonestHeuristic": 0.234708,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "mechid_1_incentives": {
        "HonestEnsemble": 0.343722,
        "HonestBayesian": 0.320891,
        "HonestHeuristic": 0.335388,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "validator_trust_m0": [
        0.9969,
        0.9969,
        0.9915,
        0.895,
        0.0
      ],
      "validator_dividends": [
        0.3881,
        0.2942,
        0.2041,
        0.1135,
        0.0
      ],
      "coev_edge_cases_ingested": 8,
      "flagged_collateral_uids": [
        3,
        4,
        5,
        6,
        7,
        8,
        9
      ],
      "drand_commit_hash_m0": "601e84e35a3ced25",
      "challenge_nonce": "d0b72e01e387"
    },
    {
      "tempo": 48,
      "combined_emissions": {
        "HonestEnsemble": 0.370563,
        "HonestBayesian": 0.367455,
        "HonestHeuristic": 0.261981,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "cumulative_tao": {
        "HonestEnsemble": 17.8808,
        "HonestBayesian": 17.6119,
        "HonestHeuristic": 12.4834,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0141,
        "SybilCartelB": 0.0055,
        "SybilCartelC": 0.0042,
        "LatencySpoofProxy": 0.0
      },
      "mechid_0_incentives": {
        "HonestEnsemble": 0.386041,
        "HonestBayesian": 0.38579,
        "HonestHeuristic": 0.22817,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "mechid_1_incentives": {
        "HonestEnsemble": 0.33445,
        "HonestBayesian": 0.324676,
        "HonestHeuristic": 0.340874,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "validator_trust_m0": [
        0.9986,
        0.9986,
        0.9962,
        0.895,
        0.0
      ],
      "validator_dividends": [
        0.3879,
        0.2946,
        0.2042,
        0.1133,
        0.0
      ],
      "coev_edge_cases_ingested": 8,
      "flagged_collateral_uids": [
        3,
        4,
        5,
        6,
        7,
        8,
        9
      ],
      "drand_commit_hash_m0": "6ad18df90ae1f489",
      "challenge_nonce": "7ed05265ee1a"
    },
    {
      "tempo": 49,
      "combined_emissions": {
        "HonestEnsemble": 0.371909,
        "HonestBayesian": 0.375419,
        "HonestHeuristic": 0.252671,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "cumulative_tao": {
        "HonestEnsemble": 18.2527,
        "HonestBayesian": 17.9873,
        "HonestHeuristic": 12.7361,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0141,
        "SybilCartelB": 0.0055,
        "SybilCartelC": 0.0042,
        "LatencySpoofProxy": 0.0
      },
      "mechid_0_incentives": {
        "HonestEnsemble": 0.389428,
        "HonestBayesian": 0.396326,
        "HonestHeuristic": 0.214247,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "mechid_1_incentives": {
        "HonestEnsemble": 0.331033,
        "HonestBayesian": 0.326638,
        "HonestHeuristic": 0.342328,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "validator_trust_m0": [
        0.9919,
        0.9919,
        0.9897,
        0.895,
        0.0
      ],
      "validator_dividends": [
        0.3877,
        0.2949,
        0.2042,
        0.1132,
        0.0
      ],
      "coev_edge_cases_ingested": 8,
      "flagged_collateral_uids": [
        3,
        4,
        5,
        6,
        7,
        8,
        9
      ],
      "drand_commit_hash_m0": "bd35be8c481efcc9",
      "challenge_nonce": "070ef388ecf0"
    },
    {
      "tempo": 50,
      "combined_emissions": {
        "HonestEnsemble": 0.367449,
        "HonestBayesian": 0.366936,
        "HonestHeuristic": 0.265615,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "cumulative_tao": {
        "HonestEnsemble": 18.6202,
        "HonestBayesian": 18.3543,
        "HonestHeuristic": 13.0017,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0141,
        "SybilCartelB": 0.0055,
        "SybilCartelC": 0.0042,
        "LatencySpoofProxy": 0.0
      },
      "mechid_0_incentives": {
        "HonestEnsemble": 0.380596,
        "HonestBayesian": 0.384986,
        "HonestHeuristic": 0.234418,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "mechid_1_incentives": {
        "HonestEnsemble": 0.336774,
        "HonestBayesian": 0.324817,
        "HonestHeuristic": 0.338408,
        "LazyConstant": 0.0,
        "RubberStampFarmer": 0.0,
        "CachedMemorizer": 0.0,
        "SybilCartelA": 0.0,
        "SybilCartelB": 0.0,
        "SybilCartelC": 0.0,
        "LatencySpoofProxy": 0.0
      },
      "validator_trust_m0": [
        1.0,
        0.9957,
        0.964,
        0.895,
        0.0
      ],
      "validator_dividends": [
        0.3885,
        0.2953,
        0.2029,
        0.1133,
        0.0
      ],
      "coev_edge_cases_ingested": 8,
      "flagged_collateral_uids": [
        3,
        4,
        5,
        6,
        7,
        8,
        9
      ],
      "drand_commit_hash_m0": "30a246dda6519027",
      "challenge_nonce": "062d139d2bbc"
    }
  ]
};
