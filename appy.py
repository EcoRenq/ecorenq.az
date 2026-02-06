import streamlit as st
from streamlit_gsheets import GSheetsConnection
import pandas as pd

# 🌿 Sayt Dizaynı
st.set_page_config(page_title="ecoRenq.az", page_icon="🌳", layout="wide")
st.markdown("""
    <style>
    .stApp {
        background: linear-gradient(rgba(0, 40, 0, 0.8), rgba(0, 40, 0, 0.8)), 
        url("https://images.unsplash.com/photo-1542601906990-b4d3fb778b09?q=80&w=2026&auto=format&fit=crop");
        background-size: cover; color: white;
    }
    .stButton>button { background-color: #2e7d32 !important; color: white !important; border-radius: 20px; }
    </style>
    """, unsafe_allow_html=True)

# 📊 Google Sheets Bağlantısı
conn = st.connection("gsheets", type=GSheetsConnection)

# --- ANA SƏHİFƏ ---
st.markdown("<h1 style='text-align: center; color: #4CAF50;'>🌿 ecoRenq.az</h1>", unsafe_allow_html=True)
st.markdown("<h3 style='text-align: center;'>Təbiəti qoru, dünyanı rənglə! Sən də bizlərə qoşul!</h3>", unsafe_allow_html=True)

with st.container():
    col1, col2 = st.columns(2)
    ad = col1.text_input("Adınız")
    soyad = col1.text_input("Soyadınız")
    yas = col2.number_input("Yaşınız", 5, 100, 20)
    email = col2.text_input("Email")

    st.write("---")
    st.subheader("📤 Materialları Yükləyin (1 Şəkil + 1 Video + 1 Şəkil)")
    c1, c2, c3 = st.columns(3)
    f1 = c1.file_uploader("📸 Şəkil 1", type=['jpg', 'png'])
    v1 = c2.file_uploader("🎥 Video Hesabat", type=['mp4'])
    f2 = c3.file_uploader("📸 Şəkil 2", type=['jpg', 'png'])

    if st.button("HƏRƏKƏTƏ KEÇ 🚀"):
        if ad and (f1 or v1 or f2):
            # Məlumatları oxu və Google Sheets-ə yeni sətir əlavə et
            df = conn.read()
            new_data = pd.DataFrame([{
                "Tarix": pd.Timestamp.now().strftime("%d/%m/%Y %H:%M"),
                "Ad": ad, "Soyad": soyad, "Yaşı": yas, "Xal": 0
            }])
            updated_df = pd.concat([df, new_data], ignore_index=True)
            conn.update(data=updated_df)
            st.success(f"Təbriklər {ad}! Məlumatların mərkəzi bazaya uğurla yazıldı.")
            st.balloons()

# --- ADMİN PANELİ ---
st.sidebar.markdown("## 🔐 Admin Girişi")
admin_pass = st.sidebar.text_input("Şifrə", type="password")

if admin_pass == "eco2026":
    st.header("📋 Gələn Eko-Müraciətlər (Canlı)")
    data = conn.read()
    st.dataframe(data, use_container_width=True)
    
    if not data.empty:
        user_list = data['Ad'] + " " + data['Soyad']
        secim = st.selectbox("Xal vermək üçün iştirakçını seçin:", user_list)
        xal = st.select_slider(f"{secim} üçün 1000 ballıq skala:", options=range(0, 1001))
        if st.button("Xalı Təsdiqlə"):
            st.toast(f"{secim} üçün {xal} xal verildi!")

# Footer
st.divider()
st.markdown("📞 [WhatsApp](https://wa.me/994998595659) | 📸 [Instagram](https://www.instagram.com/ecorenq.az?igsh=Y2RnMGVjNXZiMTFl/)")
