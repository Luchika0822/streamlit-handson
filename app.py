import streamlit as st

st.title("👋挨拶アプリ")
#st.write("名前を入力")

name = st.text_input("名前を入力")


if st.button("挨拶する"):
    st.write(f"### こんにちは、{name}さん！")