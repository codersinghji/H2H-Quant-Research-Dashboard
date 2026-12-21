# Quantitative Momentum Strategy Research — NSE Stocks

## Project Overview

A quantitative research project focused on developing, backtesting, and evaluating a long-only momentum strategy using historical NSE stock data.

The project investigates momentum signals, portfolio construction, transaction costs, rebalancing frequency, risk metrics, and benchmark performance against the Nifty 500.

## Objectives

- Develop a systematic stock-selection strategy.
- Evaluate 20-day and 60-day momentum.
- Apply historical index membership and liquidity filters.
- Construct a portfolio of up to 10 stocks.
- Investigate transaction costs and portfolio turnover.
- Compare daily and 5-trading-day rebalancing.
- Evaluate strategy performance against Nifty 500.

## Technology Stack

- Python
- Pandas and NumPy
- Matplotlib
- Jupyter Notebook
- PyArrow
- Git and GitHub

## Dataset

Historical NSE stock data covering January 2016 to June 28, 2024.

The dataset includes:
- Daily stock OHLCV data.
- Historical Nifty 500 membership.
- Nifty 50 and Nifty 500 index data.
- Volatility and gold-related index data.

## Strategy Methodology

1. Calculate 20-day and 60-day momentum.
2. Calculate 60-day rolling volatility.
3. Apply historical Nifty 500 membership.
4. Apply a minimum rolling liquidity filter of ₹10 crore.
5. Select the top 10 eligible stocks using 60-day momentum.
6. Assign a maximum target weight of 10% per stock.
7. Compare daily and every-fifth-trading-day target rebalancing.
8. Include transaction costs in backtesting.

## Out-of-Sample Results

Period: January 2022 – June 28, 2024.

| Metric | Daily Strategy | 5-Day Strategy | Nifty 500 |
|---|---:|---:|---:|
| CAGR | 8.2% | 20.8% | 17.2% |
| Maximum Drawdown | -31.1% | -29.9% | -17.9% |
| Sharpe Ratio | 0.42 | 0.82 | 1.18 |
| Calmar Ratio | 0.26 | 0.69 | 0.96 |
| Volatility | 28.7% | 28.4% | 14.6% |

## Key Findings

- The 5-day strategy achieved a higher CAGR than Nifty 500 during the selected test period.
- Five-day rebalancing reduced trading activity compared with daily rebalancing.
- The strategy had higher volatility and maximum drawdown than the benchmark.
- Transaction costs had a substantial impact on strategy returns.
- The original daily strategy was particularly sensitive to transaction costs.

## Important Research Limitations

- The 5-day rebalancing frequency was selected after examining full-period results, creating potential selection bias.
- The test period is relatively short.
- Nifty 500 price-index returns exclude dividends.
- The dataset ends on June 28, 2024.
- Further walk-forward testing and robustness analysis are required.
- Backtested performance does not guarantee future results.

## Conclusion

The research demonstrates the importance of transaction costs and rebalancing frequency in systematic momentum strategies.

The 5-day approach delivered higher returns than Nifty 500 over the selected test period, but its lower Sharpe ratio and greater drawdown show that higher returns came with higher risk.

This project is for educational and quantitative research purposes, not investment advice.