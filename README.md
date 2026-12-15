# PresentoSnap – AI-Powered Smart Attendance System

<p align="center">
  **Smart Attendance. Simplified.**
</p>

PresentoSnap is an AI-powered attendance management system that simplifies classroom attendance using **Face Recognition and Voice Recognition**.

It provides teachers with two ways to record student attendance while allowing students to access their profiles, enroll in subjects, and track their attendance records.

Unlike conventional attendance systems that rely entirely on manual roll calls, PresentoSnap uses biometric recognition to assist teachers in identifying students and recording attendance.

The application also provides subject management, student enrollment, attendance history, detailed attendance reports, and downloadable Excel records through an interactive Streamlit interface.

---

## 🚀 Live Demo

**Deployed Application:** [https://presentosnap-main.streamlit.app/]

**GitHub Repository:** [https://github.com/54DhanashreeNaik/PresentoSnap-AI-Attendance-System]

---

## ✨ Features

### 1. AI-Powered Face Recognition Attendance

- Capture classroom photographs using a camera or upload existing photographs.
- Add multiple photographs for a single attendance session.
- Detect faces using dlib.
- Generate 128-dimensional facial embeddings.
- Identify registered students using a Support Vector Machine (SVM).
- Verify predicted identities using Euclidean distance.
- Display recognized students and their attendance status.
- Review attendance results before saving.

### 2. Voice-Based Attendance

- Record classroom audio directly through the application.
- Process audio recordings using Librosa.
- Split recordings into speech segments.
- Generate voice embeddings using Resemblyzer.
- Compare extracted embeddings with registered student voice embeddings.
- Identify students using similarity-based matching.
- Display voice match scores.
- Review attendance results before saving.

### 3. Student Portal

Students can:

- Register a new profile using Face ID.
- Optionally register their voice for voice-based attendance.
- Log in using face recognition.
- View their enrolled subjects.
- Track total classes and attended classes for each subject.
- Enroll in subjects using shared subject codes.
- Unenroll from subjects.

### 4. Teacher Portal

Teachers can:

- Register and log in using username and password.
- Create and manage subjects.
- Share subject enrollment details with students.
- View the number of students enrolled in each subject.
- View the total classes conducted for each subject.
- Take attendance using classroom photographs.
- Take attendance using classroom audio.
- Review attendance results before saving them.
- Access previous attendance records.

### 5. Attendance Management and Reports

- View attendance records grouped by class session.
- Search attendance records using a specific date.
- View subject-wise attendance statistics.
- Open detailed attendance logs for individual class sessions.
- View the names and IDs of students marked present.
- Download formatted Excel attendance reports.

Each downloaded report includes:

- Detailed Attendance Log heading.
- Subject name.
- Subject code and section.
- Class date and time.
- Student names and IDs.
- Serial numbers of present students.

### 6. Subject Enrollment Management

- Teachers can create subjects with a subject name, subject code, and section.
- Students can enroll using shared subject details.
- Students and teachers can access their respective subject information.
- Subject enrollment is maintained through the database.

---

## 🛠️ Tech Stack

| Category | Technologies |
|---|---|
| Frontend / UI | Streamlit |
| Programming Language | Python 3.11 |
| Database | Supabase |
| Database Queries | Supabase Python Client |
| Face Detection | dlib |
| Facial Embeddings | dlib Face Recognition Model |
| Face Classification | Scikit-learn (SVM) |
| Voice Recognition | Resemblyzer |
| Audio Processing | Librosa |
| Numerical Processing | NumPy |
| Data Manipulation | Pandas |
| Image Processing | Pillow |
| Password Security | bcrypt |
| Excel Report Generation | OpenPyXL |
| QR Code Generation | Segno |

---

## 🧠 How It Works

PresentoSnap uses two independent recognition pipelines to identify students and assist teachers in recording classroom attendance.

### 1. Face Recognition Pipeline

The face recognition pipeline processes classroom photographs to detect and identify registered students.

**Workflow:**

1. Capture or upload classroom photographs.
2. Detect faces using dlib.
3. Extract facial features.
4. Generate 128-dimensional facial embeddings.
5. Identify students using SVM classification.
6. Verify matches using Euclidean distance.
7. Identify recognized students.
8. Generate attendance results.
9. Allow the teacher to review attendance.
10. Save confirmed attendance records in Supabase.

**Flowchart:**

```mermaid
flowchart TD
    A([Start]) --> B[Capture / Upload Classroom Photos]
    B --> C[Face Detection using dlib]
    C --> D[Extract Facial Features]
    D --> E[Generate 128-D Face Embeddings]
    E --> F[Identify Students using SVM]
    F --> G[Verify Match using Euclidean Distance]
    G --> H[Identify Recognized Students]
    H --> I[Generate Attendance Results]
    I --> J[Teacher Reviews Attendance]
    J --> K[Save Attendance in Supabase]
    K --> L([End])
```

**Technologies used:**
- dlib
- face_recognition_models
- NumPy
- Scikit-learn

### 2. Voice Recognition Pipeline

The voice recognition pipeline processes classroom audio recordings to identify students using their registered voice embeddings.

**Workflow:**

1. Record classroom audio.
2. Preprocess the audio.
3. Segment speech using Librosa.
4. Extract voice embeddings using Resemblyzer.
5. Compare with registered voice embeddings.
6. Verify matches using a similarity threshold.
7. Identify recognized students.
8. Generate attendance results.
9. Allow the teacher to review attendance.
10. Save confirmed attendance records in Supabase.

**Flowchart:**

```mermaid
flowchart TD
    A([Start]) --> B[Record Classroom Audio]
    B --> C[Audio Preprocessing]
    C --> D[Speech Segmentation]
    D --> E[Extract Voice Embeddings]
    E --> F[Compare with Registered Voice Embeddings]
    F --> G[Verify Match using Similarity Threshold]
    G --> H[Identify Recognized Students]
    H --> I[Generate Attendance Results]
    I --> J[Teacher Reviews Attendance]
    J --> K[Save Attendance in Supabase]
    K --> L([End])
```

**Technologies used:**
- Resemblyzer
- Librosa
- NumPy

### 3. Attendance Storage

After recognition, the teacher reviews the generated attendance results.

Once confirmed, attendance records are stored in Supabase with:

- Timestamp
- Subject ID
- Student ID
- Attendance status

This allows teachers and students to access attendance information later.

---

## 📁 Project Structure

```text
PresentoSnap/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
└── src/
    │
    ├── components/
    │   ├── add_photos_dialog.py
    │   ├── attendance_result_dialog.py
    │   ├── autoenroll_dialog.py
    │   ├── create_subject_dialog.py
    │   ├── detailed_attendance_dialog.py
    │   ├── enroll_dialog.py
    │   ├── footer.py
    │   ├── header.py
    │   ├── share_subject_dialog.py
    │   ├── subject_card.py
    │   └── voice_attendance_dialog.py
    │
    ├── database/
    │   ├── config.py
    │   └── db.py
    │
    ├── pipelines/
    │   ├── face_pipeline.py
    │   └── voice_pipeline.py
    │
    ├── screens/
    │   ├── home_screen.py
    │   ├── student_screen.py
    │   └── teacher_screen.py
    │
    └── ui/
        └── base_layout.py
```

### Folder Description

| Folder / File | Purpose |
|---|---|
| `components/` | Reusable UI components, dialogs, and attendance interfaces. |
| `database/` | Supabase connection and database operations. |
| `pipelines/` | Face and voice recognition processing. |
| `screens/` | Student, teacher, and home portal screens. |
| `ui/` | Application styling and layout configuration. |
| `app.py` | Main application entry point. |

---

## ⚙️ Installation and Setup

Follow these steps to run PresentoSnap locally.

### 1. Clone the Repository

```bash
git clone https://github.com/54DhanashreeNaik/PresentoSnap-AI-Attendance-System
```

Navigate to the project directory:

```bash
cd PresentoSnap
```

### 2. Create a Virtual Environment

It is recommended to use Python 3.11.

```bash
py -3.11 -m venv venv
```

Activate the virtual environment.

**Windows:**

```bash
venv\Scripts\activate
```

**Linux / macOS:**

```bash
source venv/bin/activate
```

### 3. Install Dependencies

Upgrade pip:

```bash
python -m pip install --upgrade pip
```

Install the required dependencies:

```bash
pip install -r requirements.txt
```

**Note:** Some dependencies, particularly dlib-related packages, may require additional system build tools or compatible prebuilt wheels depending on your operating system and Python environment.

### 4. Configure Supabase

PresentoSnap uses Supabase as its backend database.

Create a Supabase project and configure the following database tables:

| Table | Purpose |
|---|---|
| `teachers` | Stores teacher account information. |
| `students` | Stores student profiles and biometric embeddings. |
| `subjects` | Stores subject details and teacher relationships. |
| `subject_students` | Maintains student-subject enrollment relationships. |
| `attendance_logs` | Stores attendance records. |

**Important database fields:**

**teachers**
- `teacher_id`
- `username`
- `name`
- `password`

**students**
- `student_id`
- `name`
- `face_embedding`
- `voice_embedding`

**subjects**
- `subject_id`
- `subject_code`
- `name`
- `section`
- `teacher_id`

**subject_students**
- `subject_id`
- `student_id`

**attendance_logs**
- `timestamp`
- `subject_id`
- `student_id`
- `is_present`

The `face_embedding` and `voice_embedding` fields should support JSON storage (JSONB in PostgreSQL).

Configure the appropriate primary keys and foreign key relationships.

### 5. Configure Supabase Credentials

Create a `.streamlit/secrets.toml` file in the project root.

```toml
SUPABASE_URL = "YOUR_SUPABASE_PROJECT_URL"
SUPABASE_KEY = "YOUR_SUPABASE_API_KEY"
```

The application reads these values through Streamlit secrets.

**Security:** Never commit your actual Supabase credentials or API keys to GitHub.

### 6. Run the Application

Start the Streamlit application:

```bash
streamlit run app.py
```

The application should open in your default browser.

---

## 🔐 Security and Privacy

PresentoSnap stores biometric embeddings for face and voice identification.

A few important considerations:

- Teacher passwords are handled using bcrypt hashing.
- Supabase credentials are maintained separately using Streamlit secrets.
- Facial and voice embeddings are stored in the database.
- Access to student and teacher information should be restricted appropriately.
- Biometric data should be handled responsibly and only with appropriate consent.

---


## 👩‍💻 Author

**Dhanashree Naik**

---

## ⭐ Acknowledgements

PresentoSnap is built using open-source technologies and libraries, including Streamlit, Supabase, dlib, Scikit-learn, Resemblyzer, and Librosa.

If you find this project interesting, consider giving the repository a ⭐ on GitHub!

---

<p align="center">
  **PresentoSnap – Making Classroom Attendance Smarter!**
</p>