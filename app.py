import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

st.set_page_config(page_title="Afficionado Coffee | Product Analytics", page_icon="☕", layout="wide")
st.title("☕ Afficionado Coffee Roasters")
st.subheader("Product Optimization & Revenue Contribution Analysis")
st.caption("Interactive analysis of the supplied coffee shop transactions dataset.")

@st.cache_data
def load_data():
    path = Path("data/transactions_clean.csv")
    df = pd.read_csv(path, parse_dates=["transaction_date"])
    df["revenue"] = df["transaction_qty"] * df["unit_price"]
    return df

df = load_data()
categories = sorted(df["product_category"].dropna().unique().tolist())
stores = sorted(df["store_location"].dropna().unique().tolist())

with st.sidebar:
    st.header("Filters")
    selected_categories = st.multiselect("Product category", categories, default=categories)
    selected_stores = st.multiselect("Store location", stores, default=stores)
    types = sorted(df[df["product_category"].isin(selected_categories)]["product_type"].dropna().unique().tolist())
    selected_types = st.multiselect("Product type", types, default=types)
    top_n = st.slider("Top N products", min_value=5, max_value=30, value=10, step=1)

filtered = df[
    df["product_category"].isin(selected_categories) &
    df["store_location"].isin(selected_stores) &
    df["product_type"].isin(selected_types)
].copy()

if filtered.empty:
    st.warning("No rows match these filters. Please broaden your selection.")
    st.stop()

revenue = filtered["revenue"].sum()
units = int(filtered["transaction_qty"].sum())
transactions = int(filtered["transaction_id"].nunique())
unique_products = int(filtered["product_id"].nunique())

c1,c2,c3,c4 = st.columns(4)
c1.metric("Revenue", f"${revenue:,.2f}")
c2.metric("Units sold", f"{units:,}")
c3.metric("Transactions", f"{transactions:,}")
c4.metric("Products", f"{unique_products:,}")

product = (filtered.groupby(["product_id","product_category","product_type","product_detail"])
           .agg(units_sold=("transaction_qty","sum"), revenue=("revenue","sum"),
                transactions=("transaction_id","nunique"))
           .reset_index())
product["revenue_share_pct"] = product["revenue"] / revenue * 100
product["volume_rank"] = product["units_sold"].rank(method="min", ascending=False).astype(int)
product["revenue_rank"] = product["revenue"].rank(method="min", ascending=False).astype(int)
category = (filtered.groupby("product_category")
            .agg(units_sold=("transaction_qty","sum"), revenue=("revenue","sum"))
            .reset_index())
category["revenue_share_pct"] = category["revenue"] / revenue * 100

tab1,tab2,tab3,tab4 = st.tabs(["Overview","Product rankings","Category analysis","Product details"])

with tab1:
    left,right = st.columns(2)
    with left:
        st.plotly_chart(px.bar(category.sort_values("revenue",ascending=False), x="product_category", y="revenue",
                               title="Revenue by category", text_auto=".2s"), use_container_width=True)
    with right:
        st.plotly_chart(px.scatter(product, x="units_sold", y="revenue", color="product_category",
                                   hover_name="product_detail", size="revenue",
                                   title="Product popularity vs revenue"), use_container_width=True)
    st.markdown("#### Revenue contribution by category")
    st.dataframe(category.sort_values("revenue",ascending=False).style.format(
        {"revenue":"${:,.2f}","revenue_share_pct":"{:.2f}%","units_sold":"{:,.0f}"}), use_container_width=True)

with tab2:
    a,b = st.columns(2)
    with a:
        st.plotly_chart(px.bar(product.nlargest(top_n,"units_sold").sort_values("units_sold"),
                               x="units_sold", y="product_detail", orientation="h",
                               title=f"Top {top_n} products by units sold"), use_container_width=True)
    with b:
        st.plotly_chart(px.bar(product.nlargest(top_n,"revenue").sort_values("revenue"),
                               x="revenue", y="product_detail", orientation="h",
                               title=f"Top {top_n} products by revenue"), use_container_width=True)
    st.markdown("#### Product ranking table")
    st.dataframe(product.sort_values("revenue",ascending=False), use_container_width=True)

with tab3:
    category = category.sort_values("revenue",ascending=False)
    st.plotly_chart(px.pie(category, names="product_category", values="revenue",
                           title="Category revenue share", hole=.45), use_container_width=True)
    type_perf = (filtered.groupby(["product_category","product_type"])
                 .agg(units_sold=("transaction_qty","sum"), revenue=("revenue","sum"))
                 .reset_index())
    st.plotly_chart(px.bar(type_perf, x="product_type", y="revenue", color="product_category",
                           title="Revenue by product type"), use_container_width=True)
    st.dataframe(type_perf.sort_values("revenue",ascending=False), use_container_width=True)

with tab4:
    product_names = product.sort_values("revenue",ascending=False)["product_detail"].drop_duplicates().tolist()
    selected_product = st.selectbox("Choose a product", product_names)
    row = product[product["product_detail"] == selected_product]
    st.dataframe(row, use_container_width=True)
    st.markdown("#### Store performance for selected product")
    ids = row["product_id"].unique().tolist()
    store_perf = (filtered[filtered["product_id"].isin(ids)].groupby("store_location")
                  .agg(units_sold=("transaction_qty","sum"), revenue=("revenue","sum"))
                  .reset_index())
    st.dataframe(store_perf, use_container_width=True)

st.caption("Revenue is calculated as transaction quantity × unit price. Figures reflect the dataset after selected filters.")
