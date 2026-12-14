import streamlit as st
import base64

def get_logo_base64():
    with open("logo.jpg", "rb") as image_file:
        return base64.b64encode(image_file.read()).decode()


def header_home():

    logo_url = f"data:image/jpeg;base64,{get_logo_base64()}"
    st.markdown(f"""
        <div style="
            display:flex;
            flex-direction:column;
            align-items:center;
            justify-content:center;
            margin-top:30px;
            margin-bottom:30px;
        ">
            <img src='{logo_url}' style='height:100px; align-items:center; border-radius:15px;'>
            <h1 style='text-align:center; color:#E0E3FF;'>Presento<br>Snap</h2>
        </div>


    """,
    unsafe_allow_html=True)


# def header_dashboard():

#     logo_url = "https://i.ibb.co/YTYGn5qV/logo.png"
#     st.markdown(f"""
#         <div style="
#             display:flex;
#             align-items:center;
#             justify-content:center;
#             gap:10px;
#             margin-bottom:30px;
#         ">
#             <img src='{logo_url}' style='height:85px; >
#             <h2 style='text-align:center; color:#E0E3FF;'>Presento<br>Snap</h2>
#         </div>


#     """,
#     unsafe_allow_html=True)

def header_dashboard():

    logo_url = f"data:image/jpeg;base64,{get_logo_base64()}"
    
    st.markdown(f"""
        <div style="display:flex; align-items:left; justify-content:center; gap:10px">
            <img src='{logo_url}' style='height:85px; border-radius:15px;' />
            <h2 style='text-align:left; color:#5865F2'>Presento<br/>Snap</h1>
        </div>   
                
                """, unsafe_allow_html=True)

