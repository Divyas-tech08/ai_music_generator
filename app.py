import streamlit as st
from music_generator import generate_music

st.set_page_config(
    page_title="AI Mood Music Generator",
    page_icon="🎵"
)

st.title("🎵 AI Mood Music Generator")

st.write(
    "Generate AI-created mood music."
)

mood = st.selectbox(
    "Choose Mood",
    ["Happy", "Sad", "Relax", "Energetic"]
)

if st.button("Generate Music"):

    with st.spinner("Generating Music..."):

        music_file = generate_music(mood)

    st.success("Music Generated Successfully!")

    # Play MIDI directly
    audio_bytes = open(music_file, "rb").read()

    st.download_button(
        label="Play / Download Music",
        data=audio_bytes,
        file_name=f"{mood}.mid",
        mime="audio/midi"
    )

    st.info(
        "Click the download button and open the MIDI file to hear music."
    )