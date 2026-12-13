import streamlit as st
from PIL import Image
import io
from src.database.config import supabase

@st.dialog("Add Photos")
def add_photos_dialog():
    st.write("Add classroom photos to scan for attendance")

    if "photo_tab" not in st.session_state:
        st.session_state.photo_tab = 'camera'

    col1, col2 = st.columns(2)

    with col1:
        type_camera = "primary" if st.session_state.photo_tab == 'camera' else "tertiary"
        if st.button('Camera', type=type_camera, width="content"):
            st.session_state.photo_tab = 'camera'

    with col2:
        type_uploader = "primary" if st.session_state.photo_tab == 'upload' else "tertiary"
        if st.button("Upload Photos", width="content", type=type_uploader):
            st.session_state.photo_tab = 'upload'


    if st.session_state.photo_tab == 'camera':
        cam_photo = st.camera_input("Take Snapshot", key="dialog_cam")
        if cam_photo:
            st.session_state.attendance_images.append(Image.open(cam_photo))
            st.toast("Photo captured")
            st.rerun()

    if st.session_state.photo_tab == 'upload':
        uploaded_files = st.file_uploader("Choose image files", type=['jpg', 'jpeg', 'png'], accept_multiple_files=True, key='dialog_upload')

        if uploaded_files:
            for f in uploaded_files:
                st.session_state.attendance_images.append(Image.open(f))

            st.toast("Photo Uploaded Successfully!")
            st.rerun()

    st.divider()
    if st.button("Done", type='primary', width="content"):
        st.rerun()

        

    
