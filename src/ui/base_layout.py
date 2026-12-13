import streamlit as st

def style_background_home():

    st.markdown("""
    
        <style>
            .stApp {
                background: #5865F2 !important;
            }

            .stApp div[data-testid="stColumn"]{
                background:#E0E3FF !important;
                padding:2.5rem !important;
                border-radius: 5rem !important;
            }
        
        </style>
        
        """, 
    unsafe_allow_html=True)


def style_background_dashboard():

    st.markdown("""
    
        <style>
            .stApp {
                background: #E0E3FF !important;
            }

        
        </style>
        
        """, 
    unsafe_allow_html=True)


def style_base_layout():

    st.markdown("""
        <style>

            @import url('https://fonts.googleapis.com/css2?family=Chango&display=swap');
            @import url('https://fonts.googleapis.com/css2?family=Chango&family=Faculty+Glyphic&display=swap');

            #MainMenu, footer, header {
                visibility: hidden ;
            }

            .block-container {
                padding-top: 1.5rem !important;
            }

            h1 {
                font-family: Chango, sans-serif !important;
                font-size: 3.5rem !important;
                line-height: 3rem !important;
                margin-bottom: 0rem !important;
            }

            h2 {
                    font-family: Chango, sans-serif !important;
                    font-size: 2rem !important;
                    line-height: 2rem !important;
                    margin-bottom: 0rem !important;
                }

            h3,h4,p {
                font-family: Chango&family, sans-serif !important;
            }

            button {
                background : #5865F2 !important;
                border-radius: 1.5 !important;
                color: white !important;
                padding: 10px 20px !important;
                border:none !important;
                transition: transform 0.25s ease-in-out !important;
            }

            button:hover {
                transform: scale(1.05)
            }

            button[kind="secondary"] {
                background : #EB459E !important;
                border-radius: 1.5 !important;
                color: white !important;
                padding: 10px 20px !important;
                border:none !important;
                transition: transform 0.25s ease-in-out !important;
            }

            button[kind="tertiary"] {
                background : black !important;
                border-radius: 1.5 !important;
                color: white !important;
                padding: 10px 20px !important;
                border:none !important;
                transition: transform 0.25s ease-in-out !important;
            }

        </style>
    
    """, 
    unsafe_allow_html=True)