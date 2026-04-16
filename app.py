import streamlit as st
from PIL import Image
from api_calling import notes_generator,quiz_generator
from gtts import gTTS
from io import BytesIO

st.title("Note Summary and Quiz Generator",anchor=False)
st.text("Upload upto 3 images to generate Note summary and Quizzes")
st.divider()

with st.sidebar:
    st.subheader("Controls")
    images=st.file_uploader("Upload the photos of your note",type=["jpg","jpeg","png"],accept_multiple_files=True)
    if images:
        if len(images)<=3:
            cols=st.columns(len(images))
            for i,image in enumerate(images):
                with cols[i]:
                    st.image(image)
        else:
            st.error("Upload at max 3 images")
            
                
    selected_difficulty=st.selectbox("Enter the difficulty of your quiz",["Easy","Medium","Hard"],index=None)
    pressed=st.button("Click to initiate AI",type="primary")
    

if pressed:
    if not images:
            st.error("Please Upload at least 1 image")
    if not selected_difficulty:
            st.error("Please select difficulty level for generating quiz")
    if images and selected_difficulty:
        with st.container(border=True):
            st.subheader("Your Note")
            pil_images=list(map(lambda image:Image.open(image),images))
            with st.spinner("AI is writing notes for you..."):
                 notes=notes_generator(pil_images)
                 st.markdown(notes)
                    
        
            st.subheader("Audio Transcription")
            with st.spinner("AI is trancription audio for you..."):
                notes=notes.replace("#","")
                notes=notes.replace("*","")
                notes=notes.replace("-","")
                tts=gTTS(text=notes,lang='en',slow=False)
                audio_buffer=BytesIO()
                tts.write_to_fp(audio_buffer)
                audio_buffer.seek(0) 
                st.audio(audio_buffer)
        
        with st.container(border=True):
            st.subheader(f"Quiz ({selected_difficulty}) Difficulty")
            st.text("Based on the images provided, here are three quizzes to test your knowledge:")
            with st.spinner("Your quiz is generating..."):
                quizes=quiz_generator(pil_images,selected_difficulty)
                st.markdown(quizes)
                
                   

        
        
        

   