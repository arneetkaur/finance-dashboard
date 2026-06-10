import pandas as pd
import matplotlib.pyplot as plt
import streamlit as st

# --- Load Data ---
df = pd.read_csv("transactions.csv")
df["Date"] = pd.to_datetime(df["Date"])
df["Month"] = df["Date"].dt.strftime("%B")

# --- Sidebar ---
st.sidebar.title("🔍 Filters")
categories = ["All"] + list(df["Category"].unique())
selected_category = st.sidebar.selectbox("Select Category", categories)

months = ["All"] + list(df["Month"].unique())
selected_month = st.sidebar.selectbox("Select Month", months)

# --- Filter the data based on selection ---
filtered_df = df.copy()
if selected_category != "All":
    filtered_df = filtered_df[filtered_df["Category"] == selected_category]
if selected_month != "All":
    filtered_df = filtered_df[filtered_df["Month"] == selected_month]

# --- Page Title ---
st.title("💰 Personal Finance Dashboard")
st.write("Track and analyze your spending habits")

# --- Top Stats ---
col1, col2, col3 = st.columns(3)
col1.metric("Total Spent", f"${filtered_df['Amount'].sum():.2f}")
col2.metric("Biggest Category", filtered_df.groupby("Category")["Amount"].sum().idxmax() if not filtered_df.empty else "N/A")
col3.metric("Total Transactions", len(filtered_df))

st.divider()

# --- Spending by Category Chart ---
st.subheader("📊 Spending by Category")
by_category = filtered_df.groupby("Category")["Amount"].sum()
fig1, ax1 = plt.subplots()
by_category.plot(kind="bar", ax=ax1, color="steelblue", edgecolor="black")
ax1.set_xlabel("Category")
ax1.set_ylabel("Amount ($)")
plt.tight_layout()
st.pyplot(fig1)

# --- Spending by Month Chart ---
st.subheader("📅 Spending by Month")
by_month = filtered_df.groupby("Month")["Amount"].sum()
fig2, ax2 = plt.subplots()
by_month.plot(kind="bar", ax=ax2, color="coral", edgecolor="black")
ax2.set_xlabel("Month")
ax2.set_ylabel("Amount ($)")
plt.tight_layout()
st.pyplot(fig2)

# --- Pie Chart ---
st.subheader("🥧 Spending Breakdown")
fig3, ax3 = plt.subplots()
by_category2 = filtered_df.groupby("Category")["Amount"].sum()
ax3.pie(by_category2, labels=by_category2.index, autopct="%1.1f%%", startangle=90)
ax3.axis("equal")
st.pyplot(fig3)

# --- Line Chart ---
st.subheader("📈 Spending Trend Over Time")
by_date = filtered_df.groupby("Date")["Amount"].sum()
fig4, ax4 = plt.subplots()
by_date.plot(kind="line", ax=ax4, color="green", marker="o")
ax4.set_xlabel("Date")
ax4.set_ylabel("Amount ($)")
plt.tight_layout()
st.pyplot(fig4)

# --- Raw Data Table ---
st.subheader("🗂️ All Transactions")
st.dataframe(filtered_df)