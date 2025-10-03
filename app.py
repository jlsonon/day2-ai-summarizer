import streamlit as st
from transformers import pipeline
from PyPDF2 import PdfReader

st.set_page_config(page_title="AI PDF & Text Summarizer", layout="wide")

st.title("AI PDF & Text Summarizer")
st.write("Upload a PDF or enter text to generate a concise summary using BART.")

summarizer = pipeline("summarization", model="facebook/bart-large-cnn")

# Sidebar navigation
mode = st.sidebar.selectbox("Choose Input Type:", ["Text", "PDF"])

if mode == "Text":
    text_input = st.text_area("Enter your text here:", height=300)
    if st.button("Generate Summary"):
        if text_input.strip() == "":
            st.warning("Please enter some text to summarize.")
        else:
            summary = summarizer(text_input, max_length=130, min_length=30, do_sample=False)
            st.success("Summary Generated!")
            st.write(summary[0]['summary_text'])

else:
    uploaded_file = st.file_uploader("Upload a PDF file:", type="pdf")
    if uploaded_file is not None:
        pdf = PdfReader(uploaded_file)
        full_text = ""
        for page in pdf.pages:
            full_text += page.extract_text() + " "
        if st.button("Generate PDF Summary"):
            summary = summarizer(full_text, max_length=130, min_length=30, do_sample=False)
            st.success("Summary Generated!")
            st.write(summary[0]['summary_text'])
