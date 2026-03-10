import streamlit as st

LIKERT_LABELS_AD = {
    0: "Tidak sama sekali",
    1: "Beberapa hari",
    2: "Lebih dari setengah waktu dalam satu periode",
    3: "Hampir setiap hari",
}

DEPRESSION_QUESTIONS = [
    "Dalam satu semester, seberapa sering Anda kehilangan minat atau kesenangan dalam melakukan hal-hal yang biasanya Anda nikmati?",
    "Dalam satu semester, seberapa sering Anda merasa sedih, tertekan, atau putus asa?",
    "Dalam satu semester, seberapa sering Anda mengalami kesulitan tidur atau tidur terlalu banyak?",
    "Dalam satu semester, seberapa sering Anda merasa lelah atau kehilangan energi?",
    "Dalam satu semester, seberapa sering Anda mengalami perubahan nafsu makan atau berat badan?",
    "Dalam satu semester, seberapa sering Anda merasa buruk tentang diri sendiri atau merasa gagal?",
    "Dalam satu semester, seberapa sering Anda mengalami kesulitan berkonsentrasi pada hal-hal seperti membaca atau menonton TV?",
    "Dalam satu semester, seberapa sering Anda bergerak atau berbicara sangat lambat, atau sebaliknya, menjadi sangat gelisah?",
    "Dalam satu semester, seberapa sering Anda memiliki pikiran bahwa lebih baik mati atau menyakiti diri sendiri?",
]

def render_form_step4():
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
        "<div style='background: linear-gradient(90deg, blue 0%, #8b5cf6 100%); color: white; padding: 1rem; border-radius: 0.5rem; margin: 1.5rem 0 1rem 0;'><h3 style='margin:0; color: white;'>Depression Level Assessment</h3></div>",
        unsafe_allow_html=True,
    )

    st.info(
        "Skala: 0 = Tidak sama sekali | 1 = Beberapa hari | 2 = Lebih dari setengah waktu dalam satu periode | 3 = Hampir setiap hari"
    )

    depression_answers = st.session_state.form_data["depression_answers"]

    for i, q in enumerate(DEPRESSION_QUESTIONS):
        st.markdown(f"**{i+1}. {q}**")
        radio_options = list(LIKERT_LABELS_AD.keys())
        current_value = depression_answers[i]
        index = (
            radio_options.index(current_value) if current_value in radio_options else 0
        )
        answer = st.radio(
            " ",
            options=radio_options,
            key=f"depression_{i}",
            horizontal=True,
            index=index,
            format_func=lambda x: f"{x} - {LIKERT_LABELS_AD[x]}"
        )
        depression_answers[i] = answer
        st.markdown("---")

    # Check if all questions answered
    all_answered = all(ans is not None for ans in depression_answers)

    col_prev, col_gap, col_next = st.columns([1, 6, 1])
    with col_prev:
        if st.button("Kembali", key="back_step4"):
            st.session_state.form_data["depression_answers"] = depression_answers
            st.session_state.step = 3
            st.rerun()
    with col_next:
        if st.button("Prediksi", disabled=not all_answered, key="submit_step4"):
            st.session_state.form_data["depression_answers"] = depression_answers
            return True  # Signal to trigger prediction
    
    return False