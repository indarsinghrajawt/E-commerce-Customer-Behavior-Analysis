import streamlit as st
import pandas as pd
import plotly.express as px
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

st.set_page_config(page_title="E-commerce Customer Behavior Analysis", layout="wide")

# ---------- CUSTOM UI ----------
st.markdown("""
<style>
[data-testid="stAppViewContainer"] {
    background: linear-gradient(135deg, #0f172a, #020617);
    color: white;
}

.card {
    background: rgba(255,255,255,0.05);
    padding: 25px;
    border-radius: 20px;
    backdrop-filter: blur(20px);
    box-shadow: 0 0 20px rgba(0,255,255,0.2);
    transition: 0.3s;
}

.card:hover {
    transform: scale(1.05);
}
</style>
""", unsafe_allow_html=True)

# ---------- LOAD DATA ----------
df = pd.read_csv("ecommerce.csv")

st.title("🛒 E-commerce Customer Behavior Analysis Dashboard")

# ---------- SIDEBAR ----------
st.sidebar.header("Filters")

category = st.sidebar.multiselect(
    "Select Category",
    df['Product_Category'].unique(),
    default=df['Product_Category'].unique()
)

df = df[df['Product_Category'].isin(category)]

# ---------- KPI CARDS ----------
total = int(df['Total_Amount'].sum())
avg = int(df['Total_Amount'].mean())
orders = len(df)

c1, c2, c3 = st.columns(3)

c1.markdown(f"<div class='card'><h3>💰 Revenue</h3><h1>₹{total}</h1></div>", unsafe_allow_html=True)
c2.markdown(f"<div class='card'><h3>📊 Avg Spend</h3><h1>₹{avg}</h1></div>", unsafe_allow_html=True)
c3.markdown(f"<div class='card'><h3>📦 Orders</h3><h1>{orders}</h1></div>", unsafe_allow_html=True)

st.markdown("---")

# ---------- NAVIGATION ----------
menu = st.sidebar.radio("Navigation", ["Overview", "Analysis", "Insights"])

# ---------- OVERVIEW ----------
if menu == "Overview":

    st.subheader("📊 Revenue by Category")

    fig1 = px.bar(
        df.groupby('Product_Category')['Total_Amount'].sum().reset_index(),
        x='Product_Category',
        y='Total_Amount',
        color='Product_Category',
        text_auto=True
    )
    fig1.update_layout(template="plotly_dark")
    st.plotly_chart(fig1, use_container_width=True)

    st.subheader("📈 Spending Trend")

    fig2 = px.line(
        df.sort_index(),
        x=df.index,
        y='Total_Amount'
    )
    fig2.update_layout(template="plotly_dark")
    st.plotly_chart(fig2, use_container_width=True)

# ---------- ANALYSIS ----------
elif menu == "Analysis":

    st.subheader("📦 Category vs Spend")

    fig3 = px.box(
        df,
        x='Product_Category',
        y='Total_Amount',
        color='Product_Category'
    )
    fig3.update_layout(template="plotly_dark")
    st.plotly_chart(fig3, use_container_width=True)

    st.subheader("🍩 Category Distribution")

    fig4 = px.pie(
        df,
        names='Product_Category',
        values='Total_Amount',
        hole=0.5
    )
    fig4.update_layout(template="plotly_dark")
    st.plotly_chart(fig4, use_container_width=True)

# ---------- INSIGHTS ----------
elif menu == "Insights":

    st.subheader("🔍 Data Insights")

    top_cat = df.groupby('Product_Category')['Total_Amount'].sum().idxmax()
    highest = df['Total_Amount'].max()
    lowest = df['Total_Amount'].min()

    st.success(f"👉 Highest revenue category: {top_cat}")
    st.info(f"👉 Highest transaction: ₹{highest}")
    st.warning(f"👉 Lowest transaction: ₹{lowest}")

    # Simple clustering (without mentioning AI)
    X = df[['Total_Amount']]
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    kmeans = KMeans(n_clusters=3, random_state=0)
    df['Group'] = kmeans.fit_predict(X_scaled)

    st.subheader("📊 Customer Groups")

    fig5 = px.scatter(
        df,
        x=df.index,
        y='Total_Amount',
        color='Group',
        size='Total_Amount'
    )
    fig5.update_layout(template="plotly_dark")
    st.plotly_chart(fig5, use_container_width=True)

# ---------- FOOTER ----------
st.markdown("---")
st.caption("📊 E-commerce Customer Behavior Analysis Project")