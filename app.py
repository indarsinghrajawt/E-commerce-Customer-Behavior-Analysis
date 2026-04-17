import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="E-commerce Customer Behavior Analysis", layout="wide")

# ---------- COMPACT UI ----------
st.markdown(
    "<style>section.main > div {padding-top: 1rem;}</style>",
    unsafe_allow_html=True
)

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

c1.metric("💰 Revenue", f"₹{total}")
c2.metric("📊 Avg Spend", f"₹{avg}")
c3.metric("📦 Orders", orders)

st.markdown("---")

# ================= DASHBOARD GRID =================

# Row 1
col1, col2 = st.columns(2)

with col1:
    fig1 = px.bar(
        df.groupby('Product_Category')['Total_Amount'].sum().reset_index(),
        x='Product_Category',
        y='Total_Amount',
        color='Product_Category',
        height=300
    )
    fig1.update_layout(template="plotly_dark", margin=dict(l=10,r=10,t=30,b=10))
    st.plotly_chart(fig1, use_container_width=True)

with col2:
    fig2 = px.histogram(
        df,
        x='Total_Amount',
        nbins=20,
        height=300
    )
    fig2.update_layout(template="plotly_dark", margin=dict(l=10,r=10,t=30,b=10))
    st.plotly_chart(fig2, use_container_width=True)

# Row 2
col3, col4 = st.columns(2)

with col3:
    fig3 = px.box(
        df,
        x='Product_Category',
        y='Total_Amount',
        color='Product_Category',
        height=300
    )
    fig3.update_layout(template="plotly_dark", margin=dict(l=10,r=10,t=30,b=10))
    st.plotly_chart(fig3, use_container_width=True)

with col4:
    fig4 = px.pie(
        df,
        names='Product_Category',
        values='Total_Amount',
        hole=0.5,
        height=300
    )
    fig4.update_layout(template="plotly_dark", margin=dict(l=10,r=10,t=30,b=10))
    st.plotly_chart(fig4, use_container_width=True)

# ---------- INSIGHTS ----------
st.markdown("---")
st.subheader("📊 Key Insights")

top_cat = df.groupby('Product_Category')['Total_Amount'].sum().idxmax()
highest = df['Total_Amount'].max()
lowest = df['Total_Amount'].min()

st.success(f"👉 Highest revenue category: {top_cat}")
st.info(f"👉 Highest transaction: ₹{highest}")
st.warning(f"👉 Lowest transaction: ₹{lowest}")

# ---------- FOOTER ----------
st.markdown("---")
st.caption("📊 E-commerce Customer Behavior Analysis Project")
