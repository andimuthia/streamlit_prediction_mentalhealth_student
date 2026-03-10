import streamlit as st
import base64

def render_home():
    # Inisialisasi step
    if "step" not in st.session_state:
        st.session_state.step = 0

    # CSS Styling (ditambahkan centering global untuk seluruh konten)
    st.markdown("""
    <style>
        .center-container {
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            text-align: center;
            width: 100%;
        }
        .feature-box {
            display: flex;
            justify-content: center;
            gap: 80px;
            margin-top: 40px;
        }
        .feature-item {
            text-align: center;
        }
        .stButton button {
        background: blue !important;
        color: white !important;
        border-radius: 12px !important;
        padding: 10px 32px !important;
        font-size: 16px !important;
        border: none !important;
        font-weight: 500 !important;
        transition: background 0.3s ease, opacity 0.3s ease !important;
        margin-bottom:25px
        }
        .justified-text {
            font-size: 17px;
            color: gray;
            max-width: 600px;
            margin: auto;
            margin-bottom: 20px;
            text-align: center;  /* Menambahkan ini untuk rata kiri-kanan */
        }
    </style>
    """, unsafe_allow_html=True)
    
    # Fungsi untuk encode gambar ke base64
    def get_image_base64(image_path):
        with open(image_path, "rb") as img_file:
            return base64.b64encode(img_file.read()).decode('utf-8')

    image_base64 = get_image_base64('./ikon/mental-health.png')
    # Tampilkan dalam card dengan HTML
    st.markdown(
    f"""
    <div style="
        width: 100%; 
        display: flex; 
        margin-bottom: 20px;
        justify-content: center; ">
        <div style="
            background-color: blue; 
            padding: 20px; 
            border-radius: 10px; 
            border: 2px solid #ddd; 
            text-align: center;
            display: inline-block;">
            <img 
                src="data:image/png;base64,{image_base64}" 
                alt="Mental Health Icon"
                style="max-width: 100%; height: auto;">
        </div>
    </div>
    """,
    unsafe_allow_html=True
)


    # Judul dan deskripsi (sudah center dengan text-align)
    st.markdown(
        """
        <h5 style= padding-left:590px; margin-bottom:30px;'>Kenali Kondisi Kesehatan Mentalmu, Mulai dari Sekarang</h5>
        <p class="justified-text" style='font-size:17px; color:gray; max-width:600px; margin:auto; margin-bottom:30px; text-align:justify;'>
            Aplikasi ini dirancang untuk membantu mahasiswa melakukan screening awal kesehatan mental secara mandiri dan nyaman. Melalui pengisian kuesioner sederhana, kamu dapat memperoleh gambaran awal terkait tingkat stres, kecemasan, dan depresi yang mungkin sedang kamu alami. Tidak ada penilaian, tidak ada stigma — hanya ruang aman untuk lebih mengenal dirimu sendiri 🤍
        </p>
        """,
        unsafe_allow_html=True
    )

    # Tombol-tombol (sudah di tengah dengan kolom)
    col1, col2, col3 = st.columns([2, 1, 2])
    with col2:
        start = st.button(
            "Mulai Analisis",
            key="start_home",
            use_container_width=True   
        )

    if start:
        st.session_state.step = 1
        st.rerun()

    st.markdown("""
    
    <p style= padding-left:500px; margin-bottom:10px; color:gray;'>💙 Merawat kesehatan mental adalah langkah berani — dan kamu tidak sendirian.</p>
    """, unsafe_allow_html=True)