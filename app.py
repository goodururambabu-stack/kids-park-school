import streamlit as st
from pathlib import Path

st.set_page_config(
    page_title="Kids Park School | Kothagudem",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="collapsed",
)

ROOT = Path(__file__).parent
IMG = ROOT / "images"

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Baloo+2:wght@400;500;600;700;800&family=Poppins:wght@400;500;600;700;800&display=swap');
html, body, [class*="css"] { font-family: 'Poppins', sans-serif; }
.stApp { background: #f7fbff; color: #18324b; }
.block-container { padding-top: 1.2rem; max-width: 1180px; }
.hero { padding: 3.1rem 2.6rem; border-radius: 28px; color: white;
        background: linear-gradient(115deg, #123c69 0%, #176b87 55%, #20a58a 100%); }
.hero h1 { color: white; font-size: clamp(2.4rem, 5vw, 4.2rem); line-height: 1.05; margin-bottom: .5rem; }
.hero p { color: #e9f7ff; font-size: 1.1rem; max-width: 680px; }
.pill { display:inline-block; background:#ffffff25; padding:.45rem .9rem; border-radius:99px; margin:.2rem .25rem .8rem 0; font-size:.85rem; }
.section-title { color:#123c69; font-size:2rem; font-weight:800; margin:1.5rem 0 .25rem; }
.sub { color:#60758a; margin-bottom:1.2rem; }
.feature { background:white; padding:1.15rem; border-radius:18px; border:1px solid #e4edf5; min-height:150px; box-shadow:0 5px 18px #123c690d; }
.feature h3 { color:#123c69; margin:.3rem 0; font-size:1.08rem; }
.feature p { color:#62758a; font-size:.92rem; }
.callout { background:#e9f7f3; border-left:5px solid #20a58a; padding:1.2rem 1.4rem; border-radius:12px; }
.footer { background:#123c69; color:white; padding:1.5rem; border-radius:18px; text-align:center; }
div.stButton > button { background:#ffb703; color:#18324b; border:0; border-radius:12px; font-weight:700; padding:.65rem 1.2rem; }
a { text-decoration:none !important; }
</style>
""", unsafe_allow_html=True)

def section(title, subtitle=""):
    st.markdown(f'<div class="section-title">{title}</div><div class="sub">{subtitle}</div>', unsafe_allow_html=True)

def image(name, caption, width=None):
    path = IMG / name
    if path.exists():
        st.image(str(path), caption=caption, use_container_width=(width is None))
    else:
        st.info(caption)

# Navigation
n1, n2, n3, n4, n5 = st.columns([2.4,1,1,1,1])
with n1:
    st.markdown("### 🎓 KIDS PARK SCHOOL")
with n2: st.markdown("[About](#about)")
with n3: st.markdown("[Facilities](#facilities)")
with n4: st.markdown("[Activities](#activities)")
with n5: st.markdown("[Contact](#contact)")

st.markdown("""
<div class="hero">
  <span class="pill">📍 New Gollagudem, Kothagudem</span>
  <span class="pill">📚 English Medium</span>
  <h1>Small Steps.<br>Bright Futures.</h1>
  <p>A caring learning environment where children build knowledge, confidence, creativity and good values.</p>
  <p><b>Admissions Enquiry</b> — Connect with our school team to learn more.</p>
</div>
""", unsafe_allow_html=True)

st.write("")
a,b,c = st.columns(3)
for col, icon, title, desc in [
    (a,"👩‍🏫","Guided Learning","Supportive, well-trained teachers."),
    (b,"🏆","Beyond the Classroom","Science, sports and cultural participation."),
    (c,"🚌","Convenient Transport","School bus facility for nearby areas."),
]:
    with col:
        st.markdown(f'<div class="feature"><div style="font-size:2rem">{icon}</div><h3>{title}</h3><p>{desc}</p></div>', unsafe_allow_html=True)

st.markdown('<div id="about"></div>', unsafe_allow_html=True)
section("Welcome to Kids Park School", "Learning with care, discipline and opportunities to grow.")
left, right = st.columns([1.05,1])
with left:
    st.markdown("""
    Kids Park School, located at **New Gollagudem, Kothagudem**, aims to make every child's school journey meaningful.

    Our focus is on strong learning foundations, personal attention, participation and the all-round development of students.

    **Correspondent:** Sri Ramisetty Venkateswara Rao  
    *Retired Government Headmaster*
    """)
    st.markdown('<div class="callout"><b>Our belief</b><br>Every child has potential. The right guidance and encouragement help that potential shine.</div>', unsafe_allow_html=True)
with right:
    image("school_entrance.svg", "School entrance illustration — replace with your school's actual photograph")

st.markdown('<div id="facilities"></div>', unsafe_allow_html=True)
section("Facilities for a better school experience", "A supportive environment for learning, activity and confidence.")
facilities = [
    ("📚","Learning-focused classrooms","A welcoming environment for everyday learning."),
    ("🚌","Bus facility","Transport facility for students in nearby areas. Confirm route availability with the school."),
    ("⚽","Playground","Space for physical activity, games and outdoor play."),
    ("🏃","Physical Education","A PE teacher to encourage fitness, teamwork and sports participation."),
    ("👩‍🏫","Well-trained teachers","Teachers who guide and encourage students in their learning."),
    ("🧪","Activity-based learning","Opportunities to explore, ask questions and learn by doing."),
]
cols = st.columns(3)
for i,(icon,title,desc) in enumerate(facilities):
    with cols[i%3]:
        st.markdown(f'<div class="feature"><div style="font-size:1.8rem">{icon}</div><h3>{title}</h3><p>{desc}</p></div>', unsafe_allow_html=True)
    if i in (2,): st.write("")

st.markdown('<div id="activities"></div>', unsafe_allow_html=True)
section("Learning beyond textbooks", "Students get opportunities to participate, discover talents and celebrate achievement.")
activities = [
    ("science_fair.svg","Science fairs","Students have participated in science fairs and received certificates."),
    ("sports.svg","Sports & games","Sports participation encourages fitness, teamwork and discipline. Students have received certificates."),
    ("culture.svg","Cultural activities","Cultural programmes help children express creativity and confidence. Students have received certificates."),
]
cols = st.columns(3)
for col,(file,title,desc) in zip(cols,activities):
    with col:
        image(file,title)
        st.markdown(f"**{title}**")
        st.write(desc)

st.markdown('<div id="contact"></div>', unsafe_allow_html=True)
section("Plan a visit. Discover the difference.", "Contact the school to ask about admissions, classes, fees, timings and bus routes.")
l,r = st.columns([1,1])
with l:
    st.markdown("""
    **Kids Park School**  
    New Gollagudem, Kothagudem

    **Correspondent:** Sri Ramisetty Venkateswara Rao  
    Retired Government Headmaster

    **Admissions:** Please contact the school directly for the latest details.
    """)
with r:
    with st.form("enquiry_form"):
        st.markdown("#### Send an enquiry")
        parent = st.text_input("Parent / Guardian name")
        phone = st.text_input("Mobile number")
        student = st.text_input("Student name")
        grade = st.selectbox("Admission for class", ["Select class","Nursery","LKG","UKG","Class 1","Class 2","Class 3","Class 4","Class 5","Class 6","Class 7","Class 8"])
        message = st.text_area("Your question (optional)")
        submitted = st.form_submit_button("Submit enquiry")
        if submitted:
            if not parent.strip() or not phone.strip():
                st.error("Please enter parent name and mobile number.")
            else:
                st.success("Thank you! Your enquiry details are shown below. Connect this form to email or Google Sheets to receive submissions.")
                st.write({"Parent":parent,"Mobile":phone,"Student":student,"Class":grade,"Message":message})

st.markdown("""
<div class="footer">
  <h3>Kids Park School</h3>
  <p>New Gollagudem, Kothagudem</p>
  <p>Guiding young minds towards a brighter tomorrow.</p>
</div>
""", unsafe_allow_html=True)

st.caption("Website content template. Please replace the illustrations with genuine school photographs and verify all school details before publishing.")
