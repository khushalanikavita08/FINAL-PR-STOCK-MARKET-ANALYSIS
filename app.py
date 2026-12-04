
import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# ---------------- PAGE CONFIGURATION ----------------

st.set_page_config(
    page_title="Stock Market Analysis Dashboard",
    page_icon="📈",
    layout="wide"
)

sns.set_style("darkgrid")

# ---------------- TITLE ----------------

st.title("📈 Stock Market Analysis Dashboard")
st.markdown("### Reliance Industries (RELIANCE.NS)")
st.write(
    "Stock Market Analysis and Visualization "
    "using Moving Averages, Returns and Volatility."
)

st.divider()

# ---------------- STOCK CONFIGURATION ----------------

TICKER = "RELIANCE.NS"
START_DATE = "2020-01-01"
END_DATE = "2024-12-31"

# ---------------- DATA GENERATION ----------------

np.random.seed(42)

dates = pd.date_range(
    start=START_DATE,
    end=END_DATE,
    freq="B"
)

n = len(dates)

returns_sim = np.random.normal(
    loc=0.0005,
    scale=0.018,
    size=n
)

close = 2200 * np.exp(np.cumsum(returns_sim))

open_price = close * (
    1 + np.random.normal(0, 0.004, n)
)

high = np.maximum(open_price, close) * (
    1 + np.abs(np.random.normal(0, 0.006, n))
)

low = np.minimum(open_price, close) * (
    1 - np.abs(np.random.normal(0, 0.006, n))
)

volume = np.random.randint(
    3_000_000,
    15_000_000,
    n
)

df = pd.DataFrame({
    "Open": open_price.round(2),
    "High": high.round(2),
    "Low": low.round(2),
    "Close": close.round(2),
    "Volume": volume
}, index=dates)

df.dropna(inplace=True)

# ---------------- TECHNICAL INDICATORS ----------------

df["SMA_20"] = df["Close"].rolling(
    window=20
).mean()

df["SMA_50"] = df["Close"].rolling(
    window=50
).mean()

df["EMA_20"] = df["Close"].ewm(
    span=20,
    adjust=False
).mean()

# ---------------- RETURNS AND VOLATILITY ----------------

df["Daily_Return"] = df["Close"].pct_change() * 100

df["Volatility_20"] = df["Daily_Return"].rolling(
    window=20
).std()

annualized_vol = (
    np.std(df["Daily_Return"].dropna()) * np.sqrt(252)
)

# ---------------- SIDEBAR ----------------

st.sidebar.header("Dashboard Information")

st.sidebar.write("**Stock:** RELIANCE.NS")
st.sidebar.write("**Start Date:** 2020-01-01")
st.sidebar.write("**End Date:** 2024-12-31")

st.sidebar.divider()

st.sidebar.info(
    "This dashboard uses simulated stock market data "
    "generated with NumPy, not downloaded historical market prices."
)

# ---------------- KEY METRICS ----------------

st.subheader("📊 Key Performance Indicators")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "Latest Close Price",
        f"₹{df['Close'].iloc[-1]:,.2f}"
    )

with col2:
    st.metric(
        "SMA 20",
        f"₹{df['SMA_20'].iloc[-1]:,.2f}"
    )

with col3:
    st.metric(
        "SMA 50",
        f"₹{df['SMA_50'].iloc[-1]:,.2f}"
    )

with col4:
    st.metric(
        "Annualized Volatility",
        f"{annualized_vol:.2f}%"
    )

st.divider()

# ---------------- STOCK PRICE CHART ----------------

st.subheader("📈 Closing Price with Moving Averages")

fig1, ax1 = plt.subplots(figsize=(14, 6))

ax1.plot(
    df.index,
    df["Close"],
    label="Close Price",
    color="steelblue",
    linewidth=1.2
)

ax1.plot(
    df.index,
    df["SMA_20"],
    label="SMA 20-day",
    color="orange",
    linewidth=1
)

ax1.plot(
    df.index,
    df["SMA_50"],
    label="SMA 50-day",
    color="green",
    linewidth=1
)

ax1.set_title(
    f"{TICKER} - Closing Price with Moving Averages"
)

ax1.set_xlabel("Date")
ax1.set_ylabel("Price (INR)")
ax1.legend()

plt.tight_layout()
st.pyplot(fig1)
plt.close(fig1)

st.divider()

# ---------------- TRADING VOLUME ----------------

st.subheader("📊 Trading Volume Over Time")

fig2, ax2 = plt.subplots(figsize=(14, 4))

ax2.bar(
    df.index,
    df["Volume"],
    color="slategray",
    width=1.0
)

ax2.set_title(
    f"{TICKER} - Trading Volume Over Time"
)

ax2.set_xlabel("Date")
ax2.set_ylabel("Volume")

plt.tight_layout()
st.pyplot(fig2)
plt.close(fig2)

st.divider()

# ---------------- DAILY RETURNS DISTRIBUTION ----------------

st.subheader("📉 Daily Returns Distribution")

fig3, ax3 = plt.subplots(figsize=(8, 5))

sns.histplot(
    df["Daily_Return"].dropna(),
    bins=60,
    kde=True,
    color="purple",
    ax=ax3
)

ax3.set_title(
    f"{TICKER} - Daily Returns Distribution"
)

ax3.set_xlabel("Daily Return (%)")

plt.tight_layout()
st.pyplot(fig3)
plt.close(fig3)

st.divider()

# ---------------- CORRELATION HEATMAP ----------------

st.subheader("🔥 Correlation Heatmap")

corr_cols = [
    "Close",
    "Volume",
    "Daily_Return",
    "SMA_20",
    "SMA_50",
    "Volatility_20"
]

fig4, ax4 = plt.subplots(figsize=(8, 6))

sns.heatmap(
    df[corr_cols].corr(),
    annot=True,
    cmap="coolwarm",
    fmt=".2f",
    ax=ax4
)

ax4.set_title(
    f"{TICKER} - Correlation Heatmap"
)

plt.tight_layout()
st.pyplot(fig4)
plt.close(fig4)

st.divider()

# ---------------- DATA SUMMARY ----------------

st.subheader("📋 Statistical Summary")

st.dataframe(
    df[["Close", "Daily_Return"]].describe(),
    use_container_width=True
)

st.divider()

# ---------------- HISTORICAL DATA ----------------

st.subheader("📑 Historical Stock Data")

if st.checkbox("Show Complete Stock Data"):

    st.dataframe(
        df,
        use_container_width=True
    )

# ---------------- DOWNLOAD DATA ----------------

st.subheader("⬇️ Download Stock Data")

csv = df.to_csv().encode("utf-8")

st.download_button(
    label="Download CSV File",
    data=csv,
    file_name="stock_market_analysis.csv",
    mime="text/csv"
)

# ---------------- FOOTER ----------------

st.divider()

st.markdown(
    "### Stock Market Analysis & Visualization Dashboard"
)

st.caption(
    "Developed using Python, Streamlit, Pandas, "
    "NumPy, Matplotlib and Seaborn."
)
