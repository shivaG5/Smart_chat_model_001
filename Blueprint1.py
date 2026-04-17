import streamlit as st
from langchain_google_genai import ChatGoogleGenerativeAI
import os
from dotenv import load_dotenv

load_dotenv()

api_key=os.getenv("GEMINI_API_KEY")

llm=ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0.3
)

st.set_page_config(page_title="AI concept explainer")
st.title("AI concept Explainer")
st.write("Understand concepts using different thinking modes")
mode=st.selectbox(
    "selectmode",
    ["Default","80/20","ReAct"]
)

user_input=st.text_input("Enter the concept: ")

def  get_context(query:str)->str:
    return "This is an test context"

def generate_prompt(mode,user_input):
    if mode=="Default":
        return f"""
    Give:
    1.one-line core answer
    2.5 key points
    3.2-3 applications
    Question:{user_input}
    """
    elif mode=="80/20":
        return f"""
    Explain using 80/20 principle:
    -5-7 important points
    -very simple language
    -1 real life example
    -small comprasion
    
    Topic:{user_input}        
    """
    elif mode=="ReAct":
        return f""" Act as an expert.
    role:Based on the problem
    Task:{user_input}
    Give:
    -Clear explanation
    -step by step reasoning
    -no unecessary details
    """
    
if st.button("Generate"):
    if user_input:
        prompt=generate_prompt(mode,user_input)
        response=llm.invoke(prompt)
        
        st.subheader("Output")
        st.write(response.content)
    else:
        st.warning("Enter something")

question="Explain fine tuning in simple terms"
cntxt=get_context(question)




