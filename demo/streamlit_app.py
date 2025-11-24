import streamlit as st
import requests

st.title('RAP Agent — Demo')
query = st.text_input('Enter your task', value='Plan a 1-day science trip in Bangalore')
if st.button('Run Agent'):
    try:
        r = requests.post('http://127.0.0.1:8000/agent', json={'query': query}, timeout=60)
        data = r.json()
        st.subheader('Answer')
        st.write(data.get('answer'))
        st.subheader('Traces')
        for t in data.get('traces', []):
            st.json(t)
    except Exception as e:
        st.error(f'Error calling local agent: {e}')
