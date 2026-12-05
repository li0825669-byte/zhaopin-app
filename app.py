import streamlit as st
import requests
from bs4 import BeautifulSoup

st.title("招聘抓取小工具")

if st.button("开始抓取"):
    url = "https://www.python.org/jobs/"
    r = requests.get(url, headers={"User-Agent": "Mozilla/5.0"}, timeout=20)
    soup = BeautifulSoup(r.text, "html.parser")
    for li in soup.select("ol.list-recent-jobs li")[:10]:
        parts = list(li.select_one("span.listing-company-name").stripped_strings)
        title, company = parts[-2], parts[-1]
        location = li.select_one("span.listing-location a").text.strip()
        st.write(title, "|", company, "|", location)
