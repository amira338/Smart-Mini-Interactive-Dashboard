import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Smart Dashboard",
    page_icon="📊",
    layout="wide"
)

# ================= DESIGN =================
st.markdown("""
    <style>
    .stApp {
        background: #f6f8ff;
    }

    .title {
        font-size: 38px;
        font-weight: bold;
        color: #2f3e9e;
    }

    .subtitle {
        color: gray;
        margin-bottom: 20px;
    }

    .card {
        background: white;
        padding: 15px;
        border-radius: 14px;
        box-shadow: 0 6px 20px rgba(0,0,0,0.08);
    }
    </style>
""", unsafe_allow_html=True)

# ================= HEADER =================
st.markdown('<div class="title">📊 Smart Interactive Dashboard</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Full Streamlit Demo with Inputs, Controls & Data</div>', unsafe_allow_html=True)

# ================= SESSION STATE =================
if "count" not in st.session_state:
    st.session_state.count = 0

# ================= SIDEBAR =================
st.sidebar.title("⚙️ Controls")

page = st.sidebar.radio(
    "Go to:",
    ["Input Demo", "Data Analysis", "File Upload"]
)

# ================= PAGE 1: INPUTS =================
if page == "Input Demo":

    st.subheader("🧠 User Inputs")

    name = st.text_input("Enter your name")
    age = st.number_input("Enter your age", 0, 100, 20)

    gender = st.radio("Gender", ["Male", "Female"])

    rating = st.slider("Rate this app", 0, 10, 5)

    if st.button("Submit Info"):
        st.success("Data Saved!")
        st.write(f"Name: {name}")
        st.write(f"Age: {age}")
        st.write(f"Gender: {gender}")
        st.write(f"Rating: {rating}/10")

    st.markdown("---")

    st.subheader("🔢 Counter (Session State)")

    if st.button("Increment Counter"):
        st.session_state.count += 1

    st.write("Counter Value:", st.session_state.count)

# ================= PAGE 2: DATA =================
elif page == "Data Analysis":

    st.subheader("📊 Sample Data Analysis")

    df = pd.DataFrame({
        "Name": ["Ali", "Sara", "Omar", "Lina"],
        "Age": [22, 21, 23, 24],
        "Score": [85, 90, 78, 92]
    })

    st.dataframe(df)

    st.markdown("---")

    st.write("📌 Basic Stats")
    st.write(df.describe())

    st.write("📌 Max Score")
    st.success(df["Score"].max())

# ================= PAGE 3: FILE UPLOAD =================
elif page == "File Upload":

    st.subheader("📂 Upload Your Data")

    uploaded_file = st.file_uploader("Upload CSV", type=["csv"])

    show_sample = st.checkbox("Show sample data instead")

    if uploaded_file is not None:
        df = pd.read_csv(uploaded_file)
        st.success("File Loaded Successfully!")

    elif show_sample:
        df = pd.DataFrame({
            "Product": ["A", "B", "C"],
            "Price": [100, 200, 150],
            "Stock": [10, 5, 8]
        })
    else:
        df = None

    if df is not None:

        st.dataframe(df)

        st.markdown("---")

        st.write("📌 Shape of Data")
        st.write(df.shape)

        st.write("📌 Missing Values")
        st.write(df.isnull().sum().sum())

# ================= FOOTER =================
st.markdown("---")
st.markdown("### ✨ Made by Amira")