import google.generativeai as genai

genai.configure(api_key = "AIzaSyA5kef3_DJq_22kIH-SVyN_eABXgG6yhDI")

for m in genai.list_models():
    print(m.name)