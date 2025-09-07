
import google.generativeai as genai
import os
import streamlit as st

# Configure the Gemini API with your API key
# You can get your API key from Google AI Studio: https://makersuite.google.com/k/api#create-api-key
genai.configure(api_key=os.environ.get("GEMINI_API_KEY"))

def interpret_dream(dream_description):
    model = genai.GenerativeModel('gemini-2.5-flash')
    prompt = f"Interpret the following dream, providing potential meanings, symbols, and perhaps a short narrative expansion. Dream: {dream_description}"
    response = model.generate_content(prompt)
    return response.text

st.set_page_config(page_title="AI Dream Interpreter", page_icon=":crystal_ball:")

st.title("AI Dream Interpreter :crystal_ball:")
st.markdown("Enter your dream description below and let the AI unravel its mysteries!")

user_dream = st.text_area("Describe your dream here:", height=150)

if st.button("Interpret Dream"):
    if user_dream:
        with st.spinner("Interpreting your dream..."):
            interpretation = interpret_dream(user_dream)
            st.subheader("Dream Interpretation:")
            st.write(interpretation)
    else:
        st.warning("Please enter a dream description to interpret.")
