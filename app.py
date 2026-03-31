import streamlit as st
import pandas as pd

st.set_page_config(page_title="ট্রেডিং মানি ম্যানেজমেন্ট", layout="wide")
st.title("📊 ৩০ দিনের ট্রেডিং জার্নাল ও ক্যালকুলেটর")

st.sidebar.header("⚙️ সেটিংস")
capital = st.sidebar.number_input("মোট মূলধন (টাকা)", value=5000)
risk_per_trade = st.sidebar.number_input("প্রতি ট্রেডে রিস্ক (টাকা)", value=100)

st.subheader("🧮 পজিশন সাইজ ক্যালকুলেটর")
col1, col2, col3 = st.columns(3)
with col1:
    entry = st.number_input("এন্ট্রি প্রাইস", min_value=1.0, value=100.0)
with col2:
    sl = st.number_input("স্টপ লস (SL)", min_value=0.0, value=95.0)
with col3:
    if entry > sl:
        diff = entry - sl
        quantity = risk_per_trade / diff
        st.success(f"শেয়ার কিনবেন: {int(quantity)} টি")
    else:
        st.warning("সঠিক SL দিন")

st.divider()

st.subheader("📝 ডেইলি ট্রেড এন্ট্রি")
if 'trades' not in st.session_state:
    st.session_state.trades = []

with st.form("trade_form"):
    date = st.date_input("তারিখ")
    stock_name = st.text_input("শেয়ার/পেয়ারের নাম")
    outcome = st.selectbox("ফলাফল", ["লাভ (Profit)", "লস (Loss)"])
    amount = st.number_input("কত টাকা লাভ বা লস হলো?", min_value=0.0)
    submit = st.form_submit_button("সেভ করুন")
    if submit:
        val = amount if outcome == "লাভ (Profit)" else -amount
        st.session_state.trades.append({"তারিখ": str(date), "নাম": stock_name, "লাভ/লস": val})
        st.success("সেভ হয়েছে!")

if st.session_state.trades:
    df = pd.DataFrame(st.session_state.trades)
    st.table(df)
    total_pnl = df["লাভ/লস"].sum()
    st.metric("বর্তমান ব্যালেন্স", f"{capital + total_pnl} টাকা", f"{total_pnl} টাকা")
