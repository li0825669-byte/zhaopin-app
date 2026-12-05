import streamlit as st
import requests
from bs4 import BeautifulSoup
from datetime import datetime

st.title("纽约华人招聘")

if st.button("开始抓取"):
    with st.spinner("正在抓取..."):
        url = "https://www.hrzhaogong.com/jobs/us/ny"
        r = requests.get(url, headers={"User-Agent": "Mozilla/5.0"}, timeout=20)
        soup = BeautifulSoup(r.text, "html.parser")
        jobs = []
        for a in soup.select('a.font-semibold[href^="/jobs/"]')[:10]:
            title = a.text.strip()
            link = "https://www.hrzhaogong.com" + a["href"]
            jobs.append((title, link))
    st.success(f"抓到了 {len(jobs)} 条，时间 {datetime.now().strftime('%H:%M:%S')}")
    for title, link in jobs:
        st.write(f"[{title}]({link})")
