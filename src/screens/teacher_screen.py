import streamlit as st

from src.components.header import header_dashboard
from src.ui.base_layout import style_background_dashboard, style_base_layout
from src.components.footer import footer_dashboard

from src.components.create_subject_dialog import create_subject_dialog
from src.components.subject_card import subject_card
from src.components.share_subject_dialog import share_subject_dialog
from src.components.add_photos_dialog import add_photos_dialog
from src.components.attendance_result_dialog import attendance_result_dialog
from src.components.voice_attendance_dialog import voice_attendance_dialog
from src.components.detailed_attendance_dialog import detailed_attendance_log_dialog

from src.database.config import supabase
from src.database.db import create_teacher, check_teacher_exists, teacher_login, get_teacher_subjects, get_attendance_for_teacher

from src.pipelines.face_pipeline import predict_attendance
from src.pipelines.voice_pipeline import VoiceEncoder

from datetime import datetime
import numpy as np
import pandas as pd


def teacher_dashboard():
    teacher_data = st.session_state.teacher_data
    

    col1, col2 = st.columns(2, vertical_alignment="center", gap="xxlarge")
         
    with col1:
        header_dashboard()

    with col2:
        st.subheader(f"""Welcome, {teacher_data["name"]} ! """)
        if st.button("Logout", type="secondary", key='loginbackbtn', shortcut="control+backspace") :
            st.session_state['is_logged_in'] = False
            del st.session_state.teacher_data
            st.rerun()

    st.divider()


    if "current_teacher_tab" not in st.session_state :
         st.session_state.current_teacher_tab = 'take_attendance'

    tab1, tab2, tab3 = st.columns(3)

    with tab1:
        type1="primary" if st.session_state.current_teacher_tab == 'take_attendance' else "tertiary"
        if st.button("Take Attendance",type=type1, width="stretch", icon=":material/ar_on_you:") :
            st.session_state.current_teacher_tab = 'take_attendance'
            st.rerun()

    with tab2:
        type2="primary" if st.session_state.current_teacher_tab == 'manage_subjects' else "tertiary"
        if st.button("Manage Subjects", type=type2, width="stretch", icon=":material/book_ribbon:") :
            st.session_state.current_teacher_tab = 'manage_subjects'
            st.rerun()

    with tab3:
        type3="primary" if st.session_state.current_teacher_tab == 'attendance_records' else "tertiary"
        if st.button("Attendance Records", type=type3, width="stretch", icon=":material/cards_stack:") :
            st.session_state.current_teacher_tab = 'attendance_records'
            st.rerun()


    if st.session_state.current_teacher_tab == 'take_attendance':
        st.space()
        teacher_tab_take_attendance()

    if st.session_state.current_teacher_tab == 'manage_subjects':
        st.space()
        teacher_tab_manage_subjects()

    if st.session_state.current_teacher_tab == 'attendance_records':
        st.space()
        teacher_tab_attendance_records()

        

    footer_dashboard()


def teacher_tab_take_attendance() :
    teacher_id = st.session_state.teacher_data['teacher_id']
    
    st.header("Take AI Attendance")

    if 'attendance_images' not in st.session_state:
        st.session_state.attendance_images = []

    subjects = get_teacher_subjects(teacher_id)

    if not subjects:
        st.warning("You haven't created any subject! Please create one to begin!")
        return

    subject_options = {f"{s['name']} - {s['subject_code']}_{s['section']}":s['subject_id'] for s in subjects}

    col1, col2 = st.columns([3,1], vertical_alignment="bottom")

    with col1:
        selected_subject_label = st.selectbox('Select Subject', options=list(subject_options.keys()))

    with col2:
        if st.button("Add Photos", type="primary", width="stretch", icon=":material/photo_prints:"):
            add_photos_dialog()

    selected_subject_id = subject_options[selected_subject_label]

    st.divider()


    # if st.session_state.attendance_images :
    #     st.subheader("Added Photos")
    #     gallery_cols = st.columns(4)

    #     for idx, img in enumerate(st.session_state.attendance_images):
    #         with gallery_cols[idx % 4]:
    #             st.image(img, width='stretch', caption=f"Photo {idx+1}")



    if st.session_state.attendance_images:
        st.subheader("Added Photos")

        st.markdown("""
            <style>
            /* Photo card */
            div[class*="st-key-photo_card_"] {
                position: relative !important;
            }

            /* Only the remove button wrapper */
            div[class*="st-key-remove_photo_"] {
                position: absolute !important;
                top: 8px !important;
                right: 8px !important;
                z-index: 100 !important;
                width: 35px !important;
            }

            /* Cross button appearance */
            div[class*="st-key-remove_photo_"] button {
                width: 25px !important;
                height: 25px !important;
                min-height: 25px !important;
                padding: 0 !important;
                border-radius: 50% !important;
                background: #CFCFCF !important;
                color: black !important;
                border: 1px solid None !important;
            }
            </style>
        """, unsafe_allow_html=True)

        gallery_cols = st.columns(4)

        for idx, img in enumerate(st.session_state.attendance_images):
            with gallery_cols[idx % 4]:

                with st.container(key=f"photo_card_{idx}"):

                    st.image(img, width="stretch")

                    if st.button(
                        "✕",
                        key=f"remove_photo_{idx}",
                        help="Remove this photo"
                    ):
                        st.session_state.attendance_images.pop(idx)
                        st.rerun()

                    st.caption(f"Photo {idx+1}")
    has_photos = bool(st.session_state.attendance_images)
    col1, col2, col3 = st.columns(3)


    with col1:
        if st.button("Clear all photos", type= "tertiary", width="stretch", icon=":material/delete:", disabled=not has_photos):
            st.session_state.attendance_images = []
            st.rerun()

    with col2:
            if st.button("Run face analysis", type= "secondary", width="stretch", disabled=not has_photos):
                with st.spinner("Deep scanning classroom photos"):
                    all_detected_ids = {}

                    for idx, img in enumerate(st.session_state.attendance_images):
                        img_np = np.array(img.convert("RGB"))
                        detected, _, _ = predict_attendance(img_np)

                        if detected:
                            for sid in detected.keys():
                                student_id = int(sid)

                                all_detected_ids.setdefault(student_id, []).append(f"Photo {idx+1}")
                        
                    enrolled_res = supabase.table("subject_students").select("*, students(*)").eq("subject_id", selected_subject_id).execute()
                    # enrolled_res = supabase.table('subject_students').select("*, subjects(*)").eq('subject_id',selected_subject_id ).execute()
                    enrolled_students = enrolled_res.data

                    if not enrolled_students:
                        st.warning("No students enrolled in this course")
                    else:
                        results, attendance_to_log = [], []
                        current_timestamp = datetime.now().strftime("%Y-%m-%dT%H:%M:%S")

                        for node in enrolled_students:
                            student = node['students']
                            sources = all_detected_ids.get(int(student['student_id']),[])
                    
                            
                            is_present = bool(sources)

                            results.append(
                                {
                                    "Name": student['name'],
                                    "ID": student['student_id'],
                                    "Source": ", ".join(sources) if is_present else "-",
                                    "Status": "✅ Present" if is_present else "❌ Absent"
                                }
                            )

                            attendance_to_log.append({
                                'timestamp': current_timestamp,
                                'subject_id': selected_subject_id,
                                'student_id': student['student_id'],
                                'is_present': bool(is_present)
                            }
                            )
                            
                attendance_result_dialog(pd.DataFrame(results), attendance_to_log)
                                

                    

    with col3:
        if st.button("Use Voice Attendance", type= "primary", width="stretch", icon=":material/mic:"):
            voice_attendance_dialog(selected_subject_id)





def teacher_tab_manage_subjects() :
    teacher_id = st.session_state.teacher_data['teacher_id']
    col1, col2 = st.columns(2, vertical_alignment="center")
    with col1:
        st.header("Manage subjects")
    with col2:
        if st.button("Create subject", width="stretch"):
            create_subject_dialog(teacher_id)

    subjects = get_teacher_subjects(teacher_id)
    if subjects:
        for sub in subjects:
            stats = [
                ("👥", "Students", sub['total_students']),
                ("🕰️", "Classes", sub['total_classes'])
            ]

            def share_btn() :
                if st.button(f"Share Code : {sub['name']}", key=f"share_{sub['subject_id']}", icon=":material/share:"):
                    share_subject_dialog(sub['name'], sub['subject_code'], sub['section'])
                st.space()

            subject_card (
                name = sub['name'], 
                code = sub['subject_code'],
                section = sub['section'],
                stats = stats,
                footer_callback = share_btn
            )

    else :
        st.info("No subjects found. Create one above.")
              
              

def teacher_tab_attendance_records() :
    st.header("Attendance records")
    teacher_id = st.session_state.teacher_data['teacher_id']
    records = get_attendance_for_teacher(teacher_id)

    if not records:
        return

    # Date filter
    col1, col2 = st.columns([1, 2])

    with col1:
        filter_option = "Specific Date"
        

    with col2:
        selected_date = None

        if filter_option == "Specific Date":
            selected_date = st.date_input(
                "Search by Date",
                value=None,
                format="YYYY-MM-DD",
                max_value=datetime.now()
            )

    # Filter records
    if selected_date:
        records = [
            r for r in records
            if r.get("timestamp")
            and datetime.fromisoformat(r["timestamp"]).date() == selected_date
        ]

    if not records:
        st.info("No attendance records found for the selected date.")
        st.space()
        return

    st.divider()


    # Records
    data = []
    session_logs = {}

    for r in records:
        ts = r.get('timestamp')
        ts_group = ts.split(".")[0] if ts else None
        
        session_logs.setdefault(ts_group, []).append(r)

        data.append({
            "ts_group":ts_group,
            "Time": datetime.fromisoformat(ts).strftime("%Y-%m-%d %I:%M %p") if ts else "N'A",
            "Subject ID" : r['subjects']['subject_id'],
            "Subject": r['subjects']['name'],
            "Subject Code":r['subjects']['subject_code'],
            "Subject Section":r['subjects']['section'],
            "is_present": bool(r.get('is_present', False))
        })

    df = pd.DataFrame(data)

    summary = (
        df.groupby(['Subject ID','Subject Section', 'ts_group', 'Time', 'Subject', 'Subject Code'])
        .agg(
            Present_Count = ('is_present', 'sum'),
            Total_Count =('is_present', 'count')
        ).reset_index()

    )

    summary['Attendance Stats'] = (
        "✅ " + summary['Present_Count'].astype(str) + " /"
        + summary['Total_Count'].astype(str) + ' Students'
    )


    # Table headers
    headers = [
        "Time",
        "Subject",
        "Subject Code",
        "Subject Section",
        "Attendance Stats",
        "Detailed Log"
    ]

    col_widths = [1.5, 2.1, 1.1, 1.1, 1.5, 1.5]

    cols = st.columns(col_widths)

    for col, header in zip(cols, headers):
        with col:
            st.markdown(f"**{header}**")

    st.divider()

    # Table rows
    for _, row in summary.iterrows():

        cols = st.columns(col_widths)

        with cols[0]:
            st.write(row['Time'])

        with cols[1]:
            st.write(row['Subject'])

        with cols[2]:
            st.write(row['Subject Code'])

        with cols[3]:
            st.write(row['Subject Section'])

        with cols[4]:
            st.write(row['Attendance Stats'])

        with cols[5]:

            if st.button(
                "View Log",
                key=f"log_{row['ts_group']}_{row['Subject Code']}_{row['Subject Section']}"
            ):

                detailed_attendance_log_dialog(
                    session_logs.get(row['ts_group'], []),
                    row['Subject'],
                    row['Subject Code'],
                    row['Subject Section'],
                    row['Time']
                )

    st.divider()



def teacher_screen() :
    style_background_dashboard()
    style_base_layout()

    if "teacher_data" in st.session_state:
         teacher_dashboard()
    elif 'teacher_login_type' not in st.session_state or st.session_state.teacher_login_type=="login":
        teacher_screen_login()
    elif st.session_state.teacher_login_type=='register':
        teacher_screen_register()



def register_teacher(teacher_username, teacher_name, teacher_pass, teacher_pass_confirm):
    if not teacher_username or not teacher_name or not teacher_pass:
        return False, "All fields are required!"
    if check_teacher_exists(teacher_username):
        return False, "Username already taken."
    if teacher_pass != teacher_pass_confirm:
        return False, "Password doesn't match"

    try:
        create_teacher(teacher_username, teacher_pass, teacher_name)
        return True, "Successfully Created! Login Now"
    except Exception as e:
        return False, "Unexpected error occured!"


def teacher_screen_register():
    st.header("Register your teacher profile", text_alignment="center")

    st.space()
    st.space()

    col1, col2 = st.columns(2, vertical_alignment="center", gap="xxlarge")
    
    with col1:
        header_dashboard()

    with col2:
        if st.button("Go back to Home", type="secondary", key='loginbackbtn', shortcut="control+backspace") :
                st.session_state['login_type'] = None
                st.rerun()

    teacher_username = st.text_input("Enter username", placeholder="@Anuradha")
    teacher_name = st.text_input("Enter name", placeholder="Anuradha Singh")
    teacher_pass = st.text_input("Enter password", type="password", placeholder="Password")
    teacher_pass_confirm = st.text_input("Confirm password", type="password", placeholder="Password")

    st.divider()

    col1, col2 = st.columns(2, vertical_alignment="center", gap="xxlarge")

    with col1:
            if st.button("Register", icon=':material/passkey:', shortcut='control+enter', width='stretch'):
                success, message = register_teacher(teacher_username, teacher_name, teacher_pass, teacher_pass_confirm)
                if success:
                    st.success(message)
                    import time
                    time.sleep(2)
                    st.session_state.teacher_login_type = 'login'
                    st.rerun()
                else:
                     st.error(message)

    with col2:
            if st.button("Login instead", type="primary", icon=':material/passkey:', width='stretch'):
                st.session_state.teacher_login_type='login'
                st.rerun()

    st.space()

    footer_dashboard()


def login_teacher(username, password):
    if not username or not password:
        return False
    teacher = teacher_login(username, password)

    if teacher:
        st.session_state.user_role = "teacher"
        st.session_state.teacher_data = teacher
        st.session_state.is_logged_in = True
        return True
    return False


def teacher_screen_login():
    st.header("Login using password", text_alignment="center")
    
    st.space()
    st.space()

    col1, col2 = st.columns(2, vertical_alignment="center", gap="xxlarge")
    
    with col1:
        header_dashboard()

    with col2:
        if st.button("Go back to Home", type="secondary", key='loginbackbtn', shortcut="control+backspace") :
                st.session_state['login_type'] = None
                st.rerun()

    teacher_username = st.text_input("Enter username", placeholder="@Anuradha")
    teacher_pass = st.text_input("Enter password", type="password", placeholder="Password")

    st.divider()

    col1, col2 = st.columns(2, vertical_alignment="center", gap="xxlarge")

    with col1:
            if st.button("Login", icon=':material/passkey:', shortcut='control+enter', width='stretch') :
                if login_teacher(teacher_username, teacher_pass):
                    st.toast("Welcome back!", icon="👋🏻")
                    import time
                    time.sleep(1)
                    st.rerun()
                else:
                    st.toast("Invalid username and password combo")
                    import time
                    time.sleep(1)
                    st.rerun()
                 

    with col2:
            if st.button("Register instead", type="primary", icon=':material/passkey:', width='stretch') :
                st.session_state.teacher_login_type='register'
                st.rerun()
                  

    st.space()

    footer_dashboard()


