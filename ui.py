import streamlit as st

def render_header():
    st.markdown(
        """
    <div style='background: linear-gradient(90deg, blue 0%, #8b5cf6 100%); 
                padding: 2rem; border-radius: 0.5rem; margin-bottom: 2rem;'>
        <h1 style='color: white; margin: 0;'>Prediksi Kesehatan Mental Mahasiswa</h1>
        <p style='color: #e0e7ff; margin: 0.5rem 0 0 0;'>
            Sistem Deteksi Tingkat Stress, Anxiety, dan Depression
        </p>
    </div>
    """,
        unsafe_allow_html=True,
    )


def render_info_banner():
    st.markdown(
        """
        <div class='info-box'>
            <strong>ℹ️ Informasi Penting</strong><br>
            Jawab semua pertanyaan dengan jujur sesuai pengalaman Anda dalam satu semester terakhir. 
            Hasil prediksi bersifat indikatif dan bukan diagnosis medis.
        </div>
    """,
        unsafe_allow_html=True,
    )

def render_footer():
    st.markdown("<br><br>", unsafe_allow_html=True)
    st.markdown("---")
    st.markdown(
        """
        <div style='text-align: center; color: #6b7280; font-size: 0.875rem;'>
            <p>© 2025 Sistem Prediksi Kesehatan Mental Mahasiswa</p>
            <p>Jika Anda membutuhkan bantuan profesional, hubungi konselor atau psikolog kampus</p>
        </div>
    """,
        unsafe_allow_html=True,
    )
