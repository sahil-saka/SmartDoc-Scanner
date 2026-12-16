import os
import streamlit as st
from database import init_db, register, login, save_history, get_history, delete_history
from document import read_document
from classifier import classify_document, extract_keywords
from summarizer import local_summary, gemini_summary

st.set_page_config(page_title='SmartDoc')
init_db()
st.title('SmartDoc Scanner & Summarizer')

def sign_in_page():
    st.write('Extract text, classify documents and generate summaries.')
    login_tab, register_tab = st.tabs(['Login', 'Register'])
    with login_tab:
        with st.form('login_form'):
            email = st.text_input('Email')
            password = st.text_input('Password', type='password')
            if st.form_submit_button('Login'):
                user = login(email, password)
                if user:
                    st.session_state.user = user
                    st.rerun()
                else:
                    st.error('Invalid email or password.')
    with register_tab:
        with st.form('register_form'):
            name = st.text_input('Name')
            email = st.text_input('Email')
            password = st.text_input('Password (at least 8 characters)', type='password')
            if st.form_submit_button('Register'):
                try:
                    register(name, email, password)
                    st.success('Account created. You can now log in.')
                except ValueError as error:
                    st.error(str(error))
    st.divider()
    if st.button('Continue as Guest'):
        st.session_state.user = {'id': None, 'name': 'Guest'}
        st.rerun()


def history_page(user):
    st.header('My History')
    records = get_history(user['id'])
    if not records:
        st.info('No saved summaries yet.')
    for record in records:
        with st.expander(f"{record['filename']} — {record['created_at']} UTC"):
            st.write('Category:', record['category'])
            st.write('Keywords:', record['keywords'])
            st.write('Summary method:', record['method'])
            st.markdown(record['summary'])
            st.download_button('Download summary', record['summary'],
                               file_name='summary.txt', key=f"download_{record['id']}")
            if st.button('Delete', key=f"delete_{record['id']}"):
                delete_history(user['id'], record['id'])
                st.rerun()


def scanner_page(user):
    st.header('Scan Document')
    source = st.radio('Input type', ['Upload document', 'Paste text'])
    if source == 'Upload document':
        uploaded = st.file_uploader('Choose a file', type=['pdf', 'jpg', 'jpeg', 'png', 'txt'])
    else:
        pasted = st.text_area('Enter text', height=200)

    key = os.getenv('GEMINI_API_KEY', '')
    mode = st.radio('Summary method', ['Gemini AI', 'Offline summary'], index=0 if key else 1)
    if mode == 'Gemini AI':
        st.caption('Document text is sent to Google Gemini. Do not upload confidential documents.')
    if user['id'] is None:
        st.caption('Guest mode: summaries are not saved.')
    else:
        st.caption('Completed summaries are saved to your history.')

    if st.button('Process document'):
        st.session_state.pop('result', None)
        progress = st.empty()
        try:
            with st.spinner('Processing document...'):
                if source == 'Upload document':
                    if uploaded is None:
                        st.warning('Please upload a document.')
                        st.stop()
                    filename = uploaded.name
                    text, method = read_document(filename, uploaded.getvalue(), progress.info)
                else:
                    filename = 'Pasted text'
                    text, method = pasted, 'Pasted text'
                if not text.strip():
                    st.warning('No readable text found.')
                    st.stop()
                progress.info('Classifying document and extracting keywords...')
                category = classify_document(text)
                keywords = extract_keywords(text)
                progress.info('Generating summary...')
                if mode == 'Gemini AI':
                    if not key:
                        st.warning('Gemini API key is not configured.')
                        st.stop()
                    summary = gemini_summary(text, key, os.getenv('GEMINI_MODEL', 'gemini-3.5-flash-lite'))
                else:
                    summary = local_summary(text)
                if user['id'] is not None:
                    save_history(user['id'], filename, category, keywords, summary, mode)
                st.session_state.result = (text, method, category, keywords, summary)
        except Exception as error:
            st.error(str(error))
        finally:
            progress.empty()

    if 'result' in st.session_state:
        text, method, category, keywords, summary = st.session_state.result
        st.subheader('Document details')
        st.write('Extraction method:', method)
        st.write('Predicted category:', category)
        st.write('Keywords:', ', '.join(keywords))
        st.subheader('Summary')
        st.markdown(summary)
        with st.expander('Extracted text'):
            st.text(text)
        st.download_button('Download summary', summary, file_name='summary.txt')


if 'user' not in st.session_state:
    sign_in_page()
else:
    user = st.session_state.user
    with st.sidebar:
        st.write('Welcome, ' + user['name'])
        options = ['Scan Document', 'My History'] if user['id'] is not None else ['Scan Document']
        page = st.radio('Navigation', options)
        if st.button('Logout' if user['id'] is not None else 'Exit Guest Mode'):
            st.session_state.clear()
            st.rerun()
    if page == 'My History':
        history_page(user)
    else:
        scanner_page(user)
