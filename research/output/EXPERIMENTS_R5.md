# Research round 5 — a Bitcoin strategy worth paper trading?

_Generated 2026-12-03T03:12:35.016935+00:00_

Pass bar (set in advance): OOS Sharpe above buy-and-hold AND OOS max drawdown no deeper than 60% of buy-and-hold's AND full-history Sharpe above buy-and-hold.

## BTC-USD  (2015-04-05 to 2026-12-03; out-of-sample from 2022-08-25)

- **buy_hold**: full CAGR 59.6% Sharpe 1.05 maxDD -83.4% | OOS CAGR 26.9% Sharpe 0.74 maxDD -53.1% | in market 100.0% · 0.0 changes/yr
- **buy_hold_vt40**: full CAGR 41.0% Sharpe 1.02 maxDD -65.2% | OOS CAGR 21.8% Sharpe 0.69 maxDD -52.5% | in market 100.0% · 26.6 changes/yr · fail
- **sma_100**: full CAGR 62.0% Sharpe 1.22 maxDD -62.4% | OOS CAGR 24.4% Sharpe 0.81 maxDD -38.1% | in market 58.4% · 12.3 changes/yr · fail
- **sma_100_vt40**: full CAGR 42.3% Sharpe 1.23 maxDD -35.4% | OOS CAGR 20.6% Sharpe 0.79 maxDD -30.9% | in market 58.4% · 27.2 changes/yr · **PASS**
- **sma_150**: full CAGR 71.8% Sharpe 1.31 maxDD -61.8% | OOS CAGR 28.6% Sharpe 0.9 maxDD -27.6% | in market 60.5% · 6.7 changes/yr · **PASS**
- **sma_150_vt40**: full CAGR 48.0% Sharpe 1.34 maxDD -33.9% | OOS CAGR 22.8% Sharpe 0.83 maxDD -26.2% | in market 60.5% · 22.6 changes/yr · **PASS**
- **sma_200**: full CAGR 55.5% Sharpe 1.11 maxDD -70.4% | OOS CAGR 27.8% Sharpe 0.86 maxDD -32.9% | in market 61.0% · 6.5 changes/yr · fail
- **sma_200_vt40**: full CAGR 40.8% Sharpe 1.19 maxDD -47.0% | OOS CAGR 24.0% Sharpe 0.85 maxDD -25.4% | in market 61.0% · 22.4 changes/yr · **PASS**
- **cross_50_200**: full CAGR 48.4% Sharpe 1.0 maxDD -69.5% | OOS CAGR 7.9% Sharpe 0.39 maxDD -53.3% | in market 61.2% · 1.8 changes/yr · fail
- **cross_50_200_vt40**: full CAGR 29.7% Sharpe 0.93 maxDD -50.8% | OOS CAGR 3.7% Sharpe 0.27 maxDD -50.8% | in market 61.2% · 18.2 changes/yr · fail
- **mom_blend**: full CAGR 61.0% Sharpe 1.25 maxDD -62.6% | OOS CAGR 22.2% Sharpe 0.79 maxDD -27.9% | in market 83.2% · 44.9 changes/yr · **PASS**
- **mom_blend_vt40**: full CAGR 41.4% Sharpe 1.29 maxDD -41.6% | OOS CAGR 18.3% Sharpe 0.75 maxDD -26.9% | in market 83.2% · 56.2 changes/yr · **PASS**
- **breakout_50_20**: full CAGR 57.2% Sharpe 1.3 maxDD -53.6% | OOS CAGR 18.8% Sharpe 0.75 maxDD -33.8% | in market 39.0% · 6.7 changes/yr · fail
- **breakout_50_20_vt40**: full CAGR 42.0% Sharpe 1.39 maxDD -34.6% | OOS CAGR 15.4% Sharpe 0.71 maxDD -33.3% | in market 39.0% · 17.3 changes/yr · fail

Passing rules: sma_100_vt40, sma_150, sma_150_vt40, sma_200_vt40, mom_blend, mom_blend_vt40

Yearly returns (%), buy-and-hold vs sma_200 vs mom_blend:
- 2016: hold 123.8 · sma_200 123.8 · mom_blend 117.3
- 2017: hold 1368.9 · sma_200 1368.9 · mom_blend 1061.6
- 2018: hold -73.6 · sma_200 -59.3 · mom_blend -46.4
- 2019: hold 92.2 · sma_200 56.9 · mom_blend 68.2
- 2020: hold 303.2 · sma_200 179.2 · mom_blend 178.2
- 2021: hold 59.7 · sma_200 -24.1 · mom_blend 56.5
- 2022: hold -64.3 · sma_200 0.0 · mom_blend -32.2
- 2023: hold 155.4 · sma_200 93.0 · mom_blend 75.3
- 2024: hold 121.1 · sma_200 78.4 · mom_blend 72.6
- 2025: hold -6.3 · sma_200 -19.2 · mom_blend 3.3
- 2026: hold -32.2 · sma_200 2.5 · mom_blend -13.4

## ETH-USD  (2018-05-28 to 2026-12-03; out-of-sample from 2023-10-01)

- **buy_hold**: full CAGR 13.3% Sharpe 0.56 maxDD -86.4% | OOS CAGR -0.2% Sharpe 0.32 maxDD -67.6% | in market 100.0% · 0.0 changes/yr
- **buy_hold_vt40**: full CAGR 16.3% Sharpe 0.56 maxDD -64.3% | OOS CAGR 5.9% Sharpe 0.35 maxDD -55.8% | in market 100.0% · 25.5 changes/yr · fail
- **sma_100**: full CAGR 29.7% Sharpe 0.75 maxDD -74.9% | OOS CAGR 19.2% Sharpe 0.62 maxDD -50.6% | in market 52.2% · 14.3 changes/yr · fail
- **sma_100_vt40**: full CAGR 24.6% Sharpe 0.85 maxDD -45.8% | OOS CAGR 13.6% Sharpe 0.57 maxDD -40.5% | in market 52.2% · 26.8 changes/yr · **PASS**
- **sma_150**: full CAGR 33.6% Sharpe 0.8 maxDD -67.5% | OOS CAGR 19.9% Sharpe 0.63 maxDD -44.7% | in market 51.4% · 8.0 changes/yr · fail
- **sma_150_vt40**: full CAGR 30.1% Sharpe 0.99 maxDD -32.0% | OOS CAGR 18.5% Sharpe 0.71 maxDD -32.0% | in market 51.4% · 20.2 changes/yr · **PASS**
- **sma_200**: full CAGR 37.7% Sharpe 0.85 maxDD -71.5% | OOS CAGR 16.3% Sharpe 0.56 maxDD -42.7% | in market 51.0% · 5.4 changes/yr · fail
- **sma_200_vt40**: full CAGR 29.7% Sharpe 0.99 maxDD -37.2% | OOS CAGR 16.6% Sharpe 0.65 maxDD -31.7% | in market 51.0% · 17.5 changes/yr · **PASS**
- **cross_50_200**: full CAGR 19.6% Sharpe 0.61 maxDD -78.1% | OOS CAGR -12.2% Sharpe -0.06 maxDD -69.1% | in market 51.7% · 2.1 changes/yr · fail
- **cross_50_200_vt40**: full CAGR 15.0% Sharpe 0.6 maxDD -55.6% | OOS CAGR -4.6% Sharpe 0.01 maxDD -55.6% | in market 51.7% · 14.8 changes/yr · fail
- **mom_blend**: full CAGR 31.9% Sharpe 0.79 maxDD -60.7% | OOS CAGR 10.0% Sharpe 0.44 maxDD -42.2% | in market 77.9% · 44.2 changes/yr · fail
- **mom_blend_vt40**: full CAGR 22.8% Sharpe 0.85 maxDD -32.1% | OOS CAGR 10.4% Sharpe 0.49 maxDD -32.1% | in market 77.9% · 52.7 changes/yr · **PASS**
- **breakout_50_20**: full CAGR 34.3% Sharpe 0.86 maxDD -65.0% | OOS CAGR 25.5% Sharpe 0.8 maxDD -35.2% | in market 35.5% · 6.6 changes/yr · **PASS**
- **breakout_50_20_vt40**: full CAGR 23.5% Sharpe 0.91 maxDD -39.1% | OOS CAGR 18.8% Sharpe 0.79 maxDD -28.6% | in market 35.5% · 15.3 changes/yr · **PASS**

Passing rules: sma_100_vt40, sma_150_vt40, sma_200_vt40, mom_blend_vt40, breakout_50_20, breakout_50_20_vt40

Yearly returns (%), buy-and-hold vs sma_200 vs mom_blend:
- 2019: hold -2.8 · sma_200 5.0 · mom_blend 10.2
- 2020: hold 469.2 · sma_200 136.5 · mom_blend 168.6
- 2021: hold 399.1 · sma_200 287.7 · mom_blend 328.8
- 2022: hold -67.5 · sma_200 -16.7 · mom_blend -29.3
- 2023: hold 90.6 · sma_200 48.5 · mom_blend 29.3
- 2024: hold 46.1 · sma_200 46.9 · mom_blend 17.6
- 2025: hold -11.0 · sma_200 -6.7 · mom_blend 8.3
- 2026: hold -44.0 · sma_200 -6.3 · mom_blend -14.0
