import streamlit as st

def footer_home():

    # logo_url = "https://i.ibb.co/YTYGn5qV/logo.png"
    st.markdown(f"""
        <div style="
            display:flex;
            flex-direction:column;
            align-items:center;
            justify-content:center;
            margin-top:20px;
        ">
            <p style='text-align:center; color:white; font-weight:bold;'>Created by D.N.</p>
        </div>


    """,
    unsafe_allow_html=True)

def footer_dashboard():

    # logo_url = "https://i.ibb.co/YTYGn5qV/logo.png"
    st.markdown(f"""
        <div style="
            display:flex;
            flex-direction:column;
            align-items:center;
            justify-content:center;
            margin-top:20px;
        ">
            <p style='text-align:center; color:black; font-weight:bold;'>Created by D.N.</p>
        </div>


    """,
    unsafe_allow_html=True)