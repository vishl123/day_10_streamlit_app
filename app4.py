import streamlit as st
import google.generativeai as geniai
st.title("welcome to my Streamlit App")

user_input = st.text_input("ASK ME ANYTHING")

geniai.configure(api_key="AIzaSyA5kef3_DJq_22kIH-SVyN_eABXgG6yhDI")
model = geniai.generativemodel("models/gemini-2.5-flash")

if user_input:
    response = model.generate_content(user_input)
    st.write("Generative Text:")
    st.write(response.text)