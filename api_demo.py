import streamlit as st
import requests

mydata = requests.get('https://fakestoreapi.com/products')
mydata1 = mydata.json()
st.title("**🛍️ Fake_Store_API DEMO**")

cols = st.columns(3)

for index,i in enumerate(mydata1):
    with cols[index % 3]:
        with st.container(border=True):
            st.image(i['image'],width=180)
            st.info(f"**🏷️ Title : {i['title']}**")
            st.warning(f"**⭐ Description : {i['description'][:120]+"..."}**")
            st.success(f"**💰 Price : {i['price']}**")
            st.write(f"⭐ Rating: {i['rating']['rate']}")
            st.write(f"🛒 Sold: {i['rating']['count']}")
            st.button("Buy Now", key=index)
            st.divider()
    