# Notebook 02 — iteration 2 fixes (data frozen at 2026-07)

## Events
- Added 3 rows: Jan-2026 Canada–China arrangement (effective 1 Mar 2026), Trans Mountain start (1 May 2024, confounder), Oct-2025 BLS data gap.

## Fix B
- Canada manufactured: +10.4% vs Dec 2024 (to Aug 2026); low point -1.3% (Dec 2023).
- Canada non-manufactured (mostly energy): +19.9% vs Dec 2024 (to Aug 2026); low point -7.2% (Dec 2023).
- Canada all goods: +13.5% vs Dec 2024 (to Aug 2026); low point -3.0% (Dec 2023).
- China: -0.4% vs Dec 2024 (to Aug 2026); low point -3.4% (Jul 2025).
- industrialised countries: +7.9% vs Dec 2024 (to Aug 2026); low point -3.1% (Dec 2023).
- Read: the +13.5% jump in Canada's all-goods index is driven by non-manufactured goods (energy prices), so it says nothing about tariff absorption; the manufactured index is the right comparator for pass-through.

## Fix C
- Steel (72-73): to US -37.4% (prior year -9.8%), to rest of world -16.3% (prior year -0.7%); redirection raw -0.05 → net of prior-year trend -0.07.
- Aluminium (76): to US -20.1% (prior year +2.3%), to rest of world +97.3% (prior year -1.7%); redirection raw 0.49 → net of prior-year trend 0.45.
- Cars (8703): to US -16.4% (prior year -19.7%), to rest of world +16.5% (prior year +8.7%); redirection raw 0.09 → net of prior-year trend n/a (US sales fell no faster than the prior-year trend).
- Auto parts (8708): to US -2.3% (prior year -4.8%), to rest of world -2.6% (prior year -5.3%); redirection raw -0.12 → net of prior-year trend n/a (US sales fell no faster than the prior-year trend).
- Softwood lumber (4407): to US -18.9% (prior year +0.2%), to rest of world +11.3% (prior year +0.9%); redirection raw 0.11 → net of prior-year trend 0.1.
- Crude oil (2709): to US -16.7% (prior year +7.1%), to rest of world +92.4% (prior year +104.4%); redirection raw 0.31 → net of prior-year trend 0.1.
- Energy excl. crude (27 ex 2709): to US -3.1% (prior year -5.4%), to rest of world -9.0% (prior year -13.9%); redirection raw -1.06 → net of prior-year trend n/a (US sales fell no faster than the prior-year trend).
- Copper (74): to US -9.3% (prior year +18.3%), to rest of world +69.9% (prior year +2.6%); redirection raw 1.49 → net of prior-year trend 0.54.
- All goods: to US -12.9% (prior year +0.8%), to rest of world +21.6% (prior year +4.5%); redirection raw 0.51 → net of prior-year trend 0.38.
- All goods excl. crude: to US -11.7% (prior year -1.0%), to rest of world +18.4% (prior year +2.3%); redirection raw 0.59 → net of prior-year trend 0.57.
- Non-US share of crude exports: 2.8% before Trans Mountain → 6.0% (May 2024–Feb 2025, pre-tariff) → 12.2% after US tariffs: most of the shift predates the tariffs.

## Fix D
- Canada Canola seed (1205) (2025-08–2026-02, before the Mar-2026 deal): China volume -90% yoy; redirection by VOLUME 0.43 vs by value 0.42; unit value -0.7%.
- Canada Canola oil (1514) (2025-03–2026-02, before the Mar-2026 deal): China volume -100% yoy; redirection by VOLUME -2.61 vs by value -2.84; unit value +1.9%.
- Canada Oilcake/meal (2306) (2025-03–2026-02, before the Mar-2026 deal): China volume -79% yoy; redirection by VOLUME 1.08 vs by value -0.05; unit value -31.4% → redirected by DISCOUNTING (volume found buyers, value did not).
- Canada Peas (071310) (2025-03–2026-02, before the Mar-2026 deal): China volume -48% yoy; redirection by VOLUME 0.48 vs by value -0.45; unit value -18.3% → redirected by DISCOUNTING (volume found buyers, value did not).
- Canada Pork (0203) (2025-03–2026-02, before the Mar-2026 deal): China volume -56% yoy; redirection by VOLUME -0.53 vs by value 1.13; unit value +9.3%.
- Canada Seafood (0303-0307) (2025-03–2026-02, before the Mar-2026 deal): China volume -19% yoy; redirection by VOLUME 1.14 vs by value 1.56; unit value +3.6%.
- Canola seed to China: 36 kt/month (Sep 2025–Feb 2026, anti-dumping deposit) → 438 kt/month (Mar–Jul 2026, after the deal).
- Australia Wine (2204) after China reopened (2024-04): China 0.1 → 7.9 kt/month (China 14% of volume), rest of world -8% — China demand came on top of other markets.
- Australia Rock lobster (0306) after China reopened (2025-01): China 0.1 → 0.6 kt/month (China 70% of volume), rest of world -61% — sales swung back to China from other markets.
- Australia Barley (1003) after China reopened (2023-08): China 0.0 → 515.9 kt/month (China 75% of volume), rest of world -71% — sales swung back to China from other markets.
- Barley's reopening (Aug 2023) starts only 7 months into the Comtrade window, so its 'pre' period is short; treat it as indicative.
- ABS SITC 011: treat the 2020 redirection ratio as confounded — herd rebuilding after the 2019–20 drought cut beef supply (rest-of-world sales fell too). Volume-based estimates from BACI (Notebook 03) replace it.
- ABS SITC 321: treat the 2020 redirection ratio as confounded — 2021–22 coal price spike and 2022 floods — values and volumes diverge sharply. Volume-based estimates from BACI (Notebook 03) replace it.
- ABS SITC 043: treat the 2020 redirection ratio as confounded — record 2020–21 and 2021–22 harvests — rest-of-world gains exceed China's loss. Volume-based estimates from BACI (Notebook 03) replace it.
- ABS SITC 263: treat the 2020 redirection ratio as confounded — cotton crop swings from drought (2019–20) to record (2021–22). Volume-based estimates from BACI (Notebook 03) replace it.

## Fix E
- [main: pid + hs2^t + origin^t] Import quantity: pre-period mean +0.000 (sd 0.057); Dec 2024–Feb 2025 -0.073 relative to untouched products; after tariffs (Mar 2025–Jul 2026) -0.268 log points (≈-24%).
- [main: pid + hs2^t + origin^t] Import value: pre-period mean +0.013 (sd 0.040); Dec 2024–Feb 2025 -0.021 relative to untouched products; after tariffs (Mar 2025–Jul 2026) -0.256 log points (≈-23%).
- [robust: pid + hs2^t] Import quantity: pre-period mean -0.025 (sd 0.078); Dec 2024–Feb 2025 +0.027 relative to untouched products; after tariffs (Mar 2025–Jul 2026) -0.278 log points (≈-24%).
- [robust: pid + hs2^t] Import value: pre-period mean -0.002 (sd 0.063); Dec 2024–Feb 2025 +0.033 relative to untouched products; after tariffs (Mar 2025–Jul 2026) -0.306 log points (≈-26%).
- Stockpiling ahead of the tariffs shows up in raw imports but NOT relative to untouched products — importers front-loaded across the board. This replaces the year-on-year quantity elasticity (+0.31, n.s.) from the first run.

