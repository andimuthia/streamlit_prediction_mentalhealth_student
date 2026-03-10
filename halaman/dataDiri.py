import streamlit as st

def render_form_step1():
    st.markdown("""
    <style>
    .stButton button {
        background: blue !important;
        color: white !important;
        border-radius: 12px !important;
        padding: 10px 32px !important;
        font-size: 16px !important;
        border: none !important;
        font-weight: 500 !important;
        transition: background 0.3s ease, opacity 0.3s ease !important;
    }
    .stButton button:disabled {
        background: #b3b3b3 !important;
        color: #eeeeee !important;
        cursor: not-allowed !important;
    }
    </style>
    """, unsafe_allow_html=True)

    st.markdown(
        
        "<div style='background: linear-gradient(90deg, blue 0%, #8b5cf6 100%); color: black; padding: 1rem; border-radius: 0.5rem; margin: 1.5rem 0 1rem 0;'><h3 style='margin:0; color: white;'>Data Diri</h3></div>",
        unsafe_allow_html=True,
    )
    col1, col2 = st.columns(2)

    with col1:
        usia = st.selectbox(
            "Usia",
            ["Pilih Rentang Usia", "< 18", "18-22", "23-26", "27-30", "> 30"],
            index=(
                ["Pilih Rentang Usia", "< 18", "18-22", "23-26", "27-30", "> 30"].index(
                    st.session_state.form_data["usia"]
                )
                if st.session_state.form_data["usia"]
                in ["Pilih Rentang Usia", "< 18", "18-22", "23-26", "27-30", "> 30"]
                else 0
            ),
            key="usia",
        )
        jenis_kelamin = st.selectbox(
            "Jenis Kelamin",
            ["Jenis Kelamin", "Laki-laki", "Perempuan", "Lebih suka tidak mengatakan"],
            index=(
                [
                    "Jenis Kelamin",
                    "Laki-laki",
                    "Perempuan",
                    "Lebih suka tidak mengatakan",
                ].index(st.session_state.form_data["jenis_kelamin"])
                if st.session_state.form_data["jenis_kelamin"]
                in [
                    "Jenis Kelamin",
                    "Laki-laki",
                    "Perempuan",
                    "Lebih suka tidak mengatakan",
                ]
                else 0
            ),
            key="jk",
        )
        tahun_akademik = st.selectbox(
            "Tahun Akademik",
            [
                "Pilih Tahun Akademik",
                "Tahun 1",
                "Tahun 2",
                "Tahun 3",
                "Tahun 4",
                "Lainnya",
            ],
            index=(
                [
                    "Pilih Tahun Akademik",
                    "Tahun 1",
                    "Tahun 2",
                    "Tahun 3",
                    "Tahun 4",
                    "Lainnya",
                ].index(st.session_state.form_data["tahun_akademik"])
                if st.session_state.form_data["tahun_akademik"]
                in [
                    "Pilih Tahun Akademik",
                    "Tahun 1",
                    "Tahun 2",
                    "Tahun 3",
                    "Tahun 4",
                    "Lainnya",
                ]
                else 0
            ),
            key="tahun",
        )

    with col2:
        ipk = st.selectbox(
            "IPK Saat Ini",
            [
                "Pilih Rentang IPK",
                "< 2.50",
                "2.50 - 2.99",
                "3.00 - 3.39",
                "3.40 - 3.79",
                "3.80 - 4.00",
                "Lainnya",
            ],
            index=(
                [
                    "Pilih Rentang IPK",
                    "< 2.50",
                    "2.50 - 2.99",
                    "3.00 - 3.39",
                    "3.40 - 3.79",
                    "3.80 - 4.00",
                    "Lainnya",
                ].index(st.session_state.form_data["ipk"])
                if st.session_state.form_data["ipk"]
                in [
                    "Pilih Rentang IPK",
                    "< 2.50",
                    "2.50 - 2.99",
                    "3.00 - 3.39",
                    "3.40 - 3.79",
                    "3.80 - 4.00",
                    "Lainnya",
                ]
                else 0
            ),
            key="ipk",
        )
        beasiswa = st.radio(
            "Apakah Anda menerima beasiswa atau keringanan biaya?",
            ["Ya", "Tidak"],
            index=0 if st.session_state.form_data["beasiswa"] == "Ya" else 1,
            key="beasiswa",
        )

    demografi_complete = (
        usia != "Pilih Rentang Usia"
        and jenis_kelamin != "Jenis Kelamin"
        and tahun_akademik != "Pilih Tahun Akademik"
        and ipk != "Pilih Rentang IPK"
    )

    col_prev, space, col_next = st.columns([1,6,1])
    with col_prev:
        if st.button("Kembali", key="back_step2"):
            st.session_state.form_data.update(
                {
                    "usia": usia,
                    "jenis_kelamin": jenis_kelamin,
                    "tahun_akademik": tahun_akademik,
                    "ipk": ipk,
                    "beasiswa": beasiswa,
                }
            )
            st.session_state.step = 0
            st.rerun()
    with col_next:
        if st.button("Lanjut", disabled=not demografi_complete, key="next_step1"):
            st.session_state.form_data.update(
                {
                    "usia": usia,
                    "jenis_kelamin": jenis_kelamin,
                    "tahun_akademik": tahun_akademik,
                    "ipk": ipk,
                    "beasiswa": beasiswa,
                }
            )
            st.session_state.step = 2
            st.rerun()
