import streamlit as st
import edge_tts
import asyncio
st.title("convert text to speech")
text = st.text_area("enter your text")
lang = st.selectbox("select your language",["عربي","English"])
VOICES = {
    "عربي": {
        
        " زارية (امرأة - السعودية)": "ar-SA-ZariyahNeural",
        " جمال (رجل - مصر)":         "ar-EG-ShakirNeural",
        " سلمى (امرأة - مصر)":       "ar-EG-SalmaNeural",
    },
    "English": {
        " غاي (رجل - أمريكا)":       "en-US-GuyNeural",
        " جيني (امرأة - أمريكا)":    "en-US-JennyNeural",
        " رايان (رجل - بريطانيا)":   "en-GB-RyanNeural",
        " ليبرا (امرأة - بريطانيا)": "en-GB-LibbyNeural",
    }
}

voice_label = st.selectbox("Choose the voice", list(VOICES[lang].keys()))
voice_id = VOICES[lang][voice_label]
async def generate_audio(text, voice):
    comminicate = edge_tts.Communicate(text=text, voice=voice)
    audio_chucks = []
    async for chunk in comminicate.stream():
            if chunk["type"] == "audio":
                audio_chucks.append(chunk["data"])
    return b"".join(audio_chucks)
if st.button("convert"):
    if not text:
        st.warning("write your text first")
    else:
        audio_bytes = asyncio.run(generate_audio(text,voice_id))
        st.audio(audio_bytes, format="audio/mp3")