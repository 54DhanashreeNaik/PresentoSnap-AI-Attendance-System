import streamlit as st
from src.ui import base_layout

import pandas as pd

from src.database.config import supabase

import io
from openpyxl import Workbook
from openpyxl.styles import Font, Alignment, PatternFill, Border, Side


@st.dialog("Detailed Attendance Log", width="large")
def detailed_attendance_log_dialog(
    session_logs, subject, subject_code, section, time
):

    st.subheader(subject)

    st.caption(f"{subject_code} | Section {section}")
    st.caption(f"Class Date: {time}")

    st.write("The attendance log only contains students who were present for the class.")

    present_students = []

    for log in session_logs:

        if log.get("is_present"):

            student = log.get("students") or {}

            present_students.append({
                "Student Name": student.get("name", "Unknown"),
                "Student ID": log.get("student_id")
            })

    st.divider()

    st.write(f"**Total Students Present: {len(present_students)}**")

    if present_students:

        student_df = pd.DataFrame(present_students)

        student_df.index = range(1, len(student_df) + 1)
        student_df.index.name = "Sr. No."

        st.dataframe(
            student_df,
            width="stretch"
        )


    # Create Excel workbook
    
    # ### Final result

    # - File format: `.xlsx`
    # - Proper report heading and subject details.
    # - Class date and time.
    # - Explanation of what the report contains.
    # - Only present students.
    # - Student names and IDs.
    # - Proper column widths to avoid `#####`.
    # - Formatted header and table borders.

    # **My recommendation:** Keep the popup table as it is and use this formatted Excel report only for downloading. This gives teachers a clean on-screen view as well as a proper report they can save or share.

    

    output = io.BytesIO()
    
    wb = Workbook()
    ws = wb.active
    ws.title = "Attendance Log"

    # Title
    ws.merge_cells("A1:C1")
    ws["A1"] = "Detailed Attendance Log"
    ws["A1"].font = Font(size=18, bold=True)
    ws["A1"].alignment = Alignment(horizontal="center")

    # Subject name
    ws.merge_cells("A3:C3")
    ws["A3"] = subject
    ws["A3"].font = Font(size=15, bold=True)
    ws["A3"].alignment = Alignment(horizontal="center")

    # Subject code and section
    ws.merge_cells("A4:C4")
    ws["A4"] = f"{subject_code} | Section {section}"
    ws["A4"].font = Font(size=12, bold=True)
    ws["A4"].alignment = Alignment(horizontal="center")

    # Class date
    ws.merge_cells("A5:C5")
    ws["A5"] = f"Class Date: {time}"
    ws["A5"].alignment = Alignment(horizontal="center")

    # Description
    ws.merge_cells("A7:C7")
    ws["A7"] = (
        "The attendance log only contains students "
        "who were present for the class."
    )
    ws["A7"].alignment = Alignment(horizontal="left", wrap_text=True)
    ws["A7"].font = Font(italic=True, color="555555")

    # Table headers
    headers = ["Sr. No.", "Student Name", "Student ID"]

    for col_num, header in enumerate(headers, 1):
        cell = ws.cell(row=9, column=col_num, value=header)
        cell.font = Font(bold=True, color="FFFFFF")
        cell.fill = PatternFill(
            start_color="5663F7",
            end_color="5663F7",
            fill_type="solid"
        )
        cell.alignment = Alignment(horizontal="center")

    # Student records
    for row_num, student in enumerate(present_students, 10):

        ws.cell(row=row_num, column=1, value=row_num - 9)
        ws.cell(row=row_num, column=2, value=student["Student Name"])
        ws.cell(row=row_num, column=3, value=student["Student ID"])

        for col_num in range(1, 4):
            ws.cell(row=row_num, column=col_num).alignment = (
                Alignment(horizontal="center")
            )

    # Set column widths
    ws.column_dimensions["A"].width = 15
    ws.column_dimensions["B"].width = 30
    ws.column_dimensions["C"].width = 18

    # Set row heights
    ws.row_dimensions[1].height = 30
    ws.row_dimensions[7].height = 30

    # Add borders
    thin_border = Border(
        bottom=Side(style="thin", color="DDDDDD")
    )

    for row in ws.iter_rows(
        min_row=9,
        max_row=9 + len(present_students),
        min_col=1,
        max_col=3
    ):
        for cell in row:
            cell.border = thin_border

    # Freeze table header
    ws.freeze_panes = "A10"

    # Save workbook to memory
    wb.save(output)
    output.seek(0)

    # Download button
    st.download_button(
        label="Download Attendance Log",
        data=output.getvalue(),
        file_name=f"Attendance_{subject_code}_{section}_{time[:10]}.xlsx",
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        icon=":material/download:",
        width="stretch"
    )



    #     # Prepare CSV file
    #     download_df = student_df.reset_index()

    #     download_df.insert(1, "Subject", subject)
    #     download_df.insert(2, "Subject Code", subject_code)
    #     download_df.insert(3, "Section", section)
    #     download_df.insert(4, "Class Date", time)

    #     csv_data = download_df.to_csv(index=False).encode("utf-8-sig")

    #     st.divider()

    #     st.download_button(
    #         label="Download Attendance Log",
    #         data=csv_data,
    #         file_name=f"Attendance_{subject_code}_{section}_{time[:10]}.csv",
    #         mime="text/csv",
    #         icon=":material/download:",
    #         width="stretch",
    #         type="primary"
    #     )

    # else:
    #     st.info("No students were marked present in this class.")

