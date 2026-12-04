import streamlit as st
from engine import answer
from llm import generate
st.set_page_config(page_title='Groww MF Assistant',page_icon='🌱')
st.markdown('<h1 style="color:#00a884">Groww MF Assistant</h1>',unsafe_allow_html=True)
st.caption('Independent educational prototype • Not affiliated with Groww')
st.write('Welcome! Ask factual questions about three HDFC mutual fund schemes.')
st.info('Facts-only. No investment advice. Do not enter PAN, Aadhaar, OTP, email, phone or account details.')
examples=['What is the ELSS lock-in period?','Minimum SIP for HDFC Flexi Cap Fund?','Exit load for HDFC Large Cap Fund?']
choice=st.selectbox('Try an example', ['']+examples)
q=st.text_input('Ask a question',max_chars=300)
if st.button('Get answer',type='primary'):
 if q or choice:
  msg,url,date=generate(q or choice,answer(q or choice))
  st.write(msg);st.markdown(f'[Official source]({url})');st.caption('Last updated from sources: '+date)
 else:st.warning('Enter a question.')
