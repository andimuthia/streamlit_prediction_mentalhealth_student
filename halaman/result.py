import streamlit as st
from datetime import datetime
import pandas as pd

def render_results(result):
    st.success(
        "Hasil Prediksi Berhasil - Berikut adalah hasil analisis kesehatan mental Anda"
    )

    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown(
            f"""
            <div class='result-card result-{result['stress_level'].lower().replace(' ', '-')}'>
                <h3>Stress Level</h3>
                <h2>{result['stress_level']}</h2>
                <p>Score: {result['stress_score']:.2f}/1.00</p>
            </div>
        """,
            unsafe_allow_html=True,
        )
    with col2:
        st.markdown(
            f"""
            <div class='result-card result-{result['anxiety_level'].lower().replace(' ', '-')}'>
                <h3>Anxiety Level</h3>
                <h2>{result['anxiety_level']}</h2>
                <p>Score: {result['anxiety_score']:.2f}/1.00</p>
            </div>
        """,
            unsafe_allow_html=True,
        )
    with col3:
        st.markdown(
            f"""
            <div class='result-card result-{result['depression_level'].lower().replace(' ', '-')}'>
                <h3>Depression Level</h3>
                <h2>{result['depression_level']}</h2>
                <p>Score: {result['depression_score']:.2f}/1.00</p>
            </div>
        """,
            unsafe_allow_html=True,
        )

    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("### 📋 Penjelasan Hasil")

    stress_explanations = {
        "Ringan": "Anda menunjukkan kemampuan yang baik dalam mengelola tekanan akademik. Pertahankan rutinitas dan strategi coping yang sudah Anda terapkan.",
        "Sedang": "Anda mengalami tingkat stress sedang. Pertimbangkan untuk mengatur waktu lebih baik, mengambil jeda istirahat reguler, dan berbicara dengan teman atau keluarga.",
        "Berat": "Anda mengalami stress yang cukup tinggi. Penting untuk mengevaluasi beban akademik Anda dan mencari bantuan dari dosen atau konselor.",
    }
    with st.expander("Penjelasan Stress Level", expanded=True):
        st.write(stress_explanations[result["stress_level"]])

    anxiety_explanations = {
        "Minimal": 
            "Anda menunjukkan tingkat kecemasan yang sangat rendah dan masih dalam batas wajar. Pertahankan pola hidup sehat, istirahat cukup, dan kebiasaan positif yang sudah Anda jalani.",

        "Ringan": 
            "Anda mulai merasakan gejala kecemasan ringan. Cobalah teknik relaksasi seperti pernapasan dalam, manajemen waktu yang lebih baik, serta tetap menjaga keseimbangan antara aktivitas dan istirahat.",

        "Sedang": 
            "Gejala kecemasan mulai terasa dan dapat memengaruhi aktivitas harian. Pertimbangkan untuk mengurangi pemicu stres, berbagi cerita dengan orang terpercaya, dan menerapkan teknik coping seperti mindfulness atau olahraga ringan.",

        "Berat": 
            "Tingkat kecemasan yang Anda alami cukup tinggi dan berpotensi mengganggu keseharian. Sangat disarankan untuk mencari dukungan profesional, seperti konselor atau psikolog, agar mendapatkan bantuan yang sesuai."
        }
    with st.expander("Penjelasan Anxiety Level", expanded=True):
        st.write(anxiety_explanations[result["anxiety_level"]])

    depression_explanations = {
        "Minimal": 
            "Saat ini tidak ditemukan indikasi depresi yang signifikan atau hanya terdapat gejala yang sangat ringan. "
            "Tetap jaga kesehatan mental dengan mempertahankan pola hidup seimbang, melakukan aktivitas yang bermakna, "
            "dan menjaga dukungan sosial yang positif.",

        "Ringan": 
            "Anda mengalami gejala depresi ringan. Cobalah meningkatkan aktivitas fisik, menjaga pola tidur, "
            "serta berbicara dengan teman atau keluarga mengenai perasaan Anda.",

        "Sedang": 
            "Gejala depresi mulai cukup terasa dan dapat memengaruhi fungsi sehari-hari. "
            "Pertimbangkan untuk mencari dukungan profesional seperti konselor, "
            "serta kurangi beban yang dirasa terlalu berat.",

        "Sedang–Berat": 
            "Tingkat depresi yang dialami cukup serius. Dukungan profesional sangat dianjurkan "
            "agar Anda tidak menghadapi kondisi ini sendirian dan mendapatkan strategi penanganan yang tepat.",

        "Berat": 
            "Gejala depresi yang Anda alami sangat berat dan berisiko mengganggu kualitas hidup. "
            "Segera cari bantuan dari tenaga kesehatan mental atau layanan konseling "
            "untuk mendapatkan pendampingan intensif."
    }
    with st.expander("Penjelasan Depression Level", expanded=True):
        st.write(depression_explanations[result["depression_level"]])

    st.markdown("### 💡 Rekomendasi Umum")
    st.markdown(
    """
    - Jaga pola tidur yang teratur (7–9 jam per malam)
    - Lakukan aktivitas fisik minimal 30 menit setiap hari
    - Praktikkan teknik manajemen stres seperti meditasi atau journaling
    - Jangan ragu untuk berbicara dengan teman, keluarga, atau profesional
    - Atur prioritas dan buat jadwal yang realistis untuk tugas akademik
    """
    )

    st.markdown("<br>", unsafe_allow_html=True)
    col1, col2, col3 = st.columns([1, 1, 1])
    with col2:
        result_df = pd.DataFrame(
            {
                "Kategori": ["Stress Level", "Anxiety Level", "Depression Level"],
                "Tingkat": [
                    result["stress_level"],
                    result["anxiety_level"],
                    result["depression_level"],
                ],
                # "Score": [
                #     result["stress_score"],
                #     result["anxiety_score"],
                #     result["depression_score"],
                # ],
            }
        )
