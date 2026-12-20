from pathlib import Path

import streamlit as st

st.set_page_config(
    page_title="Academic Portfolio | Dr. Nabeela Atoum",
    page_icon="🎓",
    layout="wide",
)

HERE = Path(__file__).parent
PHOTO = HERE / "profile.jpg"

# ---------- Styling ----------
st.markdown(
    """
    <style>
    .block-container {max-width: 1100px; padding-top: 2rem;}
    .subtitle {font-size: 1.15rem; color: #4a5568; margin-top: -0.6rem;}
    .tag {display:inline-block; background:#e6f0fa; color:#1f3864; border-radius:14px;
          padding:3px 12px; margin:3px 4px 3px 0; font-size:0.88rem;}
    .item-title {font-weight:600; font-size:1.05rem; margin-bottom:0;}
    .item-meta {color:#6b7280; font-size:0.92rem; margin-bottom:0.3rem;}
    </style>
    """,
    unsafe_allow_html=True,
)

# ---------- Header ----------
col_photo, col_info = st.columns([1, 2.4], gap="large")

with col_photo:
    if PHOTO.exists():
        st.image(str(PHOTO))

with col_info:
    st.title("Academic Portfolio – Dr. Nabeela Atoum")
    st.markdown(
        '<p class="subtitle">Ph.D. in Mathematics Curricula and Instruction – Yarmouk University | QRTA Diploma Scholar</p>',
        unsafe_allow_html=True,
    )
    st.write(
        "Mathematics educator with about 20 years of experience in school and "
        "university teaching in Jordan and Saudi Arabia. My work focuses on teacher "
        "professional development, the TPACK framework, algebraic thinking, and the "
        "use of technology and artificial intelligence in mathematics education."
    )
    st.markdown(
        "📧 nabeela8master@gmail.com &nbsp;|&nbsp; nabeela_master@yahoo.com  \n"
        "📞 UAE: +971 50 548 7988 &nbsp;|&nbsp; Jordan: +962 79 731 8140  \n"
        "🔗 ORCID: [0009-0007-0284-0555](https://orcid.org/0009-0007-0284-0555)"
    )

st.divider()

# ---------- Data ----------
EDUCATION = [
    ("Ph.D. in Mathematics Curricula and Instruction", "Yarmouk University, Jordan", "2023", "Very Good"),
    ("M.A. in Mathematics Curricula and Instruction", "Yarmouk University, Jordan", "2007", "Very Good"),
    ("B.Sc. in Mathematics", "The Hashemite University, Jordan", "2005", "Good"),
    ("General Secondary Certificate (Scientific Stream)", "Jordan", "2001", "Very Good – 84.3%"),
]

EXPERIENCE = [
    {
        "role": "Mathematics Teacher and Coordinator",
        "org": "Ministry of Education, Jerash Directorate of Education – Jordan",
        "years": "2006 – Present",
        "details": [],
    },
    {
        "role": "Mathematics Teacher – American Diploma Section",
        "org": "Riyadh Najd Schools – Saudi Arabia",
        "years": "2016 – 2017",
        "details": [
            "Professional development: Active Learning Strategies, Common Core Standards, "
            "Cooperative Learning, Curriculum Mapping, MAP Data Analysis, Differentiated "
            "Instruction, Curriculum Review, and ELEOT.",
        ],
    },
    {
        "role": "Lecturer of Mathematics and Statistics – Preparatory Year",
        "org": "King Saud University – Saudi Arabia",
        "years": "2013 – 2014",
        "details": ["Member of the final examinations invigilation committee."],
    },
    {
        "role": "Lecturer of Mathematics and Statistics – Preparatory Year",
        "org": "Princess Nourah bint Abdulrahman University – Saudi Arabia",
        "years": "2009 – 2014",
        "details": [
            "Prepared course reports – Deanship of Academic Affairs.",
            "Member of the results review committee – Deanship of Academic Affairs.",
            "Member of the exam-writing committee – Deanship of Academic Affairs.",
            "Member of the exam-writing committee – Academic Support Program for struggling students.",
        ],
    },
]

PUBLICATIONS = [
    {
        "title": "The Effect of Applying Strategies of Deep Learning-Based Instructional Design in "
                 "Enhancing Statistical Thinking of Primary Students in Jordan",
        "authors": "Otoum, N. A. R.",
        "year": "2026",
        "venue": "Zenodo (in Arabic)",
        "doi": "10.5281/zenodo.21244345",
    },
    {
        "title": "Effectiveness of Applying Deep Learning Strategies on Developing Dimensions of Algebraic "
                 "Proficiency within Adaptive Learning Systems (ALS) among 8th Grade Students in Jordan",
        "authors": "Otoum, N. A.",
        "year": "2026",
        "venue": "International Journal of Social Science and Education Research Studies",
        "doi": "10.5281/zenodo.19559474",
    },
    {
        "title": "The Effectiveness of Intelligent Learning Systems (ILS) in Improving Algebraic "
                 "Problem-Solving Skills among Secondary School Students in Jordan",
        "authors": "Otoum, N. A.",
        "year": "2026",
        "venue": "In Arabic",
        "doi": None,
    },
    {
        "title": "Analyzing Mathematics Teachers' Performance According to the Domains of Algebraic Thinking "
                 "in Light of Pedagogical Content Knowledge of Algebra",
        "authors": "Al-Zoubi, A. M., & Otoum, N. A.",
        "year": "2024",
        "venue": "Journal of Educational and Human Sciences, (41), 185–206 (in Arabic)",
        "doi": "10.33193/jeahs.41.2024.572",
    },
    {
        "title": "Improving Algebraic Thinking and Productive Desire among a Training Program "
                 "Based on (TPACK) Model in Jordan",
        "authors": "Otoum, N., & Alzoubi, A. M.",
        "year": "2024",
        "venue": "EIKI Journal of Effective Teaching Methods, 2(2)",
        "doi": "10.59652/jetm.v2i2.172",
    },
    {
        "title": "The Effect of a Training Program Based on the TPACK Model on Improving the "
                 "Pedagogical Knowledge of Basic-Stage Female Teachers in Jordan",
        "authors": "Al-Zoubi, A. M., & Otoum, N. A.",
        "year": "2024",
        "venue": "International Journal of Scientific Studies Publishing, 21(1), 68–90 (in Arabic)",
        "doi": "10.62690/ijssp3",
    },
    {
        "title": "The Effectiveness of a Training Program Based on the (TPACK) Model in Improving "
                 "the Productive Desire Among Primary School Teachers in Jordan",
        "authors": "Al-Zoabi, A., & Otoum, N.",
        "year": "2024",
        "venue": "International Journal of Educational Sciences and Arts, 3(2), 10–41",
        "doi": "10.59992/ijesa.2024.v3n2p1",
    },
    {
        "title": "The Effectiveness of a Training Program Based on the TPACK Model in Improving "
                 "the Algebraic Thinking of Middle-School Female Teachers",
        "authors": "Otoum, N. A.",
        "year": "2023",
        "venue": "Jerash University Journal for Research and Studies (in Arabic)",
        "doi": None,
    },
]

TRAINING = [
    "International Computer Driving Licence (ICDL)",
    "Intel Teach Program",
    "Training of Trainers (TOT) – Education Experts, Riyadh",
    "Applying the Seven Principles in Distinguished University Teaching – Al-Faisal International Academy",
    "SPSS Statistical Software Workshop – Al-Faisal International Academy",
    "Using Thinking Tools through Technology and the Internet",
    "Blackboard Learning Management System",
    "Designing Cartoon Characters – Graphic Design Dept., Princess Nourah University",
    "Speakers and Learners International",
    "How Mathematics Trains the Mind: Lessons from Classic Geometry, Information Theory and Mathematical Logic",
    "Calculus (1) – Edraak Platform",
    "Learning Bridges – Edraak Platform",
    "Developed Curricula (Collins)",
    "Professional Standards for Teacher Development and the Teacher Ranks System",
    "Outcome- and Concept-Based Learning",
    "Supporting Materials for Remedial Mathematics Instruction",
    "National Diagnostic Assessment Implementation Program",
    "Scientific Lecture: The Curriculum Question – An Exploratory Vision (Ifad Platform)",
]

CONFERENCES = [
    "Teacher Tech Summit 2022 (Attendance)",
    "International Education Forum – Riyadh",
    "14th Scientific Conference: Education and Sustainable Development – Leadership and "
    "Innovation, Faculty of Education, Yarmouk University",
]

INTERESTS = [
    "Writing and reviewing educational research",
    "Designing interactive educational programs",
    "Developing teacher training programs",
    "TPACK and technology integration",
    "AI in mathematics education",
    "Algebraic thinking",
]

# ---------- Tabs ----------
tabs = st.tabs(["🎓 Education", "💼 Experience", "📚 Publications", "🛠️ Training & Conferences", "✨ Interests"])

with tabs[0]:
    for degree, inst, year, grade in EDUCATION:
        st.markdown(f'<p class="item-title">{degree}</p>', unsafe_allow_html=True)
        st.markdown(f'<p class="item-meta">{inst} · {year} · Grade: {grade}</p>', unsafe_allow_html=True)

with tabs[1]:
    for job in EXPERIENCE:
        st.markdown(f'<p class="item-title">{job["role"]}</p>', unsafe_allow_html=True)
        st.markdown(f'<p class="item-meta">{job["org"]} · {job["years"]}</p>', unsafe_allow_html=True)
        for d in job["details"]:
            st.markdown(f"- {d}")
        st.write("")

with tabs[2]:
    for i, pub in enumerate(PUBLICATIONS, 1):
        st.markdown(f'<p class="item-title">{i}. {pub["title"]}</p>', unsafe_allow_html=True)
        meta = f'{pub["authors"]} ({pub["year"]}). {pub["venue"]}'
        if pub["doi"]:
            url = f'https://doi.org/{pub["doi"]}'
            meta += f' · <a href="{url}" target="_blank">doi:{pub["doi"]}</a>'
        st.markdown(f'<p class="item-meta">{meta}</p>', unsafe_allow_html=True)

with tabs[3]:
    c1, c2 = st.columns([1.6, 1], gap="large")
    with c1:
        st.subheader("Courses and Workshops")
        for t in TRAINING:
            st.markdown(f"- {t}")
    with c2:
        st.subheader("Conferences and Forums")
        for c in CONFERENCES:
            st.markdown(f"- {c}")

with tabs[4]:
    st.markdown("".join(f'<span class="tag">{x}</span>' for x in INTERESTS), unsafe_allow_html=True)

st.divider()
st.caption("© Dr. Nabeela Atoum · Academic Portfolio")
