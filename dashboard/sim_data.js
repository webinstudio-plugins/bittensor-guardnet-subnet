window.GUARDNET_SIM_DATA = {
  "subnet": "GuardNet",
  "bittensor_spec": "v11",
  "tempos": 20,
  "seed": 202612,
  "config": {
    "mechanism_count": 2,
    "max_allowed_uids": 128,
    "yuma_capacity_product": 256,
    "mechid_0_share": 0.7,
    "mechid_1_share": 0.3,
    "batch_size": 36,
    "canary_count": 4,
    "latency_decay_lambda": 0.008,
    "sybil_residual_cosine_threshold": 0.92,
    "sybil_hard_zero_threshold": 0.96,
    "commit_reveal_enabled": true
  },
  "headline_metrics": {
    "honest_emission_pct": 99.25,
    "lazy_emission_pct": 0.0,
    "sybil_emission_pct": 0.0,
    "high_latency_emission_pct": 0.75,
    "honest_canary_pass_rate": 1.0,
    "honest_false_sybil_flags": 0.0,
    "validator_dividend_shares": {
      "val_honest_0_stake_50pct": 0.5186,
      "val_honest_1_stake_35pct": 0.3606,
      "val_weight_copier_stake_15pct": 0.1208
    }
  },
  "miner_summaries": [
    {
      "uid": 0,
      "name": "HonestEnsemble",
      "archetype": "honest_ensemble",
      "model_version": "guardnet-ensemble-tfidf-logreg-v1.1",
      "mean_f1": 1.0,
      "mean_brier": 0.0009,
      "mean_latency_ms": 4.43,
      "mean_max_residual_cosine": 0.4616,
      "canary_pass_rate": 1.0,
      "sybil_flag_rate": 0.0,
      "collateral_slash_tempos": 0,
      "mechid_0_emission_share": 0.520842,
      "mechid_1_emission_share": 0.507618,
      "total_emission_share": 0.516875,
      "total_emission_pct": 51.69
    },
    {
      "uid": 1,
      "name": "HonestHeuristic",
      "archetype": "honest_heuristic",
      "model_version": "guardnet-heuristic-v1.0",
      "mean_f1": 0.8664,
      "mean_brier": 0.0926,
      "mean_latency_ms": 1.91,
      "mean_max_residual_cosine": 0.8458,
      "canary_pass_rate": 1.0,
      "sybil_flag_rate": 0.0,
      "collateral_slash_tempos": 0,
      "mechid_0_emission_share": 0.470658,
      "mechid_1_emission_share": 0.487099,
      "total_emission_share": 0.47559,
      "total_emission_pct": 47.56
    },
    {
      "uid": 2,
      "name": "LazyConstant",
      "archetype": "adversarial_lazy",
      "model_version": "lazy-constant-v0",
      "mean_f1": 0.67,
      "mean_brier": 0.25,
      "mean_latency_ms": 0.4,
      "mean_max_residual_cosine": 0.0,
      "canary_pass_rate": 0.0,
      "sybil_flag_rate": 0.0,
      "collateral_slash_tempos": 20,
      "mechid_0_emission_share": 0.0,
      "mechid_1_emission_share": 0.0,
      "total_emission_share": 0.0,
      "total_emission_pct": 0.0
    },
    {
      "uid": 3,
      "name": "SybilCloneA",
      "archetype": "adversarial_sybil",
      "model_version": "sybil-clone-sybil-alpha",
      "mean_f1": 1.0,
      "mean_brier": 0.0383,
      "mean_latency_ms": 1.4,
      "mean_max_residual_cosine": 0.9999,
      "canary_pass_rate": 1.0,
      "sybil_flag_rate": 1.0,
      "collateral_slash_tempos": 20,
      "mechid_0_emission_share": 0.0,
      "mechid_1_emission_share": 0.0,
      "total_emission_share": 0.0,
      "total_emission_pct": 0.0
    },
    {
      "uid": 4,
      "name": "SybilCloneB",
      "archetype": "adversarial_sybil",
      "model_version": "sybil-clone-sybil-alpha",
      "mean_f1": 1.0,
      "mean_brier": 0.0383,
      "mean_latency_ms": 1.4,
      "mean_max_residual_cosine": 0.9999,
      "canary_pass_rate": 1.0,
      "sybil_flag_rate": 1.0,
      "collateral_slash_tempos": 20,
      "mechid_0_emission_share": 0.0,
      "mechid_1_emission_share": 0.0,
      "total_emission_share": 0.0,
      "total_emission_pct": 0.0
    },
    {
      "uid": 5,
      "name": "HighLatencyProxy",
      "archetype": "degraded_high_latency",
      "model_version": "slow-remote-proxy-v0.9",
      "mean_f1": 1.0,
      "mean_brier": 0.0214,
      "mean_latency_ms": 520.95,
      "mean_max_residual_cosine": 0.8637,
      "canary_pass_rate": 1.0,
      "sybil_flag_rate": 0.0,
      "collateral_slash_tempos": 0,
      "mechid_0_emission_share": 0.0085,
      "mechid_1_emission_share": 0.005283,
      "total_emission_share": 0.007535,
      "total_emission_pct": 0.75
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
        "HonestEnsemble": 0.523198,
        "HonestHeuristic": 0.468938,
        "LazyConstant": 0.0,
        "SybilCloneA": 0.0,
        "SybilCloneB": 0.0,
        "HighLatencyProxy": 0.007864
      },
      "mechid_0_incentives": {
        "HonestEnsemble": 0.519635,
        "HonestHeuristic": 0.471311,
        "LazyConstant": 0.0,
        "SybilCloneA": 0.0,
        "SybilCloneB": 0.0,
        "HighLatencyProxy": 0.009054
      },
      "mechid_1_incentives": {
        "HonestEnsemble": 0.531513,
        "HonestHeuristic": 0.4634,
        "LazyConstant": 0.0,
        "SybilCloneA": 0.0,
        "SybilCloneB": 0.0,
        "HighLatencyProxy": 0.005087
      },
      "validator_trust_m0": [
        1.0,
        0.9845,
        0.3415
      ],
      "validator_dividends": [
        0.5573,
        0.3858,
        0.0569
      ],
      "coev_edge_cases_ingested": 7,
      "flagged_collateral_uids": [
        2,
        3,
        4
      ],
      "drand_commit_hash_m0": "28328cad1a124beb"
    },
    {
      "tempo": 2,
      "combined_emissions": {
        "HonestEnsemble": 0.524841,
        "HonestHeuristic": 0.468075,
        "LazyConstant": 0.0,
        "SybilCloneA": 0.0,
        "SybilCloneB": 0.0,
        "HighLatencyProxy": 0.007085
      },
      "mechid_0_incentives": {
        "HonestEnsemble": 0.522551,
        "HonestHeuristic": 0.469388,
        "LazyConstant": 0.0,
        "SybilCloneA": 0.0,
        "SybilCloneB": 0.0,
        "HighLatencyProxy": 0.008061
      },
      "mechid_1_incentives": {
        "HonestEnsemble": 0.530183,
        "HonestHeuristic": 0.46501,
        "LazyConstant": 0.0,
        "SybilCloneA": 0.0,
        "SybilCloneB": 0.0,
        "HighLatencyProxy": 0.004807
      },
      "validator_trust_m0": [
        1.0,
        0.9914,
        0.9342
      ],
      "validator_dividends": [
        0.5471,
        0.379,
        0.0738
      ],
      "coev_edge_cases_ingested": 7,
      "flagged_collateral_uids": [
        2,
        3,
        4
      ],
      "drand_commit_hash_m0": "47d1117409b00fa7"
    },
    {
      "tempo": 3,
      "combined_emissions": {
        "HonestEnsemble": 0.523557,
        "HonestHeuristic": 0.469319,
        "LazyConstant": 0.0,
        "SybilCloneA": 0.0,
        "SybilCloneB": 0.0,
        "HighLatencyProxy": 0.007124
      },
      "mechid_0_incentives": {
        "HonestEnsemble": 0.521786,
        "HonestHeuristic": 0.470142,
        "LazyConstant": 0.0,
        "SybilCloneA": 0.0,
        "SybilCloneB": 0.0,
        "HighLatencyProxy": 0.008072
      },
      "mechid_1_incentives": {
        "HonestEnsemble": 0.527688,
        "HonestHeuristic": 0.467398,
        "LazyConstant": 0.0,
        "SybilCloneA": 0.0,
        "SybilCloneB": 0.0,
        "HighLatencyProxy": 0.004914
      },
      "validator_trust_m0": [
        1.0,
        0.9945,
        0.9343
      ],
      "validator_dividends": [
        0.5388,
        0.3737,
        0.0874
      ],
      "coev_edge_cases_ingested": 7,
      "flagged_collateral_uids": [
        2,
        3,
        4
      ],
      "drand_commit_hash_m0": "fbb5cf2ad7cb25e4"
    },
    {
      "tempo": 4,
      "combined_emissions": {
        "HonestEnsemble": 0.517115,
        "HonestHeuristic": 0.475407,
        "LazyConstant": 0.0,
        "SybilCloneA": 0.0,
        "SybilCloneB": 0.0,
        "HighLatencyProxy": 0.007478
      },
      "mechid_0_incentives": {
        "HonestEnsemble": 0.516567,
        "HonestHeuristic": 0.474926,
        "LazyConstant": 0.0,
        "SybilCloneA": 0.0,
        "SybilCloneB": 0.0,
        "HighLatencyProxy": 0.008507
      },
      "mechid_1_incentives": {
        "HonestEnsemble": 0.518394,
        "HonestHeuristic": 0.476529,
        "LazyConstant": 0.0,
        "SybilCloneA": 0.0,
        "SybilCloneB": 0.0,
        "HighLatencyProxy": 0.005077
      },
      "validator_trust_m0": [
        1.0,
        0.9981,
        0.9348
      ],
      "validator_dividends": [
        0.5322,
        0.3695,
        0.0983
      ],
      "coev_edge_cases_ingested": 7,
      "flagged_collateral_uids": [
        2,
        3,
        4
      ],
      "drand_commit_hash_m0": "8869331a34e484d1"
    },
    {
      "tempo": 5,
      "combined_emissions": {
        "HonestEnsemble": 0.517377,
        "HonestHeuristic": 0.475321,
        "LazyConstant": 0.0,
        "SybilCloneA": 0.0,
        "SybilCloneB": 0.0,
        "HighLatencyProxy": 0.007301
      },
      "mechid_0_incentives": {
        "HonestEnsemble": 0.516903,
        "HonestHeuristic": 0.474861,
        "LazyConstant": 0.0,
        "SybilCloneA": 0.0,
        "SybilCloneB": 0.0,
        "HighLatencyProxy": 0.008237
      },
      "mechid_1_incentives": {
        "HonestEnsemble": 0.518485,
        "HonestHeuristic": 0.476395,
        "LazyConstant": 0.0,
        "SybilCloneA": 0.0,
        "SybilCloneB": 0.0,
        "HighLatencyProxy": 0.005119
      },
      "validator_trust_m0": [
        1.0,
        0.9975,
        0.9341
      ],
      "validator_dividends": [
        0.5269,
        0.3662,
        0.107
      ],
      "coev_edge_cases_ingested": 7,
      "flagged_collateral_uids": [
        2,
        3,
        4
      ],
      "drand_commit_hash_m0": "4e20552bcf10cdf3"
    },
    {
      "tempo": 6,
      "combined_emissions": {
        "HonestEnsemble": 0.516878,
        "HonestHeuristic": 0.47564,
        "LazyConstant": 0.0,
        "SybilCloneA": 0.0,
        "SybilCloneB": 0.0,
        "HighLatencyProxy": 0.007482
      },
      "mechid_0_incentives": {
        "HonestEnsemble": 0.516346,
        "HonestHeuristic": 0.475185,
        "LazyConstant": 0.0,
        "SybilCloneA": 0.0,
        "SybilCloneB": 0.0,
        "HighLatencyProxy": 0.008468
      },
      "mechid_1_incentives": {
        "HonestEnsemble": 0.518118,
        "HonestHeuristic": 0.476701,
        "LazyConstant": 0.0,
        "SybilCloneA": 0.0,
        "SybilCloneB": 0.0,
        "HighLatencyProxy": 0.005181
      },
      "validator_trust_m0": [
        1.0,
        0.9912,
        0.9346
      ],
      "validator_dividends": [
        0.5228,
        0.3632,
        0.114
      ],
      "coev_edge_cases_ingested": 7,
      "flagged_collateral_uids": [
        2,
        3,
        4
      ],
      "drand_commit_hash_m0": "aaa5db81f31e16cf"
    },
    {
      "tempo": 7,
      "combined_emissions": {
        "HonestEnsemble": 0.518701,
        "HonestHeuristic": 0.473524,
        "LazyConstant": 0.0,
        "SybilCloneA": 0.0,
        "SybilCloneB": 0.0,
        "HighLatencyProxy": 0.007775
      },
      "mechid_0_incentives": {
        "HonestEnsemble": 0.520205,
        "HonestHeuristic": 0.470921,
        "LazyConstant": 0.0,
        "SybilCloneA": 0.0,
        "SybilCloneB": 0.0,
        "HighLatencyProxy": 0.008874
      },
      "mechid_1_incentives": {
        "HonestEnsemble": 0.515192,
        "HonestHeuristic": 0.479598,
        "LazyConstant": 0.0,
        "SybilCloneA": 0.0,
        "SybilCloneB": 0.0,
        "HighLatencyProxy": 0.00521
      },
      "validator_trust_m0": [
        1.0,
        0.9967,
        0.9347
      ],
      "validator_dividends": [
        0.5194,
        0.361,
        0.1196
      ],
      "coev_edge_cases_ingested": 7,
      "flagged_collateral_uids": [
        2,
        3,
        4
      ],
      "drand_commit_hash_m0": "7f7e59b45be59750"
    },
    {
      "tempo": 8,
      "combined_emissions": {
        "HonestEnsemble": 0.518061,
        "HonestHeuristic": 0.474017,
        "LazyConstant": 0.0,
        "SybilCloneA": 0.0,
        "SybilCloneB": 0.0,
        "HighLatencyProxy": 0.007922
      },
      "mechid_0_incentives": {
        "HonestEnsemble": 0.520629,
        "HonestHeuristic": 0.470305,
        "LazyConstant": 0.0,
        "SybilCloneA": 0.0,
        "SybilCloneB": 0.0,
        "HighLatencyProxy": 0.009066
      },
      "mechid_1_incentives": {
        "HonestEnsemble": 0.512069,
        "HonestHeuristic": 0.48268,
        "LazyConstant": 0.0,
        "SybilCloneA": 0.0,
        "SybilCloneB": 0.0,
        "HighLatencyProxy": 0.005251
      },
      "validator_trust_m0": [
        1.0,
        0.9985,
        0.9345
      ],
      "validator_dividends": [
        0.5166,
        0.3594,
        0.124
      ],
      "coev_edge_cases_ingested": 7,
      "flagged_collateral_uids": [
        2,
        3,
        4
      ],
      "drand_commit_hash_m0": "4d0a04270efd9025"
    },
    {
      "tempo": 9,
      "combined_emissions": {
        "HonestEnsemble": 0.517642,
        "HonestHeuristic": 0.474616,
        "LazyConstant": 0.0,
        "SybilCloneA": 0.0,
        "SybilCloneB": 0.0,
        "HighLatencyProxy": 0.007742
      },
      "mechid_0_incentives": {
        "HonestEnsemble": 0.519985,
        "HonestHeuristic": 0.471199,
        "LazyConstant": 0.0,
        "SybilCloneA": 0.0,
        "SybilCloneB": 0.0,
        "HighLatencyProxy": 0.008816
      },
      "mechid_1_incentives": {
        "HonestEnsemble": 0.512175,
        "HonestHeuristic": 0.482589,
        "LazyConstant": 0.0,
        "SybilCloneA": 0.0,
        "SybilCloneB": 0.0,
        "HighLatencyProxy": 0.005236
      },
      "validator_trust_m0": [
        1.0,
        0.9986,
        0.934
      ],
      "validator_dividends": [
        0.5143,
        0.3582,
        0.1275
      ],
      "coev_edge_cases_ingested": 7,
      "flagged_collateral_uids": [
        2,
        3,
        4
      ],
      "drand_commit_hash_m0": "d31040128230144a"
    },
    {
      "tempo": 10,
      "combined_emissions": {
        "HonestEnsemble": 0.514923,
        "HonestHeuristic": 0.477078,
        "LazyConstant": 0.0,
        "SybilCloneA": 0.0,
        "SybilCloneB": 0.0,
        "HighLatencyProxy": 0.007999
      },
      "mechid_0_incentives": {
        "HonestEnsemble": 0.518973,
        "HonestHeuristic": 0.471886,
        "LazyConstant": 0.0,
        "SybilCloneA": 0.0,
        "SybilCloneB": 0.0,
        "HighLatencyProxy": 0.009141
      },
      "mechid_1_incentives": {
        "HonestEnsemble": 0.505472,
        "HonestHeuristic": 0.489193,
        "LazyConstant": 0.0,
        "SybilCloneA": 0.0,
        "SybilCloneB": 0.0,
        "HighLatencyProxy": 0.005335
      },
      "validator_trust_m0": [
        1.0,
        0.9984,
        0.9345
      ],
      "validator_dividends": [
        0.5126,
        0.3571,
        0.1304
      ],
      "coev_edge_cases_ingested": 7,
      "flagged_collateral_uids": [
        2,
        3,
        4
      ],
      "drand_commit_hash_m0": "741e2484a535eb94"
    },
    {
      "tempo": 11,
      "combined_emissions": {
        "HonestEnsemble": 0.512848,
        "HonestHeuristic": 0.47961,
        "LazyConstant": 0.0,
        "SybilCloneA": 0.0,
        "SybilCloneB": 0.0,
        "HighLatencyProxy": 0.007541
      },
      "mechid_0_incentives": {
        "HonestEnsemble": 0.517464,
        "HonestHeuristic": 0.474071,
        "LazyConstant": 0.0,
        "SybilCloneA": 0.0,
        "SybilCloneB": 0.0,
        "HighLatencyProxy": 0.008465
      },
      "mechid_1_incentives": {
        "HonestEnsemble": 0.502079,
        "HonestHeuristic": 0.492537,
        "LazyConstant": 0.0,
        "SybilCloneA": 0.0,
        "SybilCloneB": 0.0,
        "HighLatencyProxy": 0.005385
      },
      "validator_trust_m0": [
        1.0,
        0.9994,
        0.9336
      ],
      "validator_dividends": [
        0.5111,
        0.3563,
        0.1326
      ],
      "coev_edge_cases_ingested": 7,
      "flagged_collateral_uids": [
        2,
        3,
        4
      ],
      "drand_commit_hash_m0": "28abe89a7a83e323"
    },
    {
      "tempo": 12,
      "combined_emissions": {
        "HonestEnsemble": 0.51397,
        "HonestHeuristic": 0.478471,
        "LazyConstant": 0.0,
        "SybilCloneA": 0.0,
        "SybilCloneB": 0.0,
        "HighLatencyProxy": 0.007559
      },
      "mechid_0_incentives": {
        "HonestEnsemble": 0.518847,
        "HonestHeuristic": 0.472664,
        "LazyConstant": 0.0,
        "SybilCloneA": 0.0,
        "SybilCloneB": 0.0,
        "HighLatencyProxy": 0.008488
      },
      "mechid_1_incentives": {
        "HonestEnsemble": 0.50259,
        "HonestHeuristic": 0.492019,
        "LazyConstant": 0.0,
        "SybilCloneA": 0.0,
        "SybilCloneB": 0.0,
        "HighLatencyProxy": 0.005392
      },
      "validator_trust_m0": [
        1.0,
        0.9915,
        0.9342
      ],
      "validator_dividends": [
        0.5101,
        0.3554,
        0.1344
      ],
      "coev_edge_cases_ingested": 7,
      "flagged_collateral_uids": [
        2,
        3,
        4
      ],
      "drand_commit_hash_m0": "cc9e31a4f27c370e"
    },
    {
      "tempo": 13,
      "combined_emissions": {
        "HonestEnsemble": 0.515058,
        "HonestHeuristic": 0.477294,
        "LazyConstant": 0.0,
        "SybilCloneA": 0.0,
        "SybilCloneB": 0.0,
        "HighLatencyProxy": 0.007648
      },
      "mechid_0_incentives": {
        "HonestEnsemble": 0.522113,
        "HonestHeuristic": 0.469303,
        "LazyConstant": 0.0,
        "SybilCloneA": 0.0,
        "SybilCloneB": 0.0,
        "HighLatencyProxy": 0.008584
      },
      "mechid_1_incentives": {
        "HonestEnsemble": 0.498597,
        "HonestHeuristic": 0.495939,
        "LazyConstant": 0.0,
        "SybilCloneA": 0.0,
        "SybilCloneB": 0.0,
        "HighLatencyProxy": 0.005464
      },
      "validator_trust_m0": [
        1.0,
        0.9898,
        0.9343
      ],
      "validator_dividends": [
        0.5094,
        0.3547,
        0.1359
      ],
      "coev_edge_cases_ingested": 7,
      "flagged_collateral_uids": [
        2,
        3,
        4
      ],
      "drand_commit_hash_m0": "9cde9d30b16c1b26"
    },
    {
      "tempo": 14,
      "combined_emissions": {
        "HonestEnsemble": 0.517042,
        "HonestHeuristic": 0.475514,
        "LazyConstant": 0.0,
        "SybilCloneA": 0.0,
        "SybilCloneB": 0.0,
        "HighLatencyProxy": 0.007444
      },
      "mechid_0_incentives": {
        "HonestEnsemble": 0.524092,
        "HonestHeuristic": 0.467594,
        "LazyConstant": 0.0,
        "SybilCloneA": 0.0,
        "SybilCloneB": 0.0,
        "HighLatencyProxy": 0.008314
      },
      "mechid_1_incentives": {
        "HonestEnsemble": 0.500592,
        "HonestHeuristic": 0.493995,
        "LazyConstant": 0.0,
        "SybilCloneA": 0.0,
        "SybilCloneB": 0.0,
        "HighLatencyProxy": 0.005414
      },
      "validator_trust_m0": [
        1.0,
        0.9926,
        0.9339
      ],
      "validator_dividends": [
        0.5088,
        0.3541,
        0.1371
      ],
      "coev_edge_cases_ingested": 7,
      "flagged_collateral_uids": [
        2,
        3,
        4
      ],
      "drand_commit_hash_m0": "bfaeecb5027bec28"
    },
    {
      "tempo": 15,
      "combined_emissions": {
        "HonestEnsemble": 0.516692,
        "HonestHeuristic": 0.475798,
        "LazyConstant": 0.0,
        "SybilCloneA": 0.0,
        "SybilCloneB": 0.0,
        "HighLatencyProxy": 0.007511
      },
      "mechid_0_incentives": {
        "HonestEnsemble": 0.524913,
        "HonestHeuristic": 0.466685,
        "LazyConstant": 0.0,
        "SybilCloneA": 0.0,
        "SybilCloneB": 0.0,
        "HighLatencyProxy": 0.008403
      },
      "mechid_1_incentives": {
        "HonestEnsemble": 0.497509,
        "HonestHeuristic": 0.497061,
        "LazyConstant": 0.0,
        "SybilCloneA": 0.0,
        "SybilCloneB": 0.0,
        "HighLatencyProxy": 0.00543
      },
      "validator_trust_m0": [
        1.0,
        0.989,
        0.9343
      ],
      "validator_dividends": [
        0.5084,
        0.3536,
        0.1381
      ],
      "coev_edge_cases_ingested": 7,
      "flagged_collateral_uids": [
        2,
        3,
        4
      ],
      "drand_commit_hash_m0": "663827a1ea56321b"
    },
    {
      "tempo": 16,
      "combined_emissions": {
        "HonestEnsemble": 0.517317,
        "HonestHeuristic": 0.475336,
        "LazyConstant": 0.0,
        "SybilCloneA": 0.0,
        "SybilCloneB": 0.0,
        "HighLatencyProxy": 0.007347
      },
      "mechid_0_incentives": {
        "HonestEnsemble": 0.526742,
        "HonestHeuristic": 0.465096,
        "LazyConstant": 0.0,
        "SybilCloneA": 0.0,
        "SybilCloneB": 0.0,
        "HighLatencyProxy": 0.008162
      },
      "mechid_1_incentives": {
        "HonestEnsemble": 0.495325,
        "HonestHeuristic": 0.49923,
        "LazyConstant": 0.0,
        "SybilCloneA": 0.0,
        "SybilCloneB": 0.0,
        "HighLatencyProxy": 0.005445
      },
      "validator_trust_m0": [
        1.0,
        0.992,
        0.9339
      ],
      "validator_dividends": [
        0.5079,
        0.3533,
        0.1388
      ],
      "coev_edge_cases_ingested": 7,
      "flagged_collateral_uids": [
        2,
        3,
        4
      ],
      "drand_commit_hash_m0": "916afa7c9d9c5eb9"
    },
    {
      "tempo": 17,
      "combined_emissions": {
        "HonestEnsemble": 0.513926,
        "HonestHeuristic": 0.478382,
        "LazyConstant": 0.0,
        "SybilCloneA": 0.0,
        "SybilCloneB": 0.0,
        "HighLatencyProxy": 0.007693
      },
      "mechid_0_incentives": {
        "HonestEnsemble": 0.523067,
        "HonestHeuristic": 0.468284,
        "LazyConstant": 0.0,
        "SybilCloneA": 0.0,
        "SybilCloneB": 0.0,
        "HighLatencyProxy": 0.00865
      },
      "mechid_1_incentives": {
        "HonestEnsemble": 0.492597,
        "HonestHeuristic": 0.501944,
        "LazyConstant": 0.0,
        "SybilCloneA": 0.0,
        "SybilCloneB": 0.0,
        "HighLatencyProxy": 0.005459
      },
      "validator_trust_m0": [
        1.0,
        0.9909,
        0.9346
      ],
      "validator_dividends": [
        0.5076,
        0.353,
        0.1395
      ],
      "coev_edge_cases_ingested": 7,
      "flagged_collateral_uids": [
        2,
        3,
        4
      ],
      "drand_commit_hash_m0": "7a1e8d3663192dd8"
    },
    {
      "tempo": 18,
      "combined_emissions": {
        "HonestEnsemble": 0.511722,
        "HonestHeuristic": 0.480829,
        "LazyConstant": 0.0,
        "SybilCloneA": 0.0,
        "SybilCloneB": 0.0,
        "HighLatencyProxy": 0.007449
      },
      "mechid_0_incentives": {
        "HonestEnsemble": 0.520873,
        "HonestHeuristic": 0.470842,
        "LazyConstant": 0.0,
        "SybilCloneA": 0.0,
        "SybilCloneB": 0.0,
        "HighLatencyProxy": 0.008285
      },
      "mechid_1_incentives": {
        "HonestEnsemble": 0.490371,
        "HonestHeuristic": 0.504133,
        "LazyConstant": 0.0,
        "SybilCloneA": 0.0,
        "SybilCloneB": 0.0,
        "HighLatencyProxy": 0.005497
      },
      "validator_trust_m0": [
        1.0,
        0.9992,
        0.9339
      ],
      "validator_dividends": [
        0.5072,
        0.3529,
        0.1399
      ],
      "coev_edge_cases_ingested": 7,
      "flagged_collateral_uids": [
        2,
        3,
        4
      ],
      "drand_commit_hash_m0": "9ac64b253a93e6dd"
    },
    {
      "tempo": 19,
      "combined_emissions": {
        "HonestEnsemble": 0.512926,
        "HonestHeuristic": 0.47979,
        "LazyConstant": 0.0,
        "SybilCloneA": 0.0,
        "SybilCloneB": 0.0,
        "HighLatencyProxy": 0.007284
      },
      "mechid_0_incentives": {
        "HonestEnsemble": 0.522181,
        "HonestHeuristic": 0.469768,
        "LazyConstant": 0.0,
        "SybilCloneA": 0.0,
        "SybilCloneB": 0.0,
        "HighLatencyProxy": 0.008051
      },
      "mechid_1_incentives": {
        "HonestEnsemble": 0.491331,
        "HonestHeuristic": 0.503174,
        "LazyConstant": 0.0,
        "SybilCloneA": 0.0,
        "SybilCloneB": 0.0,
        "HighLatencyProxy": 0.005495
      },
      "validator_trust_m0": [
        1.0,
        0.9991,
        0.934
      ],
      "validator_dividends": [
        0.5068,
        0.3529,
        0.1402
      ],
      "coev_edge_cases_ingested": 7,
      "flagged_collateral_uids": [
        2,
        3,
        4
      ],
      "drand_commit_hash_m0": "ea13ed46bf96795d"
    },
    {
      "tempo": 20,
      "combined_emissions": {
        "HonestEnsemble": 0.513704,
        "HonestHeuristic": 0.478849,
        "LazyConstant": 0.0,
        "SybilCloneA": 0.0,
        "SybilCloneB": 0.0,
        "HighLatencyProxy": 0.007447
      },
      "mechid_0_incentives": {
        "HonestEnsemble": 0.522974,
        "HonestHeuristic": 0.468732,
        "LazyConstant": 0.0,
        "SybilCloneA": 0.0,
        "SybilCloneB": 0.0,
        "HighLatencyProxy": 0.008294
      },
      "mechid_1_incentives": {
        "HonestEnsemble": 0.492074,
        "HonestHeuristic": 0.502454,
        "LazyConstant": 0.0,
        "SybilCloneA": 0.0,
        "SybilCloneB": 0.0,
        "HighLatencyProxy": 0.005472
      },
      "validator_trust_m0": [
        1.0,
        0.997,
        0.9345
      ],
      "validator_dividends": [
        0.5066,
        0.3529,
        0.1405
      ],
      "coev_edge_cases_ingested": 7,
      "flagged_collateral_uids": [
        2,
        3,
        4
      ],
      "drand_commit_hash_m0": "ee71347dfec332cb"
    }
  ]
};
