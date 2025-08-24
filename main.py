import streamlit as st
from scrape import (
    scraper,extract_body_content,cleaned_body_content,split_dom_content
)
from parse import parse_with_ollama
st.title("AI Web Scraper")
url = st.text_input("Enter the URL")

if st.button("Scrape"):
    st.write("Scraping Website") 
    result = scraper(url)
    body_content = extract_body_content(result)
    cleaned_content = cleaned_body_content(body_content)

    st.session_state.dom_content = cleaned_content

    with st.expander("View DOM Content"):
        st.text_area("DOM Content",cleaned_content,height=300)

if "dom_content" in st.session_state:
    parse_description = st.text_area("Describe what you want to parse")

    if st.button("Parse Content"):
        if parse_description:
            st.write("Parsing Content.....")

            dom_chunks = split_dom_content(st.session_state.dom_content)
            result = parse_with_ollama(dom_chunks,parse_description)
            st.write(result)  
