# Research round 4 — win bigger, lose smaller?

_Generated 2026-12-03T03:12:23.600836+00:00_

## EXP A Stops on the position book (per trade, after 20 bps round trip)
- **no_stop**: n 1440 · win 56.2% · avg trade 1.7% · avg win 8.06% · avg loss -6.46% · worst -37.8% · win/loss 1.25 · t 6.23 | OOS avg trade 2.06% avg loss -6.42% (n 573)
- **atr2_stop**: n 1440 · win 35.8% · avg trade 0.56% · avg win 9.45% · avg loss -4.4% · worst -27.0% · win/loss 2.15 · t 2.38 | OOS avg trade 0.68% avg loss -4.42% (n 573)
- **atr3_stop**: n 1440 · win 44.3% · avg trade 0.84% · avg win 8.78% · avg loss -5.48% · worst -27.0% · win/loss 1.6 · t 3.32 | OOS avg trade 0.91% avg loss -5.6% (n 573)
- **trail10_stop**: n 1440 · win 50.8% · avg trade 1.02% · avg win 8.09% · avg loss -6.26% · worst -21.3% · win/loss 1.29 · t 3.98 | OOS avg trade 1.16% avg loss -6.25% (n 573)
- **trail15_stop**: n 1440 · win 55.1% · avg trade 1.42% · avg win 8.03% · avg loss -6.7% · worst -33.2% · win/loss 1.2 · t 5.24 | OOS avg trade 1.61% avg loss -6.82% (n 573)

## EXP B Multi-asset trend following (2007+)
- **trend_long_flat_12m**: full CAGR 3.6% Sharpe 0.73 maxDD -14.4% | OOS CAGR 3.0% Sharpe 0.55 maxDD -14.4% | years {'2008': 0.4, '2018': -3.9, '2020': -3.5, '2022': -2.9}
- **trend_long_flat_blend**: full CAGR 2.4% Sharpe 0.64 maxDD -11.8% | OOS CAGR 2.1% Sharpe 0.51 maxDD -11.8% | years {'2008': 4.3, '2018': -1.6, '2020': -2.4, '2022': 0.2}
- **trend_long_short_blend**: full CAGR 1.5% Sharpe 0.3 maxDD -15.6% | OOS CAGR 0.3% Sharpe 0.08 maxDD -15.6% | years {'2008': 12.6, '2018': -1.2, '2020': -8.0, '2022': 5.0}
- **spy_buy_hold**: full CAGR 10.6% Sharpe 0.61 maxDD -55.2% | OOS CAGR 14.6% Sharpe 0.78 maxDD -33.7% | years {'2008': -36.8, '2018': -4.6, '2020': 18.3, '2022': -18.2}
- **equal_weight_all_assets**: full CAGR 6.8% Sharpe 0.63 maxDD -34.7% | OOS CAGR 8.8% Sharpe 0.79 maxDD -23.4%

## EXP C Stock selection variants (same universe)
- **momentum**: full CAGR 24.8% Sharpe 0.97 maxDD -31.0% | OOS CAGR 30.0% Sharpe 1.24 maxDD -26.7%
- **momentum_ex_high_vol**: full CAGR 12.3% Sharpe 0.72 maxDD -29.9% | OOS CAGR 15.0% Sharpe 1.04 maxDD -16.9%
- **smooth_momentum**: full CAGR 14.7% Sharpe 0.73 maxDD -29.7% | OOS CAGR 14.9% Sharpe 0.87 maxDD -18.9%
- **low_vol**: full CAGR 7.2% Sharpe 0.56 maxDD -28.1% | OOS CAGR 10.2% Sharpe 0.91 maxDD -10.5%
- **equal_weight_same_universe**: full CAGR 14.4% Sharpe 0.8 maxDD -35.5% | OOS CAGR 18.4% Sharpe 1.27 maxDD -17.4%

## EXP D Equity momentum + trend, combined
- **equity_momentum_voltarget15**: full CAGR 14.2% Sharpe 0.93 maxDD -19.0% | OOS CAGR 20.2% Sharpe 1.23 maxDD -16.0%
- **trend_same_period**: full CAGR 2.1% Sharpe 0.56 maxDD -11.8% | OOS CAGR 4.4% Sharpe 1.2 maxDD -3.4%
- **combo_50_50**: full CAGR 8.3% Sharpe 0.93 maxDD -13.3% | OOS CAGR 12.3% Sharpe 1.31 maxDD -9.5%
- correlation_daily: 0.51
- trend_variant_used: trend_long_flat_blend
- **spy_same_period**: full CAGR 13.6% Sharpe 0.77 maxDD -33.7% | OOS CAGR 19.8% Sharpe 1.22 maxDD -18.8%

## EXP F Conditions-score sizing on the momentum book
- **constant_100pct**: full CAGR 24.8% Sharpe 0.97 maxDD -31.0% | OOS CAGR 30.0% Sharpe 1.24 maxDD -26.7%
- **conditions_score_sizing**: full CAGR 13.9% Sharpe 0.93 maxDD -16.2% | OOS CAGR 20.8% Sharpe 1.22 maxDD -15.3%
- **constant_at_same_average_size**: full CAGR 16.9% Sharpe 0.97 maxDD -21.3% | OOS CAGR 19.8% Sharpe 1.24 maxDD -18.5%
- **vol_target_15pct**: full CAGR 14.2% Sharpe 0.93 maxDD -19.0% | OOS CAGR 20.2% Sharpe 1.23 maxDD -16.0%
- average_exposure_pct: 66.7
- days_by_exposure_pct: {'0': 199, '25': 292, '50': 290, '75': 732, '100': 728}
- credit_check_available: True
- spy_next_month_by_score: {'0': {'avg_pct': 1.89, 'days': 62}, '1': {'avg_pct': 3.6, 'days': 196}, '2': {'avg_pct': 0.9, 'days': 137}, '3': {'avg_pct': 0.46, 'days': 406}, '4': {'avg_pct': 1.03, 'days': 806}, '5': {'avg_pct': 1.26, 'days': 816}}

## EXP E Risk dial on the combination (up to 2x, 5%/yr financing)
- **vol_target_10pct**: full CAGR 9.3% Sharpe 0.89 maxDD -12.0% | OOS CAGR 12.6% Sharpe 1.14 maxDD -11.1%
- **vol_target_15pct**: full CAGR 10.8% Sharpe 0.75 maxDD -17.9% | OOS CAGR 16.1% Sharpe 1.03 maxDD -16.0%
- **vol_target_20pct**: full CAGR 11.1% Sharpe 0.7 maxDD -21.6% | OOS CAGR 18.3% Sharpe 1.01 maxDD -18.7%
- **vol_target_25pct**: full CAGR 11.1% Sharpe 0.68 maxDD -23.9% | OOS CAGR 18.9% Sharpe 1.04 maxDD -18.8%