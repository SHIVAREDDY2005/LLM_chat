
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

import os
import streamlit as st
from dotenv import load_dotenv

load_dotenv()

# Check API key
groq_api_key = os.getenv("GROQ_API_KEY")

if not groq_api_key:
    st.error("GROQ_API_KEY not found. Check your .env file.")
    st.stop()

# Prompt template
prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful assistant. Please respond to user queries."),
    ("user", "Question: {question}")
])

st.title("Your Chatbot 🤖")

query = st.text_input("May I help you clear your doubts?")

# LLM
llm = ChatGroq(
    model="groq/openai/gpt-oss-20b",
    api_key=groq_api_key,
    temperature=0.7
)

# Output parser
output_parser = StrOutputParser()

# Chain
chain = prompt | llm | output_parser

# Generate response
if query:
    with st.spinner("Generating response..."):
        try:
            response = chain.invoke({"question": query})
            st.write(response)
        except Exception as e:
            st.error(f"Error: {str(e)}")
