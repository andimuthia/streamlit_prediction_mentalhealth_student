import streamlit as st

LIKERT_LABELS_AD = {
    0: "Tidak sama sekali",
    1: "Beberapa hari",
    2: "Lebih dari setengah waktu dalam satu periode",
    3: "Hampir setiap hari",
}

ANXIETY_QUESTIONS = [
    "Dalam satu semester, seberapa sering Anda merasa gugup, cemas, atau tegang karena tekanan akademik?",
    "Dalam satu semester, seberapa sering Anda tidak bisa berhenti memikirkan urusan akademik Anda?",
    "Dalam satu semester, seberapa sering Anda kesulitan bersantai karena tekanan akademik?",
    "Dalam satu semester, seberapa sering Anda mudah marah atau terganggu karena tekanan akademik?",
    "Dalam satu semester, seberapa sering Anda terlalu khawatir tentang urusan akademik?",
    "Dalam satu semester, seberapa sering Anda merasa gelisah akibat tekanan akademik?",
    "Dalam satu semester, seberapa sering Anda merasa takut, seperti ada sesuatu yang buruk akan terjadi?",
]

def render_form_step3():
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
        "<div style='background: linear-gradient(90deg, blue 0%, #8b5cf6 100%); color: white; padding: 1rem; border-radius: 0.5rem; margin: 1.5rem 0 1rem 0;'><h3 style='margin:0; color: white;'>Anxiety Level Assessment</h3></div>",
        unsafe_allow_html=True,
    )

    st.info(
        "Skala: 0 = Tidak sama sekali | 1 = Beberapa hari | 2 = Lebih dari setengah waktu dalam satu periode | 3 = Hampir setiap hari"
    )

    anxiety_answers = st.session_state.form_data["anxiety_answers"]
    # answered_count = sum(1 for a in anxiety_answers if a is not None)
    # placeholder = "—"

    # for i, q in enumerate(ANXIETY_QUESTIONS):
    #     st.markdown(f"**{i+1}.   {q}**")
    #     radio_options = [placeholder] + list(LIKERT_LABELS_AD.keys())
    #     current_value = (
    #         anxiety_answers[i] if anxiety_answers[i] is not None else placeholder
    #     )
    #     index = (
    #         radio_options.index(current_value) if current_value in radio_options else 0
    #     )
    #     answer = st.radio(
    #         " ",
    #         options=radio_options,
    #         key=f"anxiety_{i}",
    #         horizontal=True,
    #         index=index,
    #         format_func=lambda x: (
    #             x if x == placeholder else f"{x} - {LIKERT_LABELS_AD[x]}"
    #         ),
    #     )
    #     anxiety_answers[i] = None if answer == placeholder else answer
    #     st.markdown("---")
    for i, q in enumerate(ANXIETY_QUESTIONS):
        st.markdown(f"**{i+1}.   {q}**")
        radio_options = list(LIKERT_LABELS_AD.keys())
        current_value = (
            anxiety_answers[i]
        )
        index = (
            radio_options.index(current_value) if current_value in radio_options else 0
        )
        answer = st.radio(
            " ",
            options=radio_options,
            key=f"anxiety_{i}",
            horizontal=True,
            index=index,
            format_func=lambda x: f"{x} - {LIKERT_LABELS_AD[x]}"
        )
        anxiety_answers[i] = answer
        st.markdown("---")

    # answered_count = sum(1 for a in anxiety_answers if a is not None)
    # progress_value = answered_count / len(ANXIETY_QUESTIONS)
    # st.progress(
    #     progress_value,
    #     text=f"{answered_count}/{len(ANXIETY_QUESTIONS)} pertanyaan terjawab",
    # )
    # if answered_count == len(ANXIETY_QUESTIONS):
    #     st.success("Semua pertanyaan anxiety telah dijawab!")
    # anxiety_complete = answered_count == len(ANXIETY_QUESTIONS)

    col_prev, col_gap, col_next = st.columns([1, 6, 1])
    with col_prev:
        if st.button("Kembali", key="back_step3"):
            st.session_state.form_data["anxiety_answers"] = anxiety_answers
            st.session_state.step = 2
            st.rerun()
    with col_next:
        # if st.button("Lanjut", disabled=not anxiety_complete, key="next_step3"):
        if st.button("Lanjut", key="next_step3"):
            st.session_state.form_data["anxiety_answers"] = anxiety_answers
            st.session_state.step = 4
            st.rerun()