# Notebook 02 findings (data frozen at 2026-07)

## RQ4
- The US ran a goods SURPLUS with Australia in 27 of 27 years (1999–2025); 2025: +4.7 bn — yet Australia was hit by the 2025 'reciprocal' tariff.
- 2025 US goods balance: China -202 bn, Canada -55 bn, all countries -1260 bn → China+Canada = 20% of the aggregate deficit.
- 2025 US current account (all countries): -1177 bn.
- 2015–25 averages: household consumption/GDP — China 39% vs US 68%; saving−investment gap — China +1.6 pp, US -3.1 pp of GDP (the IMF's 'homegrown' drivers).
- Trade/GDP 2015–25: US 26%, CAN 65%, AUS 44%, CHN 37% (Ch 3: the US 'just isn't that exposed').

## RQ3
- CHN: effective US tariff 11.0% (2024 avg) → peak 47.9% (2025-05) → 21.4% (2026-07).
- CAN: effective US tariff 0.1% (2024 avg) → peak 3.8% (2025-09) → 2.8% (2026-07).
- AUS: effective US tariff 0.1% (2024 avg) → peak 8.8% (2025-11) → 3.6% (2026-07).
- Trump 1.0 (2018-03 → 2019-12), All origins: β = -0.33 [95% CI -0.83, +0.17], n=264,508 (87,816 with a tariff change) → cannot reject FULL pass-through to US buyers (foreign exporters did not cut prices).
- Trump 1.0 (2018-03 → 2019-12), CHN: β = -0.35 [95% CI -0.91, +0.21], n=157,704 (76,112 with a tariff change) → cannot reject FULL pass-through to US buyers (foreign exporters did not cut prices).
- Trump 1.0 (2018-03 → 2019-12), CAN: β = -0.24 [95% CI -0.45, -0.03], n=95,441 (10,435 with a tariff change) → foreign exporters absorbed ≈24% of the tariff; US buyers ≈76%.
- Trump 2.0 (2025-03 → 2026-07), All origins: β = +0.02 [95% CI -0.50, +0.54], n=233,304 (174,068 with a tariff change) → cannot reject FULL pass-through to US buyers (foreign exporters did not cut prices).
- Trump 2.0 (2025-03 → 2026-07), CHN: β = +0.18 [95% CI -0.64, +0.99], n=132,507 (130,049 with a tariff change) → cannot reject FULL pass-through to US buyers (foreign exporters did not cut prices).
- Trump 2.0 (2025-03 → 2026-07), CAN: β = -0.28 [95% CI -0.51, -0.04], n=88,822 (35,485 with a tariff change) → foreign exporters absorbed ≈28% of the tariff; US buyers ≈72%.
- Trump 2.0 (2025-03 → 2026-07), AUS: β = +0.17 [95% CI -0.35, +0.68], n=11,675 (8,534 with a tariff change) → cannot reject FULL pass-through to US buyers (foreign exporters did not cut prices).
- Trump 1.0 (2018-03 → 2019-12): import quantity elasticity to log(1+tariff) = -4.09 (s.e. 0.69).
- Trump 2.0 (2025-03 → 2026-07): import quantity elasticity to log(1+tariff) = +0.31 (s.e. 0.73).
- BLS import price index, China: -0.4% since Dec 2024 (pre-tariff prices; a fall = exporters absorbing).
- BLS import price index, Canada: +13.5% since Dec 2024 (pre-tariff prices; a fall = exporters absorbing).
- BLS import price index, industrialised countries: +7.9% since Dec 2024 (pre-tariff prices; a fall = exporters absorbing).

## RQ2a
- Beef: China took 25% pre-shock; China sales -40% (236 → 141 A$m/month); price-deflated redirection -1.28 (nominal -0.92); ML counterfactual agrees (-1.27 ridge / -0.99 GBM).
- Barley: China took 50% pre-shock; China sales -86% (43 → 6 A$m/month); price-deflated redirection 2.0 (nominal 3.85); ML counterfactual not reliable for this product (models disagree or poor pre-shock fit).
- Coal: China took 24% pre-shock; China sales -98% (948 → 21 A$m/month); price-deflated redirection -0.85 (nominal 4.75); ML counterfactual not reliable for this product (models disagree or poor pre-shock fit).
- Cotton: China took 63% pre-shock; China sales -73% (33 → 9 A$m/month); price-deflated redirection 3.89 (nominal 7.44); ML counterfactual not reliable for this product (models disagree or poor pre-shock fit).
- Logs/timber: China took 93% pre-shock; China sales -92% (47 → 4 A$m/month); price-deflated redirection 0.25 (nominal 0.23); ML counterfactual agrees (0.17 ridge / 0.23 GBM).
- Copper ores: China took 33% pre-shock; China sales -97% (197 → 6 A$m/month); price-deflated redirection 0.07 (nominal 1.19); ML counterfactual agrees (0.65 ridge / 1.01 GBM).
- Lobster & crustaceans: China took 76% pre-shock; China sales -85% (52 → 8 A$m/month); price-deflated redirection 0.46 (nominal 0.5); ML counterfactual not reliable for this product (models disagree or poor pre-shock fit).
- Wine & alcoholic bev.: China took 37% pre-shock; China sales -93% (102 → 7 A$m/month); price-deflated redirection 0.18 (nominal 0.18); ML counterfactual agrees (-0.25 ridge / 0.11 GBM).
- Sugar: China sales -33% (2.4 → 1.6 A$m/month) — too small or too little change to measure a restriction effect.
- Placebo (iron ore, never restricted): China sales 7,398 → 9,683 A$m/month (+31%) — no collapse, so the event design is not picking up a general China slowdown.

## RQ2b
- Canada Canola seed (1205): China 49% of exports before; sales to China US$2,275m → 1,386m (12 mo from 2025-08, yoy); rest-of-world 2,372m → 3,274m; redirection 1.01.
- Canada Canola oil (1514): China 3% of exports before; sales to China US$116m → 0m (12 mo from 2025-03, yoy); rest-of-world 4,200m → 3,871m; redirection -2.84.
- Canada Oilcake/meal (2306): China 34% of exports before; sales to China US$647m → 112m (12 mo from 2025-03, yoy); rest-of-world 1,237m → 1,208m; redirection -0.05.
- Canada Peas (071310): China 29% of exports before; sales to China US$267m → 114m (12 mo from 2025-03, yoy); rest-of-world 652m → 582m; redirection -0.45.
- Canada Pork (0203): China 5% of exports before; sales to China US$165m → 78m (12 mo from 2025-03, yoy); rest-of-world 3,064m → 3,162m; redirection 1.13.
- Canada Seafood (0303-0307): China 20% of exports before; sales to China US$836m → 518m (12 mo from 2025-03, yoy); rest-of-world 3,288m → 3,786m; redirection 1.56.
- Canada→US Steel (72-73): -37.4% yoy (Mar 2025–Feb 2026; US share before 89%); rest of world -16.3%; redirection -0.05.
- Canada→US Aluminium (76): -20.1% yoy (Mar 2025–Feb 2026; US share before 91%); rest of world +97.3%; redirection 0.49.
- Canada→US Cars (8703): -16.4% yoy (Mar 2025–Feb 2026; US share before 92%); rest of world +16.5%; redirection 0.09.
- Canada→US Auto parts (8708): -2.3% yoy (Mar 2025–Feb 2026; US share before 91%); rest of world -2.6%; redirection -0.12.
- Canada→US Softwood lumber (4407): -18.9% yoy (Mar 2025–Feb 2026; US share before 85%); rest of world +11.3%; redirection 0.11.
- Canada→US Energy (27): -13.8% yoy (Mar 2025–Feb 2026; US share before 89%); rest of world +27.5%; redirection 0.24.
- Canada→US Copper (74): -9.3% yoy (Mar 2025–Feb 2026; US share before 84%); rest of world +69.9%; redirection 1.49.
- Canada→US All goods: -12.9% yoy (Mar 2025–Feb 2026; US share before 77%); rest of world +21.6%; redirection 0.51.

## Backfill
- China's Barley imports: AUS share 42.4% (2019) → 0.0% (2022) → 38.5% (2024); replaced mainly by Argentina +40pp; Canada +5pp; Uruguay +3pp.
- China's Wine imports: AUS share 35.5% (2019) → 0.4% (2022) → 36.9% (2024); replaced mainly by France +18pp; Chile +9pp; Italy +3pp.
- China's Coal imports: AUS share 49.3% (2019) → 1.2% (2022) → 23.5% (2024); replaced mainly by Russia +25pp; Indonesia +9pp; Canada +7pp.
- China's Cotton imports: AUS share 22.9% (2019) → 1.1% (2022) → 12.8% (2024); replaced mainly by United States +38pp; Brazil +3pp; Egypt +2pp.
- China's Logs imports: AUS share 6.2% (2019) → 0.0% (2022) → 1.4% (2024); replaced mainly by New Zealand +7pp; Germany +6pp; France +3pp.
- China's Crustaceans (lobster) imports: AUS share 7.8% (2019) → 0.3% (2022) → 0.4% (2024); replaced mainly by Ecuador +11pp; Russia +4pp; Vietnam +3pp.
- China's Copper ores imports: AUS share 4.9% (2019) → 0.0% (2022) → 1.7% (2024); replaced mainly by Kazakhstan +2pp; United States +2pp; Ecuador +2pp.
- China's Beef, fresh imports: AUS share 75.2% (2019) → 47.3% (2022) → 51.9% (2024); replaced mainly by United States +33pp; Argentina +3pp; Russia +1pp.
- China's Beef, frozen imports: AUS share 19.5% (2019) → 7.4% (2022) → 8.8% (2024); replaced mainly by Brazil +18pp; United States +8pp; Bolivia +1pp.
- China's Rapeseed/canola seed imports: CAN share 87.4% (2019) → 96.3% (2022) → 95.8% (2024); replaced mainly by United States +0pp; Thailand +0pp; France +0pp.
- China's Iron ore (placebo) imports: AUS share 61.2% (2019) → 64.6% (2022) → 60.1% (2024); replaced mainly by Peru +1pp; Chile +1pp; Sierra Leone +0pp.

