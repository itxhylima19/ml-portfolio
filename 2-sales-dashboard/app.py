"""Sales dashboard using SQL queries.  Run: streamlit run app.py"""
import sqlite3
import pandas as pd
import streamlit as st


def query(sql, params=()):
    with sqlite3.connect("sales.db") as con:
        return pd.read_sql(sql, con, params=params)


st.title("Sales Dashboard")
st.caption("Synthetic practice data, 2025")

cities = query("SELECT DISTINCT city FROM sales ORDER BY city")["city"].tolist()
city = st.selectbox("City", ["All"] + cities)

# '?' is a parameter: the safe way to put a user's choice into SQL
where = "" if city == "All" else "WHERE s.city = ?"
params = () if city == "All" else (city,)
joined = f"FROM sales s JOIN products p ON p.product_id = s.product_id {where}"

totals = query(f"""SELECT COUNT(*) AS orders, SUM(s.quantity) AS units,
                          SUM(s.quantity * p.price) AS revenue {joined}""", params).iloc[0]
a, b, c = st.columns(3)
a.metric("Orders", f"{totals['orders']:,.0f}")
b.metric("Units", f"{totals['units']:,.0f}")
c.metric("Revenue (Rs)", f"{totals['revenue'] / 1e6:,.1f} M")

st.subheader("Monthly revenue")
monthly = query(f"""SELECT substr(s.sale_date, 1, 7) AS month, SUM(s.quantity * p.price) AS revenue
                    {joined} GROUP BY month ORDER BY month""", params)
st.line_chart(monthly, x="month", y="revenue")

st.subheader("Revenue by product")
by_product = query(f"""SELECT p.name AS product, SUM(s.quantity * p.price) AS revenue
                       {joined} GROUP BY p.name ORDER BY revenue DESC""", params)
st.bar_chart(by_product, x="product", y="revenue")

st.subheader("Best product in each category (window function)")
st.dataframe(query(f"""
    WITH t AS (SELECT p.category, p.name, SUM(s.quantity * p.price) AS revenue
               {joined} GROUP BY p.category, p.name),
    r AS (SELECT *, RANK() OVER (PARTITION BY category ORDER BY revenue DESC) AS rnk FROM t)
    SELECT category, name, revenue FROM r WHERE rnk = 1 ORDER BY revenue DESC""", params),
    hide_index=True)
