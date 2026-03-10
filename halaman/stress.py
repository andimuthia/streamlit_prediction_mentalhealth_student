import streamlit as st
import streamlit.components.v1 as components

scroll_to_top = """
<script>
window.scrollTo(0, 0);
</script>
"""

# Jalankan di awal halaman
components.html(scroll_to_top, height=0)

LIKERT_LABELS_STRESS = {
    0: "Tidak pernah",
    1: "Hampir tidak pernah",
    2: "Kadang-kadang",
    3: "Cukup sering",
    4: "Sangat sering",
}

STRESS_QUESTIONS = [
    "Dalam satu semester, seberapa sering Anda merasa kesal karena masalah akademik?",
    "Dalam satu semester, seberapa sering Anda merasa tidak mampu mengendalikan hal-hal penting terkait akademik?",
    "Dalam satu semester, seberapa sering Anda merasa cemas dan stres karena tekanan akademik?",
    "Dalam satu semester, seberapa sering Anda merasa kewalahan dengan tugas atau kegiatan akademik?",
    "Dalam satu semester, seberapa sering Anda merasa percaya diri dalam menghadapi masalah akademik?",
    "Dalam satu semester, seberapa sering Anda merasa bahwa urusan akademik berjalan sesuai dengan harapan Anda?",
    "Dalam satu semester, seberapa sering Anda mampu mengendalikan rasa frustrasi dalam menghadapi masalah akademik?",
    "Dalam satu semester, seberapa sering Anda merasa sangat puas dengan prestasi akademik Anda?",
    "Dalam satu semester, seberapa sering Anda merasa marah karena hasil akademik yang buruk?",
    "Dalam satu semester, seberapa sering Anda merasa kesulitan akademik menumpuk hingga sulit untuk diatasi?",
]

def render_form_step2():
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
        "<div style='background: linear-gradient(90deg, blue 0%, #8b5cf6 100%); color: white; padding: 1rem; border-radius: 0.5rem; margin: 1.5rem 0 1rem 0;'><h3 style='margin:0; color: white;'>Stress Level Assessment</h3></div>",
        unsafe_allow_html=True,
    )

    st.info(
        "Skala: 0 = Tidak Pernah | 1 = Hampir tidak pernah | 2 = Kadang-kadang | 3 = Cukup sering | 4 = Sangat sering"
    )

    stress_answers = st.session_state.form_data["stress_answers"]
    # answered_count = sum(1 for a in stress_answers if a is not None)
    # placeholder = "—"

    # for i, q in enumerate(STRESS_QUESTIONS):
    #     st.markdown(f"**{i+1}. {q}**")
    #     radio_options = [placeholder] + list(LIKERT_LABELS_STRESS.keys())
    #     current_value = (
    #         stress_answers[i] if stress_answers[i] is not None else placeholder
    #     )
    #     index = (
    #         radio_options.index(current_value) if current_value in radio_options else 0
    #     )
    #     answer = st.radio(
    #         " ",
    #         options=radio_options,
    #         key=f"stress_{i}",
    #         horizontal=True,
    #         index=index,
    #         format_func=lambda x: (
    #             x if x == placeholder else f"{x} - {LIKERT_LABELS_STRESS[x]}"
    #         ),
    #     )
    #     stress_answers[i] = None if answer == placeholder else answer
    #     st.markdown("---")
    for i, q in enumerate(STRESS_QUESTIONS):
        st.markdown(f"**{i+1}. {q}**")
        radio_options = list(LIKERT_LABELS_STRESS.keys())
        current_value = (
            stress_answers[i]
        )
        index = (
            radio_options.index(current_value) if current_value in radio_options else 0
        )
        answer = st.radio(
            " ",
            options=radio_options,
            key=f"stress_{i}",
            horizontal=True,
            index=index,
            format_func=lambda x: f"{x} - {LIKERT_LABELS_STRESS[x]}"
        )
        stress_answers[i] =  answer
        st.markdown("---")

    # answered_count = sum(1 for a in stress_answers if a is not None)
    # progress_value = answered_count / len(STRESS_QUESTIONS)
    # st.progress(
    #     progress_value,
    #     text=f"{answered_count}/{len(STRESS_QUESTIONS)} pertanyaan terjawab",
    # )
    # if answered_count == len(STRESS_QUESTIONS):
    #     st.success("Semua pertanyaan stres telah dijawab!")
    # stress_complete = answered_count == len(STRESS_QUESTIONS)

    col_prev, space, col_next = st.columns([1, 6, 1])
    with col_prev:
        if st.button("Kembali", key="back_step2"):
            st.session_state.form_data["stress_answers"] = stress_answers
            st.session_state.step = 1
            st.rerun()
    with col_next:
        # if st.button("Lanjut", disabled=not stress_complete, key="next_step2"):
        if st.button("Lanjut", key="next_step2"):
            st.session_state.form_data["stress_answers"] = stress_answers
            st.session_state.step = 3
            st.rerun()

