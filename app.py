#app.py
import streamlit as st
import time 
from utils import predict_mental_health
from halaman.home import render_home
from halaman.dataDiri import render_form_step1
from halaman.stress import render_form_step2
from halaman.anxiety import render_form_step3
from halaman.depression import render_form_step4
from halaman.result import render_results
from ui import render_header, render_info_banner, render_footer

# Konfigurasi halaman
st.set_page_config(
    page_title="Prediksi Kesehatan Mental Mahasiswa",
    page_icon="",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Inisialisasi session state (harus ada, atau aplikasi error)
if 'form_data' not in st.session_state:
    st.session_state.form_data = {
        'usia': "Pilih Rentang Usia",
        'jenis_kelamin': "Jenis Kelamin",
        'tahun_akademik': "Pilih Tahun Akademik",
        'ipk': "Pilih Rentang IPK",
        'beasiswa': "Ya",
        'stress_answers': [None] * 10,
        'anxiety_answers': [None] * 7,
        'depression_answers': [None] * 9
    }
if 'step' not in st.session_state:
    st.session_state.step = 0

def main():
    # Jika step = 0 → tampilkan Home
    if st.session_state.step == 0:
        render_home()
        return

    # Jika step ≥ 1 → tampilkan header & info banner
    render_header()
    render_info_banner()

    if st.session_state.step == 1:
        render_form_step1()
    elif st.session_state.step == 2:
        render_form_step2()
    elif st.session_state.step == 3:
        render_form_step3()
    elif st.session_state.step == 4:
        if render_form_step4():
            with st.spinner('🔄 Memproses prediksi...'):
                time.sleep(1.5)
                try:
                    st.session_state.prediction = predict_mental_health(st.session_state.form_data)
                    st.session_state.step = 5
                    st.rerun()
                except Exception as e:
                    st.error(f"Error: {str(e)}")
    elif st.session_state.step == 5:
        render_results(st.session_state.prediction)

    render_footer()

if __name__ == "__main__":
    main()