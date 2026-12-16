import os
import streamlit as st
from document import read_document
from classifier import classify_document, extract_keywords
from summarizer import local_summary, api_summary

st.set_page_config(page_title='SmartDoc')
st.title('SmartDoc Scanner & Summarizer')
st.write('Upload a document to extract text, identify its category and generate a summary.')

source = st.radio('Input type', ['Upload document', 'Paste text'])
if source == 'Upload document':
    uploaded = st.file_uploader('Choose a file', type=['pdf', 'jpg', 'jpeg', 'png', 'txt'])
else:
    pasted = st.text_area('Enter text', height=200)

with st.sidebar:
    st.header('Summary settings')
    mode = st.radio('Method', ['Offline summary', 'AI API'])
    if mode == 'AI API':
        st.caption('Extracted document text will be sent to the API provider.')
        model = st.text_input('Model name', value=os.getenv('SMARTDOC_MODEL', ''))
        key = st.text_input('API key', type='password')
    st.caption('Guest mode • Login and history will be added later.')

if st.button('Process document'):
    st.session_state.pop('result', None)
    try:
        progress = st.empty()
        with st.spinner('Processing document...'):
            if source == 'Upload document':
                if uploaded is None:
                    st.warning('Please upload a document.')
                    st.stop()
                text, method = read_document(uploaded.name, uploaded.getvalue(), progress.info)
            else:
                text, method = pasted, 'Pasted text'
            if not text.strip():
                st.warning('No readable text found.')
                st.stop()
            progress.info('Classifying document and extracting keywords...')
            category = classify_document(text)
            keywords = extract_keywords(text)
            progress.info('Generating summary...')
            if mode == 'AI API':
                if not key or not model:
                    st.warning('Enter the API key and model name.')
                    st.stop()
                summary = api_summary(text, key, os.getenv('SMARTDOC_API_URL', 'https://api.openai.com/v1'), model)
            else:
                summary = local_summary(text)
            st.session_state.result = (text, method, category, keywords, summary)
            progress.empty()
    except Exception as error:
        st.error(str(error))

if 'result' in st.session_state:
    text, method, category, keywords, summary = st.session_state.result
    st.subheader('Document details')
    st.write('Extraction method:', method)
    st.write('Predicted category:', category)
    st.write('Keywords:', ', '.join(keywords))
    st.subheader('Summary')
    st.write(summary)
    with st.expander('Extracted text'):
        st.text(text)
    st.download_button('Download summary', summary, file_name='summary.txt')
