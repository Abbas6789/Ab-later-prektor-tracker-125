import streamlit as st
import pandas as pd
import numpy as np
import os
from datetime import datetime

# --- سیٹنگز ---
st.set_page_config(page_title="VIP X-TRACKER", layout="centered")

DB_FILE = "aviator_history.csv"

def save_val(val):
    df_new = pd.DataFrame([{"Time": datetime.now().strftime("%H:%M:%S"), "X": float(val)}])
    if not os.path.isfile(DB_FILE):
        df_new.to_csv(DB_FILE, index=False)
    else:
        df_new.to_csv(DB_FILE, mode='a', header=False, index=False)

def get_data():
    if os.path.exists(DB_FILE):
        return pd.read_csv(DB_FILE)
    return pd.DataFrame(columns=["Time", "X"])

# --- خوبصورت ڈیزائن ---
st.markdown("""
    <style>
    .stButton>button { width: 100%; height: 60px; border-radius: 12px; font-weight: bold; font-size: 20px; }
    .blue-btn button { background: #1e90ff !important; color: white !important; }
    .purple-btn button { background: #a020f0 !important; color: white !important; }
    .pink-btn button { background: #ff1493 !important; color: white !important; }
    .result-box { background: #111; padding: 15px; border-radius: 15px; text-align: center; border: 1px solid #00FF00; margin-bottom: 20px; }
    </style>
    """, unsafe_allow_html=True)

st.title("🛰️ VIP X-PILOT")

# ڈیٹا لوڈ کریں
df = get_data()

# --- رزلٹ ڈسپلے ---
if not df.empty:
    last_x = df.iloc[-1]['X']
    st.markdown(f"""
    <div class="result-box">
        <p style="color: gray; margin: 0;">آخری جہاز اڑا:</p>
        <h1 style="color: #00FF00; font-size: 50px; margin: 0;">{last_x}x</h1>
    </div>
    """, unsafe_allow_html=True)

# --- ان پٹ بٹنز ---
st.write("🏁 **کتنے 'x' پر جہاز اڑا؟ یہاں کلک کریں:**")
c1, c2, c3 = st.columns(3)
with c1:
    st.markdown('<div class="blue-btn">', unsafe_allow_html=True)
    if st.button("🔵 1.5x"): save_val(1.5); st.rerun()
    st.markdown('</div>', unsafe_allow_html=True)
with c2:
    st.markdown('<div class="purple-btn">', unsafe_allow_html=True)
    if st.button("🟣 5.0x"): save_val(5.0); st.rerun()
    st.markdown('</div>', unsafe_allow_html=True)
with c3:
    st.markdown('<div class="pink-btn">', unsafe_allow_html=True)
    if st.button("💗 15x"): save_val(15.0); st.rerun()
    st.markdown('</div>', unsafe_allow_html=True)

exact_x = st.number_input("یا درست نمبر (Multiplier) یہاں لکھیں:", min_value=1.0, step=0.1)
if st.button("ریکارڈ کریں"):
    save_val(exact_x)
    st.rerun()

# --- گراف اور ہسٹری ---
if not df.empty:
    st.write("📈 **پچھلی باریوں کا گراف (Trends):**")
    # گراف میں 'X' کی ویلیوز دکھانا
    st.line_chart(df.tail(12).set_index('Time')['X'])
    
    with st.expander("📁 مکمل ہسٹری دیکھیں"):
        st.table(df.tail(10))
    
    if st.button("🗑️ ڈیٹا صاف کریں"):
        if os.path.exists(DB_FILE): os.remove(DB_FILE)
        st.rerun()
                            
