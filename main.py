import pandas as pd
import requests
from bs4 import BeautifulSoup
import streamlit as st

headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 6.3; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/80.0.3987.162 Safari/537.36'}
webpage = requests.get("https://www.ambitionbox.com/list-of-companies?campaign=desktop_nav", headers=headers).text

soup = BeautifulSoup(webpage, 'html.parser')

company = soup.find_all('div', class_="companyCardWrapper__primaryInformation")

name = []
rating = []
review = []
company_info = []

for i in company:
    name.append(i.find('h2').text.strip())
    rating.append(i.find('div', class_="rating_text rating_text--md").text.strip())
    review.append(i.find('span', class_='companyCardWrapper__companyRatingCount').text.strip())
    company_info.append(i.find('span', class_="companyCardWrapper__interLinking").text.strip())

d = {'name': name, 'rating': rating, 'review': review, 'company_info': company_info}
df = pd.DataFrame(d)

st.dataframe(df)