import numpy as np
import pandas as pd 
import streamlit as st

st.title("DEMO PAGE")
st.write("123")
st.write("## 234")

arr1=np.array([1,2,3,4,5,6])
st.write(arr1)

df1= pd.DataFrame([[11,22,33,44,55,66],[20,30,40,50,60,70]])
st.write(df1)

st.table(df1)

st.write("## 核取方塊")
r1=st.checkbox("外帶")
if r1:
    st.info("外帶")
else:
    st.info("內用")

checks=st.columns(2)
txt=''
with checks[0]:
    r11 = st.checkbox("A")
    if r11:
        txt+="A"
with checks[1]:
    r12 = st.checkbox("B")
    if r12:
        txt+="B"
st.info(txt)

st.write("## 選項按鈕")
b1=st.radio("飲料",["咖啡","果汁","奶茶"])
st.info(b1)
b2=st.radio("飲料",["咖啡","果汁","奶茶"],key="b2")
st.info(b2)

st.sidebar.write("## 滑桿")
num=st.sidebar.slider("請選擇數字",0,100,1)
st.sidebar.info(num)

st.write("## 下拉選單")
city=st.selectbox("居住地",["台北","台中","高雄","其他"])
if city=="台北":
    st.info("A")
elif city=="台中":
    st.info("B")
elif city=="高雄":
    st.info("C")
else:
    st.info("OTHERS")

st.write("## 按鈕")
a=st.number_input("num...")
b=st.number_input("num...",key="b")
if st.button("相加"):
    st.info(a+b)
