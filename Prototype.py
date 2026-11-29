import streamlit as st
from rumusBMI import BMI

st.title("Kalkulator BMI")
st.header("Gunakan ini untuk menghitung BMI")

Nama = st.text_input("Masukkan Nama: ", max_chars=50, required=True)
BB = st.slider(label="Berat badan: kg",
               max_value=300,
               min_value=0,
               value=50)
TB = st.number_input("masukkan tinggi badan dalam meter: ", step=0.05, required=True)

if st.button("Start"):
    Hasil=BMI(BB,TB)
    st.write(f"Halo {Nama} ")
    st.write(f"Hasil BMI kamu adalah {Hasil:2f}")
    st.metric("Hasil BMI", f"{Hasil:.2f}")

    if Hasil >= 25:
        st.write("Anda Obesitas")
    elif Hasil <= 18:
        st.write("Berat badan anda kurang")
    else:
        st.write("Berat badan anda Ideal")