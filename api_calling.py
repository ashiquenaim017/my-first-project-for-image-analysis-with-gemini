import os
import streamlit as st
from dotenv import load_dotenv
from google import genai


load_dotenv()
my_api_key=os.getenv("GOOGLE_GEMINI_API")
client = genai.Client(api_key=my_api_key)

def notes_generator(images):
    prompt="""
           summarize the images as notes at most 100 words.Make sure the text as markdown
    """
    
    try:
        response = client.models.generate_content(
        model="gemini-3-flash-preview",
        contents=[images,prompt],
        )
    except Exception as e:
        st.text(e)
    else:
        return response.text
        
    

def quiz_generator(images,selected_difficulty):
    prompt=f"make 3 quizes based on the images.The difficulty level of quixes will be {selected_difficulty}.Make sure the text as markdown.Give correct answer at the last of quiz generation"
    
    try:
        response = client.models.generate_content(
        model="gemini-3-flash-preview",
        contents=[images,prompt],
        )
    except Exception as e:
        st.text(e)
    else:
        return response.text