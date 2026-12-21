
from pathlib import Path

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go


# =========================================================
# 1. PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="NSE Quant Research | Strategy Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)


# =========================================================
# 2. CUSTOM CSS
# =========================================================

css_path = Path("assets/style.css")

if css_path.exists():
    css = css_path.read_text(encoding="utf-8")
    st.markdown(
        f"<style>{css}</style>",
        unsafe_allow_html=True
    )
else:
    st.markdown("""
    <style>
    .stApp {
        background-color: #0B1120;
        color: #E5E7EB;
    }

    .block-container {
        padding-top: 2rem;
        max-width: 1500px;
    }

    section[data-testid="stSidebar"] {
        background-color: #111C30;
        border-right: 1px solid #26364D;
    }

    div[data-testid="stMetric"] {
        background: #17243A;
        border: 1px solid #30445F;
        padding: 16px;
        border-radius: 12px;
    }

    div[data-testid="stMetricValue"] {
        color: #4ADE80;
    }

    h1, h2, h3 {
        color: #F8FAFC;
    }

    .quant-footer {
        text-align: center;
        color: #94A3B8;
        font-size: 13px;
        padding: 20px;
    }
    </style>
    """, unsafe_allow_html=True)


# =========================================================
# 3. HISTORICAL BACKTEST RESULTS
# =========================================================

oos = pd.DataFrame({
    "Strategy": [
        "Original Daily",
        "5-Day Rebalance",
        "Nifty 500"
    ],
    "CAGR (%)": [8.2, 20.8, 17.2],
    "Max Drawdown (%)": [-31.1, -29.9, -17.9],
    "Sharpe Ratio": [0.42, 0.82, 1.18],
    "Calmar Ratio": [0.26, 0.69, 0.96],
    "Volatility (%)": [28.7, 28.4, 14.6]
})


costs = pd.DataFrame({
    "Cost per side (%)": [
        0.00, 0.10, 0.20, 0.30, 0.50
    ],
    "CAGR (%)": [
        22.0, 13.0, 4.7, -2.9, -16.5
    ],
    "Sharpe Ratio": [
        0.93, 0.62, 0.31, 0.01, -0.60
    ],
    "Max Drawdown (%)": [
        -42.1, -50.8, -59.7, -67.0, -82.8
    ],
    "Final Equity": [
        4.419, 2.497, 1.414, 0.803, 0.260
    ]
})


full_period = pd.DataFrame({
    "Metric": [
        "CAGR (%)",
        "Max Drawdown (%)",
        "Sharpe",
        "Calmar",
        "Volatility (%)"
    ],
    "Original Daily": [
        4.7, -59.7, 0.31, 0.08, 25.3
    ],
    "5-Day Rebalance": [
        21.6, -44.9, 0.91, 0.48, 25.6
    ]
})


yearly_5day = pd.DataFrame({
    "Year": [
        "2017", "2018", "2019", "2020",
        "2021", "2022", "2023", "2024*"
    ],
    "Return (%)": [
        60.9, -32.4, 4.8, 20.1,
        96.9, 2.6, 54.6, 0.9
    ]
})


yearly_original = pd.DataFrame({
    "Year": [
        "2017", "2018", "2019", "2020",
        "2021", "2022", "2023", "2024*"
    ],
    "Return (%)": [
        35.4, -39.9, -10.9, 14.6,
        39.3, -7.2, 42.4, -7.6
    ]
})


# =========================================================
# 4. LOAD REAL EQUITY DATA
# =========================================================

equity_file = Path("dashboard_equity_data.csv")

equity_data = None

equity_columns = [
    "Original_Daily_Equity",
    "Five_Day_Equity",
    "Nifty_500_Equity"
]

return_columns = [
    "Original_Daily_Daily_Return",
    "Five_Day_Daily_Return",
    "Nifty_500_Daily_Return"
]

drawdown_columns = [
    "Original_Daily_Drawdown",
    "Five_Day_Drawdown",
    "Nifty_500_Drawdown"
]

required_columns = (
    equity_columns +
    return_columns +
    drawdown_columns
)

if equity_file.exists():

    try:

        equity_data = pd.read_csv(
            equity_file,
            index_col=0,
            parse_dates=True
        )

        equity_data.index.name = "Date"

        equity_data = equity_data.sort_index()

        missing_columns = [
            col for col in required_columns
            if col not in equity_data.columns
        ]

        if missing_columns:
            st.error(
                f"Missing columns in equity CSV: {missing_columns}"
            )
            equity_data = None

        else:
            equity_data = equity_data.dropna(
                subset=equity_columns
            )

    except Exception as error:

        st.error(
            f"Unable to read equity CSV: {error}"
        )

        equity_data = None


# =========================================================
# 5. SIDEBAR NAVIGATION
# =========================================================

st.sidebar.title("📊 NSE QUANT RESEARCH")

st.sidebar.caption(
    "H TO H Partners LLP | Track A"
)

st.sidebar.divider()

page = st.sidebar.radio(
    "NAVIGATION",
    [
        "Executive Overview",
        "Strategy Explanation",
        "Performance Comparison",
        "Equity & Drawdown",
        "Risk Analysis",
        "Transaction Costs",
        "Rebalancing Analysis",
        "Research Findings",
        "Data & Limitations"
    ]
)

st.sidebar.divider()

st.sidebar.markdown(
    "### Strategy Configuration"
)

st.sidebar.write(
    "Universe: Historical Nifty 500"
)

st.sidebar.write(
    "Portfolio: Long-only"
)

st.sidebar.write(
    "Selected stocks: Top 10"
)

st.sidebar.write(
    "Target weight: 10% each"
)

st.sidebar.write(
    "Stock transaction cost: 0.20% per side"
)

st.sidebar.write(
    "Cash return assumption: 6% annually"
)

st.sidebar.divider()

st.sidebar.caption(
    "Historical backtest | Research prototype | Not live trading"
)


# =========================================================
# 6. REUSABLE FUNCTIONS
# =========================================================

def metric_row(items):

    cols = st.columns(len(items))

    for col, (label, value, help_text) in zip(cols, items):

        col.metric(
            label=label,
            value=value,
            help=help_text
        )


def chart_layout(fig, height=400):

    fig.update_layout(
        height=height,
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        margin=dict(
            l=20,
            r=20,
            t=45,
            b=20
        ),
        legend_title_text="",
        hovermode="x unified"
    )

    st.plotly_chart(
        fig,
        width="stretch"
    )


def create_equity_chart(data):

    fig = go.Figure()

    for column in data.columns:

        fig.add_trace(
            go.Scatter(
                x=data.index,
                y=data[column],
                mode="lines",
                name=column
            )
        )

    fig.update_layout(
        title="Normalized Equity Curve",
        xaxis_title="Date",
        yaxis_title="Portfolio Value",
        hovermode="x unified"
    )

    return fig


# =========================================================
# PAGE 1: EXECUTIVE OVERVIEW
# =========================================================

if page == "Executive Overview":

    st.title(
        "NSE Quantitative Strategy Dashboard"
    )

    st.caption(
        "Historical research | Indian equities | Momentum-based portfolio"
    )

    st.info(
        "This dashboard presents historical backtest results. "
        "It is a research prototype, not a live trading system."
    )

    st.subheader(
        "Out-of-Sample Performance"
    )

    metric_row([
        (
            "5-Day Strategy CAGR",
            "20.8%",
            "January 2022 to June 28, 2024"
        ),
        (
            "Nifty 500 CAGR",
            "17.2%",
            "Price-index benchmark"
        ),
        (
            "5-Day Strategy Sharpe",
            "0.82",
            "Out-of-sample"
        ),
        (
            "5-Day Strategy Max DD",
            "-29.9%",
            "Out-of-sample"
        )
    ])

    st.divider()

    st.subheader(
        "Strategy vs Benchmark"
    )

    st.dataframe(
        oos.set_index("Strategy"),
        width="stretch"
    )

    fig = go.Figure()

    fig.add_trace(
        go.Bar(
            x=oos["Strategy"],
            y=oos["CAGR (%)"],
            name="CAGR"
        )
    )

    fig.add_trace(
        go.Bar(
            x=oos["Strategy"],
            y=oos["Volatility (%)"],
            name="Volatility"
        )
    )

    fig.update_layout(
        barmode="group",
        title="Out-of-Sample CAGR vs Volatility",
        yaxis_title="Percentage"
    )

    chart_layout(fig)

    st.subheader(
        "Key Research Observations"
    )

    col1, col2 = st.columns(2)

    with col1:

        st.markdown("""
        **Positive observations**

        - 5-day strategy CAGR exceeded the Nifty 500 benchmark.
        - 5-day rebalancing reduced the number of trades.
        - Out-of-sample CAGR was higher than the benchmark.
        """)

    with col2:

        st.markdown("""
        **Important concerns**

        - Strategy volatility remained much higher than Nifty 500.
        - Maximum drawdown was materially worse than the benchmark.
        - 2023 contributed significantly to the out-of-sample result.
        """)


# =========================================================
# PAGE 2: STRATEGY EXPLANATION
# =========================================================

elif page == "Strategy Explanation":

    st.title(
        "Strategy Methodology"
    )

    st.caption(
        "How the quantitative stock-selection model works"
    )

    st.subheader(
        "Research Hypothesis"
    )

    st.markdown("""
    Stocks showing positive medium-term momentum, supported by
    sufficient liquidity, may continue to exhibit relative strength.

    The strategy selects the strongest eligible stocks from the
    historical Nifty 500 universe.
    """)

    st.divider()

    st.subheader(
        "Selection Rules"
    )

    rules = [
        (
            "1. Historical universe",
            "Consider stocks that were Nifty 500 members on the relevant date."
        ),
        (
            "2. Positive 20-day momentum",
            "The stock's 20-day price return must be greater than zero."
        ),
        (
            "3. Positive 60-day momentum",
            "The stock's 60-day price return must be greater than zero."
        ),
        (
            "4. Liquidity filter",
            "60-day median traded value must be at least ₹10 crore."
        ),
        (
            "5. Volatility data check",
            "60-day rolling volatility must be available."
        ),
        (
            "6. Ranking",
            "Rank eligible stocks by 60-day momentum and select the top 10."
        ),
        (
            "7. Portfolio allocation",
            "Assign a target weight of 10% to each selected stock."
        )
    ]

    for heading, description in rules:

        with st.container(border=True):

            st.markdown(
                f"**{heading}**"
            )

            st.write(description)

    st.divider()

    st.subheader(
        "Strategy Formulas"
    )

    st.latex(
        r"Momentum_{20} = \frac{P_t}{P_{t-20}} - 1"
    )

    st.latex(
        r"Momentum_{60} = \frac{P_t}{P_{t-60}} - 1"
    )

    st.latex(
        r"TradedValue_t = Close_t \times Volume_t"
    )

    st.latex(
        r"TargetWeight_i = 10\% \quad \text{for each selected stock}"
    )

    st.divider()

    st.subheader(
        "Research Workflow"
    )

    steps = [
        "Historical stock data",
        "Historical Nifty 500 membership",
        "Momentum and liquidity calculations",
        "Eligibility filtering",
        "Top 10 stock selection",
        "Portfolio weight generation",
        "Next-session execution",
        "Transaction costs and performance evaluation"
    ]

    for i, step in enumerate(steps, start=1):

        st.markdown(
            f"**{i}.** {step}"
        )

    st.warning(
        "Timing rule: signals use information available through date t close "
        "and target weights are executed at the next session's open. "
        "This is intended to avoid same-close execution look-ahead."
    )

    st.subheader(
        "Portfolio Constraints"
    )

    st.markdown("""
    - Long-only portfolio.
    - No leverage.
    - Maximum target weight per stock: 10%.
    - Total stock target weight cannot exceed 100%.
    - Cash earns an assumed annual return of 6%.
    - Stock transaction cost: 0.20% per side.
    """)


# =========================================================
# PAGE 3: PERFORMANCE COMPARISON
# =========================================================

elif page == "Performance Comparison":

    st.title(
        "Performance Comparison"
    )

    st.subheader(
        "Out-of-Sample Results"
    )

    st.caption(
        "Period: January 2022 to June 28, 2024"
    )

    st.dataframe(
        oos.set_index("Strategy"),
        width="stretch"
    )

    fig = px.bar(
        oos,
        x="Strategy",
        y="CAGR (%)",
        title="Out-of-Sample CAGR Comparison",
        text="CAGR (%)"
    )

    chart_layout(fig)

    fig = px.bar(
        oos,
        x="Strategy",
        y="Sharpe Ratio",
        title="Out-of-Sample Sharpe Ratio"
    )

    chart_layout(fig)

    st.divider()

    st.subheader(
        "Full-Period Rebalancing Comparison"
    )

    st.caption(
        "Reported full-period results; this is a different period "
        "from the out-of-sample comparison above."
    )

    st.dataframe(
        full_period.set_index("Metric"),
        width="stretch"
    )

    fig = px.bar(
        full_period,
        x="Metric",
        y=[
            "Original Daily",
            "5-Day Rebalance"
        ],
        barmode="group",
        title="Full-Period Strategy Metrics"
    )

    chart_layout(fig)

    st.warning(
        "The 5-day schedule was selected after reviewing full-period "
        "results. Therefore, the later out-of-sample comparison may still "
        "contain strategy-selection bias."
    )


# =========================================================
# PAGE 4: REAL EQUITY & DRAWDOWN
# =========================================================

elif page == "Equity & Drawdown":

    st.title(
        "Real Backtest Performance"
    )

    st.caption(
        "Actual out-of-sample equity, returns and drawdown"
    )

    if equity_data is None:

        st.error(
            "Equity data unavailable. Make sure "
            "dashboard_equity_data.csv exists in the project folder "
            "and contains all required columns."
        )

    elif len(equity_data) < 2:

        st.warning(
            "At least two valid observations are required."
        )

    else:

        st.subheader(
            "Select Analysis Period"
        )

        min_date = equity_data.index.min().date()
        max_date = equity_data.index.max().date()

        selected_dates = st.date_input(
            "Choose date range",
            value=(min_date, max_date),
            min_value=min_date,
            max_value=max_date
        )

        if not isinstance(
            selected_dates,
            (tuple, list)
        ):

            selected_dates = (
                selected_dates,
                selected_dates
            )

        if len(selected_dates) == 2:

            start_date, end_date = selected_dates

            filtered = equity_data.loc[
                (equity_data.index.date >= start_date) &
                (equity_data.index.date <= end_date)
            ]

        else:

            filtered = equity_data.copy()

        if len(filtered) < 2:

            st.warning(
                "Please select a date range containing at least "
                "two trading sessions."
            )

        else:

            # -----------------------------------------
            # EQUITY
            # -----------------------------------------

            selected_equity = (
                filtered[equity_columns] /
                filtered[equity_columns].iloc[0]
            )

            selected_equity.columns = [
                "Original Daily",
                "5-Day Rebalance",
                "Nifty 500"
            ]

            # -----------------------------------------
            # DAILY RETURNS
            # -----------------------------------------

            selected_returns = (
                filtered[return_columns] * 100
            )

            selected_returns.columns = [
                "Original Daily",
                "5-Day Rebalance",
                "Nifty 500"
            ]

            # -----------------------------------------
            # DRAWDOWN
            # -----------------------------------------

            selected_drawdown = (
                selected_equity /
                selected_equity.cummax() - 1
            ) * 100

            selected_drawdown.columns = [
                "Original Daily",
                "5-Day Rebalance",
                "Nifty 500"
            ]

            # -----------------------------------------
            # SELECTED PERIOD METRICS
            # -----------------------------------------

            days = (
                filtered.index[-1] -
                filtered.index[0]
            ).days

            years = days / 365.25

            period_returns = (
                selected_equity.iloc[-1] - 1
            ) * 100

            if years > 0:

                cagr_values = (
                    selected_equity.iloc[-1] **
                    (1 / years) - 1
                ) * 100

            else:

                cagr_values = period_returns

            max_drawdowns = selected_drawdown.min()

            st.divider()

            st.subheader(
                "Selected Period Performance"
            )

            metric_row([
                (
                    "5-Day Return",
                    f"{period_returns['5-Day Rebalance']:.2f}%",
                    "Cumulative selected-period return"
                ),
                (
                    "Nifty 500 Return",
                    f"{period_returns['Nifty 500']:.2f}%",
                    "Cumulative benchmark return"
                ),
                (
                    "5-Day CAGR",
                    f"{cagr_values['5-Day Rebalance']:.2f}%",
                    "Annualized selected-period return"
                ),
                (
                    "5-Day Max Drawdown",
                    f"{max_drawdowns['5-Day Rebalance']:.2f}%",
                    "Selected-period maximum drawdown"
                )
            ])

            st.divider()

            # -----------------------------------------
            # CHART 1: EQUITY CURVE
            # -----------------------------------------

            st.subheader(
                "1. Actual Equity Curve"
            )

            fig = create_equity_chart(
                selected_equity
            )

            fig.update_layout(
                title="Strategy vs Nifty 500 | Normalized Equity",
                yaxis_title="Normalized Portfolio Value"
            )

            chart_layout(
                fig,
                height=500
            )

            st.caption(
                "All three equity curves start at 1.0 "
                "at the beginning of the selected period."
            )

            st.divider()

            # -----------------------------------------
            # CHART 2: DRAWDOWN
            # -----------------------------------------

            st.subheader(
                "2. Portfolio Drawdown"
            )

            fig = go.Figure()

            for column in selected_drawdown.columns:

                fig.add_trace(
                    go.Scatter(
                        x=selected_drawdown.index,
                        y=selected_drawdown[column],
                        mode="lines",
                        name=column
                    )
                )

            fig.update_layout(
                title="Historical Portfolio Drawdown",
                xaxis_title="Date",
                yaxis_title="Drawdown (%)",
                hovermode="x unified"
            )

            chart_layout(
                fig,
                height=450
            )

            st.dataframe(
                max_drawdowns.rename(
                    "Maximum Drawdown (%)"
                ).to_frame(),
                width="stretch"
            )

            st.divider()

            # -----------------------------------------
            # CHART 3: DAILY RETURNS
            # -----------------------------------------

            st.subheader(
                "3. Daily Returns"
            )

            fig = go.Figure()

            for column in selected_returns.columns:

                fig.add_trace(
                    go.Scatter(
                        x=selected_returns.index,
                        y=selected_returns[column],
                        mode="lines",
                        name=column
                    )
                )

            fig.update_layout(
                title="Daily Percentage Returns",
                xaxis_title="Date",
                yaxis_title="Daily Return (%)",
                hovermode="x unified"
            )

            chart_layout(
                fig,
                height=450
            )

            st.divider()

            # -----------------------------------------
            # CHART 4: RETURN DISTRIBUTION
            # -----------------------------------------

            st.subheader(
                "4. Daily Return Distribution"
            )

            fig = go.Figure()

            for column in selected_returns.columns:

                fig.add_trace(
                    go.Histogram(
                        x=selected_returns[column].dropna(),
                        name=column,
                        opacity=0.65,
                        nbinsx=50
                    )
                )

            fig.update_layout(
                title="Distribution of Daily Returns",
                xaxis_title="Daily Return (%)",
                yaxis_title="Number of Trading Days",
                barmode="overlay"
            )

            chart_layout(
                fig,
                height=450
            )

            st.divider()

            # -----------------------------------------
            # DATA TABLE
            # -----------------------------------------

            st.subheader(
                "Historical Equity Data"
            )

            st.dataframe(
                filtered,
                width="stretch"
            )

            st.download_button(
                "Download Filtered Equity Data",
                data=filtered.to_csv().encode("utf-8"),
                file_name="filtered_backtest_equity.csv",
                mime="text/csv"
            )

            st.success(
                f"Loaded {len(filtered)} actual trading-day observations."
            )


# =========================================================
# PAGE 5: RISK ANALYSIS
# =========================================================

elif page == "Risk Analysis":

    st.title(
        "Risk Analysis"
    )

    st.subheader(
        "Out-of-Sample Risk Metrics"
    )

    risk = oos[[
        "Strategy",
        "Max Drawdown (%)",
        "Volatility (%)",
        "Sharpe Ratio",
        "Calmar Ratio"
    ]]

    st.dataframe(
        risk.set_index("Strategy"),
        width="stretch"
    )

    fig = px.bar(
        oos,
        x="Strategy",
        y="Max Drawdown (%)",
        title="Maximum Drawdown Comparison",
        text="Max Drawdown (%)"
    )

    chart_layout(fig)

    fig = px.bar(
        oos,
        x="Strategy",
        y="Volatility (%)",
        title="Annualized Volatility Comparison"
    )

    chart_layout(fig)

    st.divider()

    st.subheader(
        "Historical Strategy Drawdown"
    )

    metric_row([
        (
            "Original Strategy Max DD",
            "-59.75%",
            "Full-period result"
        ),
        (
            "Peak Date",
            "13 Nov 2017",
            "Historical equity peak"
        ),
        (
            "Trough Date",
            "20 Apr 2020",
            "Historical equity trough"
        )
    ])

    st.markdown("""
    **Drawdown research observations**

    - The largest historical drawdown occurred between the 2017 peak
      and the April 2020 trough.
    - The 2020 market period was a major contributor to the drawdown.
    - Estimated transaction costs were a significant part of the
      peak-to-trough equity decline.
    - The 5-day strategy's out-of-sample drawdown was still larger
      than the Nifty 500's drawdown.
    """)

    st.warning(
        "A higher CAGR does not automatically mean a better risk-adjusted "
        "strategy. Drawdown, volatility and Sharpe ratio must also be considered."
    )


# =========================================================
# PAGE 6: TRANSACTION COSTS
# =========================================================

elif page == "Transaction Costs":

    st.title(
        "Transaction Cost Analysis"
    )

    st.caption(
        "Reported historical sensitivity tests. Values are not "
        "interpolated or recalculated by this dashboard."
    )

    st.subheader(
        "Cost Sensitivity"
    )

    st.dataframe(
        costs.set_index("Cost per side (%)"),
        width="stretch"
    )

    fig = px.line(
        costs,
        x="Cost per side (%)",
        y="CAGR (%)",
        markers=True,
        title="Impact of Transaction Costs on CAGR"
    )

    chart_layout(fig)

    fig = px.line(
        costs,
        x="Cost per side (%)",
        y="Final Equity",
        markers=True,
        title="Final Equity Across Cost Assumptions"
    )

    chart_layout(fig)

    st.divider()

    metric_row([
        (
            "Base Cost",
            "0.20%",
            "Per side"
        ),
        (
            "Base Strategy CAGR",
            "4.7%",
            "Full-period original strategy"
        ),
        (
            "Break-even Cost",
            "0.0553%",
            "Approximate cost per side vs Nifty 500"
        )
    ])

    st.error(
        "The original daily strategy is highly sensitive to transaction costs. "
        "At the 0.20% per-side assumption, its full-period CAGR was below "
        "the Nifty 500 benchmark."
    )

    st.markdown("""
    **Interpretation**

    As trading costs increase, strategy CAGR and final equity decline.
    This highlights the importance of turnover control, realistic execution
    assumptions and liquidity constraints.
    """)


# =========================================================
# PAGE 7: REBALANCING ANALYSIS
# =========================================================

elif page == "Rebalancing Analysis":

    st.title(
        "Rebalancing Frequency Analysis"
    )

    st.subheader(
        "Full-Period Performance"
    )

    st.dataframe(
        full_period.set_index("Metric"),
        width="stretch"
    )

    st.subheader(
        "Reported Trade Counts"
    )

    metric_row([
        (
            "Original Daily Trades",
            "6,102",
            "Full-period backtest"
        ),
        (
            "5-Day Trades",
            "2,616",
            "Full-period backtest"
        ),
        (
            "Trade Reduction",
            "57.1%",
            "Approximate reduction"
        )
    ])

    st.divider()

    st.subheader(
        "Yearly Returns: 5-Day Strategy"
    )

    fig = px.bar(
        yearly_5day,
        x="Year",
        y="Return (%)",
        title="5-Day Strategy Yearly Returns",
        text="Return (%)"
    )

    fig.add_hline(
        y=0,
        line_dash="dash"
    )

    chart_layout(fig)

    st.subheader(
        "Yearly Returns: Original Daily Strategy"
    )

    fig = px.bar(
        yearly_original,
        x="Year",
        y="Return (%)",
        title="Original Daily Strategy Yearly Returns",
        text="Return (%)"
    )

    fig.add_hline(
        y=0,
        line_dash="dash"
    )

    chart_layout(fig)

    st.warning(
        "2024 covers only data through June 28, 2024. "
        "The 2021 return of 96.9% for the 5-day strategy is unusually high "
        "and deserves further robustness testing."
    )

    st.markdown("""
    **Research interpretation**

    The 5-day schedule produced fewer trades and improved reported
    full-period and out-of-sample CAGR. However, the schedule was selected
    after reviewing full-period performance. This introduces a risk of
    selection bias and should be disclosed in the research report.
    """)


# =========================================================
# PAGE 8: RESEARCH FINDINGS
# =========================================================

elif page == "Research Findings":

    st.title(
        "Research Findings"
    )

    st.subheader(
        "Confirmed Research Observations"
    )

    findings = [
        (
            "1. Benchmark comparison",
            "The 5-day strategy achieved 20.8% out-of-sample CAGR versus "
            "17.2% for the Nifty 500."
        ),
        (
            "2. Risk comparison",
            "The Nifty 500 had lower out-of-sample volatility and a "
            "smaller maximum drawdown."
        ),
        (
            "3. Transaction-cost sensitivity",
            "The original daily strategy's returns deteriorated sharply "
            "as transaction costs increased."
        ),
        (
            "4. Turnover",
            "The 5-day strategy generated 2,616 trades compared with "
            "6,102 for the original daily strategy."
        ),
        (
            "5. Drawdown",
            "The original strategy experienced a full-period maximum "
            "drawdown of approximately 59.75%."
        ),
        (
            "6. Yearly performance",
            "The 5-day strategy's strong 2021 and 2023 results require "
            "additional robustness checks."
        )
    ]

    for heading, description in findings:

        with st.container(border=True):

            st.markdown(
                f"**{heading}**"
            )

            st.write(description)

    st.divider()

    st.subheader(
        "Potential Next Research Tests"
    )

    st.markdown("""
    - Test alternative momentum lookback periods.
    - Test different portfolio sizes and weight constraints.
    - Compare weekly, monthly and other rebalance schedules.
    - Test performance under higher transaction costs.
    - Conduct rolling out-of-sample validation.
    - Examine performance across different market regimes.
    - Test survivorship and historical universe construction carefully.
    - Evaluate sensitivity to execution-price assumptions.
    """)

    st.info(
        "These are proposed future experiments, not completed results."
    )


# =========================================================
# PAGE 9: DATA & LIMITATIONS
# =========================================================

elif page == "Data & Limitations":

    st.title(
        "Data & Research Limitations"
    )

    st.subheader(
        "Dataset Overview"
    )

    data_info = pd.DataFrame({
        "Item": [
            "Market",
            "Universe",
            "Data start",
            "Data end",
            "Trading sessions",
            "Stock columns",
            "Stock transaction cost",
            "Cash return assumption"
        ],
        "Value": [
            "Indian Equity Market",
            "Historical Nifty 500",
            "January 2016",
            "June 28, 2024",
            "2,100",
            "987",
            "0.20% per side",
            "6% annually"
        ]
    })

    st.dataframe(
        data_info,
        hide_index=True,
        width="stretch"
    )

    st.divider()

    st.subheader(
        "Important Limitations"
    )

    limitations = [
        "The available dataset ends on June 28, 2024.",
        "The out-of-sample period is relatively short.",
        "The 5-day schedule was selected after reviewing full-period results.",
        "The Nifty 500 benchmark uses a price index, not a total-return index.",
        "Actual execution may differ from assumed next-session open prices.",
        "Transaction costs may not capture every market impact or slippage effect.",
        "The strategy has experienced substantial historical drawdowns.",
        "Historical performance does not guarantee future performance."
    ]

    for item in limitations:

        st.markdown(
            f"- {item}"
        )

    st.divider()

    st.subheader(
        "Research Downloads"
    )

    st.download_button(
        "Download OOS Comparison CSV",
        data=oos.to_csv(index=False).encode("utf-8"),
        file_name="oos_strategy_comparison.csv",
        mime="text/csv"
    )

    st.download_button(
        "Download Transaction Cost CSV",
        data=costs.to_csv(index=False).encode("utf-8"),
        file_name="transaction_cost_analysis.csv",
        mime="text/csv"
    )

    st.download_button(
        "Download Full-Period Comparison CSV",
        data=full_period.to_csv(index=False).encode("utf-8"),
        file_name="full_period_comparison.csv",
        mime="text/csv"
    )

    if equity_data is not None:

        st.download_button(
            "Download Complete Equity Dataset",
            data=equity_data.to_csv().encode("utf-8"),
            file_name="complete_backtest_equity.csv",
            mime="text/csv"
        )

    st.divider()

    st.markdown("""
    **Research disclaimer**

    This dashboard is an educational quantitative research prototype.
    It does not provide investment advice, live market signals or
    guaranteed returns. All displayed performance figures are
    historical backtest observations.
    """)


# =========================================================
# 10. FOOTER
# =========================================================

st.divider()

st.markdown(
    """
    <div class="quant-footer">
        NSE Quantitative Research Dashboard |
        H TO H Partners LLP Challenge | Track A |
        Historical Research Prototype
    </div>
    """,
    unsafe_allow_html=True
)
