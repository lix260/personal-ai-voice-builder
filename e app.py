import streamlit as st

st.set_page_config(
    page_title="Personal AI Voice Builder",
    page_icon="🎙️"
)

st.title("🎙️ Personal AI Voice Builder")

st.write("Welcome! Create speech using your own voice.")

text_input = st.text_area(
    "Enter the text you want your voice to speak:"
)

if st.button("Generate Voice"):
    if text_input.strip():
        st.info("Your voice generator will be connected here.")
    else:
        st.warning("Please enter some text first.")
