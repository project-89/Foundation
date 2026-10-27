| arm | world targets (min, mean) | >= 0.85 | C1 | nulls max | P/Q min | splits | Gate R1-R5 | A after B min | hops min | controls max | C4 and C5 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| elig_d5 (baseline) | 0.938, 0.966 | 8/8 | holds | 0.542 | 1.000 | 1-3 | 4/4/4/4/4 of 4 | 1.000 | 1.000 | 0.340 | hold |
| KO-1 no split | 0.333, 0.509 | 0/8 | FAILS | 0.562 | 1.000 | 0-0 | - | - | - | - | - |
| KO-2 no key inheritance | 0.625, 0.928 | 7/8 | holds | 0.573 | 1.000 | 2-4 | 4/4/4/4/4 of 4 | 1.000 | 1.000 | 0.340 | hold |
| KO-3 no recency guard | 0.938, 0.966 | 8/8 | holds | 0.542 | 1.000 | 1-3 | 4/4/4/4/2 of 4 | 1.000 | 0.896 | 0.403 | FAIL |
| KO-4 no consistency | 0.750, 0.930 | 6/8 | holds | 0.531 | 0.896 | 2-8 | 4/0/4/0/0 of 4 | 0.903 | 0.823 | 0.389 | FAIL |
| KO-5 context-blind merging | 0.625, 0.862 | 5/8 | FAILS | 0.562 | 1.000 | 1-3 | - | - | - | - | - |
