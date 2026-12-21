import streamlit as st
import json
import urllib.request
import urllib.error

st.set_page_config(
    page_title="Personal AI Voice Builder",
    page_icon="🎙️"
)

st.title("🎙️ Personal AI Voice Builder")
st.write("Create speech using your own voice.")

text_input = st.text_area(
    "Enter the text you want your voice to speak:"
)

if st.button("Generate Voice"):
    if not text_input.strip():
        st.warning("Please enter some text first.")

    else:
        try:
            api_key = st.secrets["CAMB_API_KEY"]
            voice_id = int(st.secrets["CAMB_VOICE_ID"])

            payload = {
                "text": text_input,
                "voice_id": voice_id,
                "language": "en-us",
                "speech_model": "mars-8.1-flash-beta",
                "output_configuration": {
                    "format": "wav"
                }
            }

            request = urllib.request.Request(
                "https://client.camb.ai/apis/tts-stream",
                data=json.dumps(payload).encode("utf-8"),
                headers={
                    "x-api-key": api_key,
                    "Content-Type": "application/json"
                },
                method="POST"
            )

            with st.spinner("Creating your speech..."):
                with urllib.request.urlopen(request, timeout=120) as response:
                    audio = response.read()

            st.success("Your speech is ready!")
            st.audio(audio, format="audio/wav")

        except urllib.error.HTTPError as error:
            st.error(
                f"CAMB.AI returned an error ({error.code}). "
                "Please check your voice settings and API access."
            )

        except Exception as error:
            st.error(f"Something went wrong: {error}")
