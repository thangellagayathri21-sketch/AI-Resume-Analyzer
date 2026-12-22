import streamlit as st
import pandas as pd
import re

from resume_parser import extract_resume_text
from skills_extractor import extract_skills
from job_matcher import match_resume
from resume_scorer import calculate_resume_score
from report_generator import generate_report


# PAGE CONFIGURATION

st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="💜",
    layout="wide"
)


# CUSTOM CSS

# CUSTOM CSS

st.markdown("""
<style>

/* MAIN BACKGROUND */

.stApp {
    background: linear-gradient(
        135deg,
        #F8F5FF,
        #FFF5FA,
        #F0F7FF
    );
    color: #312E45;
}

/* MAIN TITLE */

.title {
    font-size: 42px;
    font-weight: 800;
    color: #8B5CF6;
    text-align: center;
    padding: 15px;
}

.subtitle {
    text-align: center;
    color: #77718C;
    font-size: 17px;
    margin-bottom: 25px;
}

/* SIDEBAR */

[data-testid="stSidebar"] {
    background: linear-gradient(
        180deg,
        #E9D5FF,
        #FCE7F3
    );
}

/* REGISTRATION FORM */

div[data-testid="stForm"] {
    background: #FFFFFF;
    padding: 30px;
    border-radius: 20px;
    border: 2px solid #D8C4F5;
    box-shadow: 0 8px 25px rgba(139, 92, 246, 0.15);
}

/* INPUT BOXES */

[data-testid="stTextInput"] input {
    background-color: #FFFFFF;
    border: 1.5px solid #C4B5FD;
    border-radius: 10px;
    color: #312E45;
    height: 45px;
}

/* SELECT BOX */

[data-testid="stSelectbox"] div[data-baseweb="select"] > div {
    background-color: #FFFFFF;
    border: 1.5px solid #C4B5FD;
    border-radius: 10px;
}

/* BUTTONS */

.stButton > button,
[data-testid="stFormSubmitButton"] button {
    background: linear-gradient(
        90deg,
        #8B5CF6,
        #EC8BCB
    );
    color: white !important;
    border: none;
    border-radius: 12px;
    padding: 12px 25px;
    font-weight: bold;
    transition: 0.3s;
}

.stButton > button:hover,
[data-testid="stFormSubmitButton"] button:hover {
    background: linear-gradient(
        90deg,
        #7C3AED,
        #DB70B5
    );
    color: white !important;
}

/* METRIC CARDS */

[data-testid="stMetric"] {
    background: white;
    padding: 20px;
    border-radius: 15px;
    box-shadow: 0 4px 12px rgba(139, 92, 246, 0.12);
    border: 1px solid #E9D5FF;
}

/* FILE UPLOADER */

[data-testid="stFileUploader"] {
    background: white;
    padding: 15px;
    border-radius: 15px;
    border: 2px dashed #C4B5FD;
}

/* HEADINGS */

h1, h2, h3 {
    color: #6D28D9 !important;
}

/* DOWNLOAD BUTTON */

.stDownloadButton > button {
    background: linear-gradient(
        90deg,
        #8B5CF6,
        #EC8BCB
    );
    color: white;
    border-radius: 12px;
    border: none;
    font-weight: bold;
}

</style>
""", unsafe_allow_html=True)

# SESSION STATE

if "registered" not in st.session_state:
    st.session_state.registered = False

if "profile" not in st.session_state:
    st.session_state.profile = {}


# REGISTRATION PAGE

if not st.session_state.registered:

    st.markdown(
        '<div class="title">💜 Welcome to Resume Studio 💜</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">Create your profile to explore your career potential ✨</div>',
        unsafe_allow_html=True
    )

    st.divider()

    col1, col2, col3 = st.columns([1, 2, 1])

    with col2:

        st.markdown(
            "<h3 style='text-align:center;'>✨ Student Registration</h3>",
            unsafe_allow_html=True
        )

        st.write("Please enter your details below.")

        with st.form("registration_form"):

            name = st.text_input(
                "👤 Full Name",
                placeholder="Enter your full name"
            )

            institution = st.text_input(
                "🏫 Institution Name",
                placeholder="Enter your college name"
            )

            graduation = st.selectbox(
                "🎓 Graduation Year",
                list(range(2026, 2036))
            )

            phone = st.text_input(
                "📱 Phone Number",
                placeholder="Enter your 10-digit phone number",
                max_chars=10
            )

            email = st.text_input(
                "✉️ Email Address",
                placeholder="Enter your email address"
            )

            submit = st.form_submit_button(
                "💜 Create Account",
                use_container_width=True
            )

        if submit:

            # VALIDATION

            if not name.strip():
                st.error("Please enter your name.")

            elif not institution.strip():
                st.error("Please enter your institution name.")

            elif not re.fullmatch(r"[6-9][0-9]{9}", phone.strip()):
                st.error("Please enter a valid 10-digit Indian mobile number.")

            elif not re.fullmatch(
                r"[^@\s]+@[^@\s]+\.[^@\s]+",
                email.strip()
            ):
                st.error("Please enter a valid email address.")

            else:

                st.session_state.profile = {
                    "name": name.strip(),
                    "institution": institution.strip(),
                    "graduation": graduation,
                    "phone": phone.strip(),
                    "email": email.strip()
                }

                st.session_state.registered = True

                st.rerun()

    st.markdown("---")

    st.markdown(
        "<center>Made with 💜 using Python and Streamlit</center>",
        unsafe_allow_html=True
    )


# MAIN RESUME ANALYZER

else:

    profile = st.session_state.profile

    # SIDEBAR

    st.sidebar.markdown(
        "<h2 style='text-align:center;'>💜 Resume Studio 💜</h2>",
        unsafe_allow_html=True
    )

    st.sidebar.write(
        f"Welcome, {profile['name']}! ✨"
    )

    st.sidebar.divider()

    page = st.sidebar.radio(
        "Navigation",
        [
            "🏠 Dashboard",
            "◈ Job Matching",
            "📊 Resume Score"
        ]
    )

    st.sidebar.divider()

    with st.sidebar.expander("👤 My Profile"):

        st.write(f"**Name:** {profile['name']}")
        st.write(f"**Institution:** {profile['institution']}")
        st.write(f"**Graduation:** {profile['graduation']}")
        st.write(f"**Phone:** {profile['phone']}")
        st.write(f"**Email:** {profile['email']}")

    if st.sidebar.button("🚪 Logout"):

        st.session_state.registered = False
        st.session_state.profile = {}

        st.rerun()

    st.sidebar.info(
        "💜 Discover your career potential."
    )


    # HEADER

    st.markdown(
        '<div class="title">💜 AI-Powered Resume Analyzer 💜</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        f'<div class="subtitle">Welcome, {profile["name"]}! ✨ Analyze Your Resume | Discover Your Skills | Improve Your Career</div>',
        unsafe_allow_html=True
    )

    st.divider()


    # RESUME UPLOAD

    uploaded_file = st.file_uploader(
        "📁 Upload Your Resume (PDF)",
        type=["pdf"]
    )


    # MAIN APPLICATION

    if uploaded_file is not None:

        # EXTRACT RESUME INFORMATION

        resume_text = extract_resume_text(uploaded_file)

        skills = extract_skills(resume_text)


        # CALCULATE RESUME SCORE

        score, breakdown, suggestions = calculate_resume_score(
            resume_text,
            skills
        )


        # DASHBOARD PAGE

        if page == "🏠 Dashboard":

            st.header("💜 Welcome to Your Dashboard")

            col1, col2, col3 = st.columns(3)

            col1.metric("📊 Resume Score", f"{score}/100")

            col2.metric("✧ Technical Skills", len(skills))

            col3.metric("💜 Resume Status", "Uploaded")

            st.divider()

            st.subheader("✧ Your Technical Skills")

            if skills:

                cols = st.columns(3)

                for i, skill in enumerate(skills):

                    with cols[i % 3]:
                        st.success(f"✓ {skill}")

            else:

                st.info("No technical skills detected.")

            st.divider()

            st.subheader("📄 Resume Content")

            with st.expander("💜 View Extracted Resume Text"):

                st.text_area(
                    "Resume Information",
                    resume_text,
                    height=300
                )


        # JOB MATCHING PAGE

        elif page == "◈ Job Matching":

            st.header("💜 Job Description Matching")

            st.write(
                "Discover how well your resume matches your desired job. ✨"
            )

            job_description = st.text_area(
                "📄 Paste Job Description Here",
                height=220,
                placeholder="Enter job requirements..."
            )

            if st.button("💜 Analyze Job Match"):

                if job_description.strip():

                    similarity, match_score, matched, missing = match_resume(
                        resume_text,
                        job_description
                    )

                    similarity = float(
                        str(similarity).replace("%", "").strip()
                    )

                    match_score = float(
                        str(match_score).replace("%", "").strip()
                    )

                    col1, col2 = st.columns(2)

                    col1.metric(
                        "📊 Resume Similarity",
                        f"{similarity:.2f}%"
                    )

                    col2.metric(
                        "💜 Skills Match",
                        f"{match_score:.2f}%"
                    )

                    st.progress(
                        min(max(match_score / 100, 0), 1)
                    )

                    st.divider()

                    st.subheader("✓ Matching Skills")

                    if matched:

                        for skill in sorted(matched):
                            st.success(f"✓ {skill}")

                    else:

                        st.info("No matching skills found.")

                    st.subheader("♡ Missing Skills")

                    if missing:

                        for skill in sorted(missing):
                            st.warning(f"✧ {skill}")

                    else:

                        st.success(
                            "All identified skills are present! 💜"
                        )

                else:

                    st.warning("Please enter a job description.")


        # RESUME SCORE PAGE

        elif page == "📊 Resume Score":

            st.header("💜 Resume Score Analysis")

            st.metric(
                "✨ Overall Score",
                f"{score}/100"
            )

            st.progress(
                min(max(float(score) / 100, 0), 1)
            )

            st.divider()

            st.subheader("📊 Score Breakdown")

            df = pd.DataFrame(
                list(breakdown.items()),
                columns=["Category", "Score"]
            )

            st.bar_chart(
                df.set_index("Category")
            )

            st.subheader("✨ Improvement Suggestions")

            if suggestions:

                for suggestion in suggestions:
                    st.warning(f"💜 {suggestion}")

            else:

                st.success(
                    "All evaluated sections are present! 💜"
                )

            st.divider()

            st.subheader("📄 Download Your Resume Report")

            pdf_report = generate_report(
                score,
                skills,
                breakdown,
                suggestions
            )

            st.download_button(
                label="💜 Download PDF Report",
                data=pdf_report,
                file_name="Resume_Analysis_Report.pdf",
                mime="application/pdf"
            )


    # WHEN NO RESUME IS UPLOADED

    else:

        st.info("💜 Upload your PDF resume to get started.")

        st.divider()

        st.subheader("✨ What Can Resume Studio Do?")

        col1, col2, col3 = st.columns(3)

        col1.info(
            "📄 Resume Analysis\n\nExtract information from your resume."
        )

        col2.info(
            "✧ Skills Detection\n\nIdentify your technical skills."
        )

        col3.info(
            "◈ Job Matching\n\nCompare your resume with job requirements."
        )

        st.divider()

        st.markdown(
            "<center>Made with 💜 using Python and Streamlit</center>",
            unsafe_allow_html=True
        )
