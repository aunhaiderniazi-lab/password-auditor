"""Password Strength Auditor - Streamlit UI.
Author: Aun Haider Niazi (FUSST)
Run: streamlit run app.py
"""

import streamlit as st

from strength import analyze

# Dark theme styling.
st.markdown(
    """
    <style>
    .stApp {
        background-color: #0e1117;
        color: #fafafa;
    }
    .stTextInput > div > div > input {
        background-color: #1a1d24;
        color: #fafafa;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.title("Password Strength Auditor")

# Password input with show/hide toggle.
show = st.checkbox("Show password")
password = st.text_input("Enter password", type="text" if show else "password")

if password:
    result = analyze(password)

    # Colored progress bar based on score.
    score = result["score"]
    colors = ["#ff4b4b", "#ff8c42", "#ffc107", "#4caf50", "#00c853"]
    progress = (score + 1) / 5.0
    st.progress(progress)
    st.markdown(
        f"<span style='color:{colors[score]}; font-weight:bold;'>"
        f"{result['label']} (score {score}/4)</span>",
        unsafe_allow_html=True,
    )

    st.write(f"**Entropy:** {result['entropy_bits']:.2f} bits")
    st.write(f"**Length:** {result['length']}")

    st.subheader("Suggestions")
    for s in result["suggestions"]:
        st.write(f"- {s}")
else:
    st.info("Enter a password to analyze.")

st.markdown("---")
st.caption("Built by Aun Haider Niazi")
