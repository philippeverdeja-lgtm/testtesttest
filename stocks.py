
#import different modules #neeeewwww neewwww
import yfinance as yf
import streamlit as st
import pandas as pd

st.set_page_config(page_title="Stock Comparator", layout="wide")

#Title
st.title ("Stock Comparator")
st.header('Enter ticker symbol !')
st.subheader('This is a modification')

#simple dropdown in 4 columns

col1, col2, col3, col4 = st.columns(4)

with col1:
    simple_dropdown1 = st.selectbox ('Company 1',('select', 'aapl', 'truc3'))
    st.subheader (simple_dropdown1)
    ticker1 = simple_dropdown1

with col2:
    simple_dropdown2 = st.selectbox ('Company 2', ('select','Truc b', 'Truc c'))
    st.subheader(simple_dropdown2)
    ticker2 = simple_dropdown2
    
#searchboxes for ticker are easier

with col3:
    searchbox3 = st.text_input ('Company 3 - Ticker')
    st.subheader(searchbox3)
    ticker3 = searchbox3


with col4:
    searchbox4 = st.text_input('Company 4 - Ticker')
    st.subheader(searchbox4)
    ticker4 = searchbox4
