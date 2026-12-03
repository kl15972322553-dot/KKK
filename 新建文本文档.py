import numpy as np
import pandas as pd
import streamlit as st

st.set_page_config(page_title="销售数据小看板", layout="wide")
st.title("销售数据小看板")

# 侧边栏控件
region = st.sidebar.selectbox("选择地区", ["全部", "华东", "华南", "华北"])
days = st.sidebar.slider("统计天数", min_value=7, max_value=60, value=30)

# 模拟数据
rng = np.random.default_rng(42)
df = pd.DataFrame({
    "日期": pd.date_range("2026-10-01", periods=days),
    "地区": rng.choice(["华东", "华南", "华北"], size=days),
    "销售额": rng.integers(500, 3000, size=days),
})

if region != "全部":
    df = df[df["地区"] == region]

# 指标卡片
col1, col2 = st.columns(2)
col1.metric("总销售额", f"¥{df['销售额'].sum():,}")
col2.metric("日均销售额", f"¥{df['销售额'].mean():.0f}")

# 图表与明细表
st.line_chart(df.set_index("日期")["销售额"])
with st.expander("查看原始数据"):
    st.dataframe(df, use_container_width=True)