import streamlit as st

from prediction import predict_price


st.title("Ev Fiyat Tahmin Uygulaması")
st.header("Ev Özelliklerini Girin")

rooms = st.slider("Oda Sayısı", 1, 5, 3)

area = st.number_input(
    "Metrekare",
    min_value=50,
    max_value=200,
    value=100
)

age = st.slider("Ev Yaşı (Yıl)", 0, 30, 10)

location = st.selectbox(
    "Lokasyon",
    ["Mahalle_A", "Mahalle_B", "Mahalle_C", "Mahalle_D"]
)

if st.button("Fiyatı Tahmin Et"):

    price = predict_price(rooms, area, age, location)

    st.success(f"Tahmin Edilen Ev Fiyatı: {price:,.2f} TL")