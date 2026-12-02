import streamlit as st
import pandas as pd

st.title("Penjualan Kantin Bu Victoria")
st.subheader("Data-data penjualan")

st.markdown("""
<style>
.stApp {
    background-image:linear-gradient(rgba(255,255,255,0.7), rgba(255,255,255,0.7)),
            url("https://images.pexels.com/photos/9986228/pexels-photo-9986228.jpeg");
    background-size: cover;}
    </style>
""", unsafe_allow_html=True)

Menu = st.sidebar.selectbox("Menu", ["Makanan", "Minuman", "Total"])

if Menu == "Makanan":
    st.subheader("Makanan")
    tab1, tab2, tab3, tab4, tab5 = st.tabs(["Senin", "Selasa", "Rabu", "Kamis", "Jumat"])
    with tab1:
        st.write("Data penjualan makanan hari Senin")
        File = st.file_uploader("Unggah CSV", type="csv", key="hari senin")
        if File is not None:
            rd = pd.read_csv(File)
            st.dataframe(rd)
    with tab2:
        st.write("Data penjualan makanan hari Selasa")
        File = st.file_uploader("Unggah CSV", type="csv", key="hari selasa")
        if File is not None:
            rd = pd.read_csv(File)
            st.dataframe(rd)
    with tab3:
        st.write("Data penjualan makanan hari Rabu")
        File = st.file_uploader("Unggah CSV", type="csv", key="hari rabu")
        if File is not None:
            rd = pd.read_csv(File)
            st.dataframe(rd)
    with tab4:
        st.write("Data penjualan makanan hari Kamis")
        File = st.file_uploader("Unggah CSV", type="csv", key="hari kamis")
        if File is not None:
            rd = pd.read_csv(File)
            st.dataframe(rd)
    with tab5:
        st.write("Data penjualan makanan hari Jumat")
        File = st.file_uploader("Unggah CSV", type="csv", key="hari jumat")
        if File is not None:
            rd = pd.read_csv(File)
            st.dataframe(rd)

if Menu == "Minuman":
    st.subheader("Minuman")
    tab1, tab2, tab3, tab4, tab5 = st.tabs(["Senin", "Selasa", "Rabu", "Kamis", "Jumat"])
    with tab1:
        st.write("Data penjualan minuman hari Senin")
        File = st.file_uploader("Unggah CSV", type="csv", key="minuman senin")
        if File is not None:
            rd = pd.read_csv(File)
            st.dataframe(rd)
    with tab2:
        st.write("Data penjualan minuman hari Selasa")
        File = st.file_uploader("Unggah CSV", type="csv", key="minuman selasa")
        if File is not None:
            rd = pd.read_csv(File)
            st.dataframe(rd)
    with tab3:
        st.write("Data penjualan minuman hari Rabu")
        File = st.file_uploader("Unggah CSV", type="csv", key="minuman rabu")
        if File is not None:
            rd = pd.read_csv(File)
            st.dataframe(rd)
    with tab4:
        st.write("Data penjualan minuman hari Kamis")
        File = st.file_uploader("Unggah CSV", type="csv", key="minuman kamis")
        if File is not None:
            rd = pd.read_csv(File)
            st.dataframe(rd)
    with tab5:
        st.write("Data penjualan minuman hari Jumat")
        File = st.file_uploader("Unggah CSV", type="csv", key="minuman jumat")
        if File is not None:
            rd = pd.read_csv(File)
            st.dataframe(rd)

if Menu == "Total":
    st.subheader("Total Penjualan")
    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Total Penjualan Makanan")
        Makanan = ["Cireng", "Basreng", "Otak-Otak", "Pempek"]
        Harga = [5000, 3000, 2000, 2500]
        Total_Pendapatan = (
    Makanan[0] * int(Harga[0]) +
    Makanan[1] * int(Harga[1]) +
    Makanan[2] * int(Harga[2]) +
    Makanan[3] * int(Harga[3])
)

        File = st.file_uploader("Unggah CSV", type="csv", key="total penjualan makanan")
        if File is not None:
            rd = pd.read_csv(File)
            st.dataframe(rd)
            st.bar_chart(rd,
                         x="Makanan",
                         y="Jumlah",
                         use_container_width=True)
            st.metric(label="Total Penjualan Makanan", value=rd["Keuntungan"].sum())

    with col2:
        st.subheader("Total Penjualan Minuman")
        File = st.file_uploader("Unggah CSV", type="csv", key="total penjualan minuman")
        if File is not None:
            rd = pd.read_csv(File)
            st.dataframe(rd)
            st.bar_chart(rd,
                         x="Minuman",
                         y="Jumlah",
                         use_container_width=True)
            st.metric(label="Total Penjualan Minuman", value=rd["Keuntungan"].sum())


