
import streamlit as st
import pandas as pd

st.title("Dashboard Pertandingan Sepak Bola")

file = st.sidebar.file_uploader(
    "Unggah CSV", type="csv"
)

if file is not None:
    df = pd.read_csv(file)

    tim = st.sidebar.selectbox(
        "Pilih Tim", df["tim"].unique()
    )

    data = df[df["tim"] == tim]

    kol1, kol2 = st.columns(2)

    kol1.metric("Jumlah Pertandingan", len(data))

    menang = len(data[data["hasil"] == "Menang"])
    kol2.metric("Jumlah Menang", menang)

    tab1, tab2 = st.tabs(["Tabel", "Grafik"])

    with tab1:
        st.dataframe(data)

    with tab2:
        st.bar_chart(data, x="lawan", y="skor_tim")

else:
    st.info("Unggah CSV data pertandingan")
