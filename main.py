import streamlit as st

# import pandas as pd


st.title("Welcome To The Streamlit Tutorial")
st.header("Welcome To Python")
st.subheader("Welcome To Java")

st.markdown("I Love Python")

st.code(""" for i in range (1,5,1):
                print("Hello") """)


# dataset=pd.read_csv("chai_sales.csv")

# st.dataframe(dataset)


name=st.text_input("Enter Your Name::")
fname=st.text_input("Enter Your Father Name::")
Addr=st.text_area("Enter Your Addresss::")
Subject=st.selectbox("Please Select Your Subject::",["Python","Java","SQL","C++"])

button=st.button("Done")

if button:


    st.markdown(f""" Name:- {name}   
                    Father_Name:- {fname}  
                    Address:- {Addr}  
                    Subject:- {Subject}  
                    
                    """)