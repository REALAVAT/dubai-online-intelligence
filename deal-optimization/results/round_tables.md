
#### R2_filters

| Config | Passed Stage A | G kept by Stage A % | Precision@10 % | Precision@20 % | M in top 10 | TOP+GOOD | Labels of TOP+GOOD | Shortlist | Shortlist precision % | Shortlist FP % | Shortlist price verified | Exact identity | G recall % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R2-strict | 198 | 67.4 | 100.0 | 85.0 | 0 | 47 | G:34 M:11 I:2 | 46 | 71.7 | 23.9 | 46 | 25 | 38.4 |
| R2-balanced | 359 | 98.8 | 100.0 | 85.0 | 0 | 49 | G:35 M:12 I:2 | 48 | 70.8 | 25.0 | 48 | 27 | 39.5 |
| R2-permissive | 405 | 100.0 | 100.0 | 85.0 | 0 | 49 | G:35 M:12 I:2 | 48 | 70.8 | 25.0 | 48 | 27 | 39.5 |

#### R3_weights

| Config | Passed Stage A | G kept by Stage A % | Precision@10 % | Precision@20 % | M in top 10 | TOP+GOOD | Labels of TOP+GOOD | Shortlist | Shortlist precision % | Shortlist FP % | Shortlist price verified | Exact identity | G recall % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R3-W0-initial | 359 | 98.8 | 100.0 | 85.0 | 0 | 49 | G:35 M:12 I:2 | 48 | 70.8 | 25.0 | 48 | 27 | 39.5 |
| R3-W1-claimed-cap60 | 359 | 98.8 | 100.0 | 80.0 | 0 | 80 | G:42 M:36 I:2 | 77 | 53.2 | 44.2 | 77 | 42 | 47.7 |
| R3-W2-commercial | 359 | 98.8 | 100.0 | 80.0 | 0 | 120 | G:57 M:59 I:4 | 115 | 47.8 | 48.7 | 115 | 58 | 64.0 |
| R3-W3-discount-led | 359 | 98.8 | 80.0 | 65.0 | 2 | 144 | G:52 M:88 I:4 | 139 | 36.0 | 61.2 | 139 | 70 | 58.1 |
| R3-W4-desirability | 359 | 98.8 | 90.0 | 75.0 | 1 | 96 | G:56 M:38 I:2 | 93 | 58.1 | 39.8 | 93 | 47 | 62.8 |
| R3-W5-no-votes | 359 | 98.8 | 100.0 | 90.0 | 0 | 116 | G:61 M:53 I:2 | 111 | 53.2 | 45.0 | 111 | 60 | 68.6 |

#### R5_error_fixes

| Config | Passed Stage A | G kept by Stage A % | Precision@10 % | Precision@20 % | M in top 10 | TOP+GOOD | Labels of TOP+GOOD | Shortlist | Shortlist precision % | Shortlist FP % | Shortlist price verified | Exact identity | G recall % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R5-A-W0+rules | 359 | 98.8 | 100.0 | 95.0 | 0 | 51 | G:37 M:12 I:2 | 50 | 72.0 | 24.0 | 50 | 26 | 41.9 |
| R5-B-cap50+rules | 359 | 98.8 | 100.0 | 95.0 | 0 | 66 | G:42 M:22 I:2 | 65 | 63.1 | 33.8 | 65 | 32 | 47.7 |
| R5-C-W4-desirability-cap50+rules | 359 | 98.8 | 100.0 | 95.0 | 0 | 81 | G:55 M:24 I:2 | 79 | 67.1 | 31.6 | 79 | 34 | 61.6 |
| R5-D-W2-commercial-cap50+rules | 359 | 98.8 | 100.0 | 100.0 | 0 | 102 | G:60 M:40 I:2 | 100 | 58.0 | 41.0 | 100 | 45 | 67.4 |
| R5-E-cap60+rules | 359 | 98.8 | 100.0 | 95.0 | 0 | 86 | G:44 M:40 I:2 | 83 | 51.8 | 47.0 | 83 | 42 | 50.0 |

#### R5b_error_fixes_iter2

| Config | Passed Stage A | G kept by Stage A % | Precision@10 % | Precision@20 % | M in top 10 | TOP+GOOD | Labels of TOP+GOOD | Shortlist | Shortlist precision % | Shortlist FP % | Shortlist price verified | Exact identity | G recall % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R5b-A-W0+rules | 359 | 98.8 | 100.0 | 100.0 | 0 | 45 | G:35 M:8 I:2 | 44 | 77.3 | 18.2 | 44 | 24 | 39.5 |
| R5b-B-cap50+rules | 359 | 98.8 | 100.0 | 100.0 | 0 | 61 | G:39 M:20 I:2 | 60 | 63.3 | 33.3 | 60 | 30 | 44.2 |
| R5b-C-W4-desirability-cap50+rules | 359 | 98.8 | 100.0 | 100.0 | 0 | 67 | G:45 M:20 I:2 | 66 | 66.7 | 31.8 | 66 | 32 | 51.2 |
| R5b-D-W2-commercial-cap50+rules | 359 | 98.8 | 100.0 | 100.0 | 0 | 88 | G:56 M:30 I:2 | 86 | 62.8 | 36.0 | 86 | 36 | 62.8 |
| R5b-E-cap60+rules | 359 | 98.8 | 100.0 | 100.0 | 0 | 79 | G:41 M:36 I:2 | 76 | 52.6 | 44.7 | 76 | 38 | 46.5 |

#### R6_thresholds

| Config | Passed Stage A | G kept by Stage A % | Precision@10 % | Precision@20 % | M in top 10 | TOP+GOOD | Labels of TOP+GOOD | Shortlist | Shortlist precision % | Shortlist FP % | Shortlist price verified | Exact identity | G recall % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R6-W0-good70-70 | 359 | 98.8 | 100.0 | 100.0 | 0 | 45 | G:35 M:8 I:2 | 44 | 77.3 | 18.2 | 44 | 24 | 39.5 |
| R6-W0-good72-75 | 359 | 98.8 | 100.0 | 100.0 | 0 | 33 | G:29 M:4 | 32 | 87.5 | 12.5 | 32 | 22 | 32.6 |
| R6-W0-good75-75 | 359 | 98.8 | 100.0 | 100.0 | 0 | 13 | G:13 | 12 | 100.0 | 0.0 | 12 | 9 | 14.0 |
| R6-W0-good75-80 | 359 | 98.8 | 100.0 | 100.0 | 0 | 13 | G:13 | 12 | 100.0 | 0.0 | 12 | 9 | 14.0 |
| R6-W4-good70-70 | 359 | 98.8 | 100.0 | 100.0 | 0 | 67 | G:45 M:20 I:2 | 66 | 66.7 | 31.8 | 66 | 32 | 51.2 |
| R6-W4-good72-75 | 359 | 98.8 | 100.0 | 100.0 | 0 | 55 | G:42 M:11 I:2 | 54 | 75.9 | 20.4 | 54 | 31 | 47.7 |
| R6-W4-good75-75 | 359 | 98.8 | 100.0 | 100.0 | 0 | 40 | G:34 M:6 | 39 | 84.6 | 15.4 | 39 | 24 | 38.4 |
| R6-W4-good75-80 | 359 | 98.8 | 100.0 | 100.0 | 0 | 40 | G:34 M:6 | 39 | 84.6 | 15.4 | 39 | 24 | 38.4 |

#### R6_sensitivity (chosen config, one change at a time)

| Variant | Shortlist | Overlap with chosen (Jaccard) | Precision % | FP % |
|---|---|---|---|---|
| base | 32 | 1.0 | 87.5 | 12.5 |
| price_adv-5 | 42 | 0.76 | 81.0 | 14.3 |
| price_adv+5 | 20 | 0.62 | 100.0 | 0.0 |
| discount_saving-5 | 25 | 0.78 | 100.0 | 0.0 |
| discount_saving+5 | 37 | 0.86 | 78.4 | 16.2 |
| desirability-5 | 24 | 0.75 | 100.0 | 0.0 |
| desirability+5 | 35 | 0.91 | 82.9 | 17.1 |
| commercial-5 | 27 | 0.84 | 85.2 | 14.8 |
| commercial+5 | 33 | 0.91 | 87.9 | 12.1 |
| relevance-5 | 26 | 0.81 | 92.3 | 7.7 |
| relevance+5 | 37 | 0.86 | 78.4 | 16.2 |
| availability-5 | 23 | 0.72 | 100.0 | 0.0 |
| availability+5 | 41 | 0.78 | 80.5 | 14.6 |
| good_deal_threshold-2 | 42 | 0.76 | 81.0 | 14.3 |
| good_deal_threshold+2 | 20 | 0.62 | 100.0 | 0.0 |
