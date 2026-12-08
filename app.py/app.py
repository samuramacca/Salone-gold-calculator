import streamlit as st
import datetime
st.set_page_config(page_title="Salone Gold Calculator", page_icon="💰")
st.title("💰 Salone Gold Calculator")
st.write("For Gold Traders in Freetown, Kono, Makeni")
st.write("Know the TRUE price before you sell. Don't get cheated.")
st.subheader("1. Today's Gold Price")
gold_price_per_oz_usd = st.number_input("Gold Price per Ounce in USD", value=2650.0, step=10.0)
usd_to_le = st.number_input("1 USD = How many Leones?", value=23000, step=100)
st.subheader("2. Your Gold")
weight_grams = st.number_input("Weight in Grams", value=10.0, step=0.1)
karat = st.selectbox("Karat", [24, 22, 21, 18, 14, 10])
purity_map = {24: 0.999, 22: 0.916, 21: 0.875, 18: 0.750, 14: 0.583, 10: 0.416}
purity = purity_map[karat]
price_per_gram_usd = gold_price_per_oz_usd / 31.1035
pure_gold_grams = weight_grams * purity
true_value_usd = pure_gold_grams * price_per_gram_usd
true_value_le = true_value_usd * usd_to_le
st.divider()
st.subheader("3. TRUE VALUE")
col1, col2 = st.columns(2)
col1.metric("In USD", f"${true_value_usd:,.2f}")
col2.metric("In Leones", f"Le {true_value_le:,.0f}")
st.subheader("4. Check If Trader Is Cheating You")
trader_offer = st.number_input("How much did trader offer you? (In Leones)", value=0)
if trader_offer > 0:
    difference = true_value_le - trader_offer
    percent_loss = (difference / true_value_le) * 100 if true_value_le > 0 else 0
    if difference <= 0:
        st.success(f"✅ GOOD DEAL! Trader offered MORE by Le {abs(difference):,.0f}")
    elif percent_loss < 5:
        st.warning(f"⚠️ FAIR DEAL. You lose Le {difference:,.0f} ({percent_loss:.1f}%)")
    elif percent_loss < 15:
        st.error(f"🛑 BAD DEAL. You lose Le {difference:,.0f} ({percent_loss:.1f}%) - Negotiate!")
    else:
        st.error(f"🚨 CHEATING! You lose Le {difference:,.0f} ({percent_loss:.1f}%) - DO NOT SELL!")
st.divider()
st.caption(f"Calculated on {datetime.date.today()} | Made by Samura Macca")
st.caption("WhatsApp: 23272404608")
