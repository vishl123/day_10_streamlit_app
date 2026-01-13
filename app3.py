import streamlit as st
st.title("make a simple calculatior app")

num1 = st.number_input("Enter first number")
num2 = st.number_input("Enter second number")
operation = st.selectbox("choose operation" , ["add" , "subtract" , "multiply" , "divide"])

if st.button("calculate"):
    if operation == "add":
        result = num1 + num2
    elif operation == "subtract":
        result = num1 + num2
    elif operation == "multiply":
        result = num1 + num2
    elif operation == "divide":
        result = num1 + num2
    