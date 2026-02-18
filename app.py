import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import streamlit as st

st.title("GenAI Streamlit App")
st.write("Hello Gauri")
st.text("Let's start")
name = st.text_input("Enter name: ")
if st.button("Greet"):
    st.success(f"Hello, {name}")

# creating charts using pandas and numpy
df = pd.DataFrame(np.random.randn(10,2),columns=['A','B'])

st.line_chart(df)
st.bar_chart(df)

# sidebar, image & video
st.sidebar.title("Navigation")
st.image(r"C:\Users\Gauri\Downloads\csd09\csd09\jpg.avif",caption="Ladakh")
st.video("https://youtu.be/qCcLus0yNSg?si=YoqTj0SmHNqmFEvm")

# upload csv file
upload_csv = st.file_uploader("Upload a CSV file", type="csv")

if upload_csv:
    df = pd.read_csv(upload_csv)
    st.dataframe(df)


# text & markdown formatting
st.header("This is a header.")
st.subheader("This is a subheader")

st.markdown("**Bold**, **Italic**, 'Code' [Link](http://streamlit.io)")
st.code("for i in range(5): print(i)", language="python")

# input components in streamlit
st.text_input("what's your name?")
st.text_area("write something....")
st.number_input("pick a number",min_value=0,max_value=100)
st.slider("choose a range",0,100)
st.selectbox("select a fruit",["apple","banna","mango"])
st.multiselect("choose toppings",["cheese","tomato","olives"])
st.radio("pick one",["option A","option B"])
st.checkbox("I agree to the items.")

#matplotlib Integration
fig, ax=plt.subplots()
ax.plot([1,2,3],[1,4,9])
st.pyplot(fig)