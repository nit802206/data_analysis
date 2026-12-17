
import sqlite3
import hashlib
import streamlit as st
import pandas as pd
import plotly.express as px

# --------------------------------
# 1. PAGE SETTINGS
# --------------------------------

st.set_page_config(
    page_title="BHARAT BI ANALYTICS",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --------------------------------
# 2. PROFESSIONAL CSS DESIGN
# --------------------------------

st.markdown("""
<style>
.stApp {
    background: #f4f7fc;
}

[data-testid="stSidebar"] {
    background: #10243e;
}

[data-testid="stSidebar"] * {
    color: white !important;
}

.main-title {
    font-size: 30px;
    font-weight: 800;
    color: #142d4e;
}

.subtitle {
    color: #738198;
    font-size: 14px;
}

.kpi-card {
    background: white;
    padding: 22px;
    border-radius: 14px;
    border: 1px solid #e7edf5;
    box-shadow: 0 3px 12px rgba(30,50,80,0.04);
}

.kpi-label {
    color: #718096;
    font-size: 14px;
}

.kpi-value {
    color: #142d4e;
    font-size: 27px;
    font-weight: 800;
    margin-top: 8px;
}

.section-title {
    color: #142d4e;
    font-size: 19px;
    font-weight: 700;
}

div[data-testid="stMetric"] {
    background: white;
    border: 1px solid #e7edf5;
    padding: 17px;
    border-radius: 12px;
}
</style>
""", unsafe_allow_html=True)

# --------------------------------

# BHARAT LOGIN SYSTEM

# BHARAT ADMIN PANEL

if st.session_state.get("role") == "admin":

    if st.sidebar.button("👑 Admin Panel"):
        st.session_state.show_admin = True

    if st.session_state.get("show_admin", False):

        st.title("👑 BHARAT ADMIN PANEL")
        st.write("User Management System")

        admin_conn = sqlite3.connect("bharat_users.db")

        total_users = admin_conn.execute(
            "SELECT COUNT(*) FROM users"
        ).fetchone()[0]

        admin_count = admin_conn.execute(
            "SELECT COUNT(*) FROM users WHERE role='admin'"
        ).fetchone()[0]

        col1, col2 = st.columns(2)

        col1.metric("TOTAL USERS", total_users)
        col2.metric("TOTAL ADMINS", admin_count)

        st.subheader("Registered Users")

        users = admin_conn.execute("""
            SELECT fullname, email, username, role
            FROM users
            ORDER BY id DESC
        """).fetchall()

        
        st.dataframe(
    users,
    use_container_width=True
)

        admin_conn.close()

        if st.button("Back to Dashboard"):
            st.session_state.show_admin = False
            st.rerun()

        st.stop()



# BHARAT LOGIN & SIGNUP SYSTEM

conn = sqlite3.connect("bharat_users.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    fullname TEXT NOT NULL,
    email TEXT UNIQUE NOT NULL,
    username TEXT UNIQUE NOT NULL,
    password TEXT NOT NULL
)
""")
conn.commit()

# ADD USER ROLE SYSTEM

cursor.execute("PRAGMA table_info(users)")
columns = [row[1] for row in cursor.fetchall()]

if "role" not in columns:
    cursor.execute(
        "ALTER TABLE users ADD COLUMN role TEXT DEFAULT 'user'"
    )

# Make your existing account Admin
cursor.execute(
    "UPDATE users SET role='admin' WHERE username=?",
    ("bharatadmin",)
)

conn.commit()


def hash_password(password):
    return hashlib.sha256(
        password.encode()
    ).hexdigest()

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if not st.session_state.logged_in:

    st.markdown(
        "<h1 style='text-align:center;color:#12345a'>"
        "🇮🇳 BHARAT BI ANALYTICS</h1>",
        unsafe_allow_html=True
    )

    st.markdown(
        "<p style='text-align:center'>Business Intelligence Software</p>",
        unsafe_allow_html=True
    )

    tab1, tab2 = st.tabs(["Login", "Create Account"])

    with tab1:
        st.subheader("Welcome Back")

        with st.form("login_form"):
            username = st.text_input("Username")
            password = st.text_input("Password", type="password")
            login = st.form_submit_button("LOGIN")

            if login:
                cursor.execute(
                    "SELECT * FROM users WHERE username=? AND password=?",
                    (username, hash_password(password))
                )
                user = cursor.fetchone()

                
                if user:
                    st.session_state.logged_in = True
                    st.session_state.username = username
                    st.session_state.role = user[5]
                    st.rerun()




                else:
                    st.error("Invalid Username or Password")

    with tab2:
        st.subheader("Create Your Account")

        with st.form("signup_form"):
            fullname = st.text_input("Full Name")
            email = st.text_input("Email Address")
            new_username = st.text_input("Create Username")
            new_password = st.text_input("Create Password", type="password")
            confirm_password = st.text_input("Confirm Password", type="password")

            signup = st.form_submit_button("CREATE ACCOUNT")

            if signup:
                if not all([fullname, email, new_username, new_password, confirm_password]):
                    st.error("Please fill all fields")

                elif new_password != confirm_password:
                    st.error("Passwords do not match")

                elif len(new_password) < 8:
                    st.error("Password must be at least 8 characters")

                else:
                    try:
                        cursor.execute(
                            """INSERT INTO users
                            (fullname, email, username, password)
                            VALUES (?, ?, ?, ?)""",
                            (
                                fullname.strip(),
                                email.strip().lower(),
                                new_username.strip(),
                                hash_password(new_password)
                            )
                        )
                        conn.commit()
                        st.success("Account Created! Please Login.")

                    except sqlite3.IntegrityError:
                        st.error("Email or Username already exists")

    conn.close()
    st.stop()

conn.close()

# 3. SAMPLE DATA
# --------------------------------

sample = pd.DataFrame({
    "Date": pd.date_range(
        start="2026-01-01",
        periods=12,
        freq="MS"
    ),
    "Customer": [
        "Rahul", "Amit", "Priya", "Neha",
        "Rohit", "Anjali", "Vikas", "Pooja",
        "Karan", "Sneha", "Ravi", "Simran"
    ],
    "Category": [
        "Laptop", "Mobile", "Laptop", "Tablet",
        "Mobile", "Tablet", "Laptop", "Mobile",
        "Tablet", "Laptop", "Mobile", "Laptop"
    ],
    "Sales": [
        50000, 25000, 65000, 18000,
        30000, 22000, 70000, 28000,
        15000, 55000, 35000, 60000
    ],
    "Profit": [
        8000, 4000, 12000, 3000,
        5000, 3500, 14000, 4500,
        2500, 10000, 6000, 11000
    ]
})

# --------------------------------
# 4. SIDEBAR
# --------------------------------

st.sidebar.markdown(
    "<h2>📊 BHARAT BI ANALYTICS</h2>",
    unsafe_allow_html=True
)

st.sidebar.caption("BUSINESS INTELLIGENCE")

if st.sidebar.button("🚪 Logout"):
    st.session_state.logged_in = False
    st.rerun()


page = st.sidebar.radio(
    "MAIN MENU",
    [
        "Dashboard",
        "Data Explorer",
        "About Software"
    ]
)

st.sidebar.divider()

uploaded_file = st.sidebar.file_uploader(
    "Upload CSV / Excel",
    type=["csv", "xlsx"]
)

# --------------------------------
# 5. LOAD DATA
# --------------------------------

try:
    if uploaded_file is not None:
        if uploaded_file.name.lower().endswith(".csv"):
            df = pd.read_csv(uploaded_file)
        else:
            df = pd.read_excel(uploaded_file)
    else:
        df = sample.copy()

except Exception as e:
    st.error(f"File Error: {e}")
    st.stop()

if df.empty:
    st.warning("Your file is empty.")
    st.stop()

numeric_cols = df.select_dtypes(
    include="number"
).columns.tolist()

category_cols = df.select_dtypes(
    include=["object", "category"]
).columns.tolist()

# --------------------------------
# 6. DASHBOARD PAGE
# --------------------------------

if page == "Dashboard":

    st.markdown(
        '<div class="main-title">Business Overview</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">Monitor your business performance and analytics.</div>',
        unsafe_allow_html=True
    )

    st.write("")

    # Filters
    f1, f2 = st.columns(2)

    with f1:
        if category_cols:
            category = st.selectbox(
                "Filter by Category",
                ["All"] + category_cols
            )
        else:
            category = "All"

    with f2:
        if numeric_cols:
            metric = st.selectbox(
                "Select Main Metric",
                numeric_cols,
                index=0
            )
        else:
            st.error("No numeric columns found.")
            st.stop()

    filtered = df.copy()

    if category != "All":
        selected_value = st.selectbox(
            "Choose " + category,
            ["All"] + sorted(
                filtered[category].dropna().astype(str).unique().tolist()
            )
        )

        if selected_value != "All":
            filtered = filtered[
                filtered[category].astype(str) == selected_value
            ]

    # KPI CARDS
    total_sales = filtered[metric].sum()
    avg_sales = filtered[metric].mean()
    records = len(filtered)

    k1, k2, k3 = st.columns(3)

    k1.metric(
        "TOTAL " + metric.upper(),
        f"{total_sales:,.0f}"
    )

    k2.metric(
        "AVERAGE " + metric.upper(),
        f"{avg_sales:,.0f}"
    )

    k3.metric(
        "TOTAL RECORDS",
        f"{records:,}"
    )

    st.write("")
    st.divider()

    # CHARTS
    if category_cols:

        chart_category = st.selectbox(
            "Chart Category",
            category_cols
        )

        chart_data = (
            filtered.groupby(chart_category)[metric]
            .sum()
            .reset_index()
        )

        left, right = st.columns(2)

        with left:
            st.markdown(
                '<div class="section-title">Sales Analysis</div>',
                unsafe_allow_html=True
            )

            bar = px.bar(
                chart_data,
                x=chart_category,
                y=metric,
                color=chart_category,
                template="plotly_white"
            )

            bar.update_layout(
                showlegend=False,
                margin=dict(l=10, r=10, t=25, b=10)
            )

            st.plotly_chart(
                bar,
                use_container_width=True
            )

        with right:
            st.markdown(
                '<div class="section-title">Category Distribution</div>',
                unsafe_allow_html=True
            )

            pie = px.pie(
                chart_data,
                names=chart_category,
                values=metric,
                hole=0.55
            )

            pie.update_layout(
                margin=dict(l=10, r=10, t=25, b=10)
            )

            st.plotly_chart(
                pie,
                use_container_width=True
            )

    # TABLE
    st.divider()

    st.markdown(
        '<div class="section-title">Business Data Table</div>',
        unsafe_allow_html=True
    )

    st.dataframe(
        filtered,
        use_container_width=True,
        hide_index=True
    )

    csv = filtered.to_csv(index=False).encode("utf-8")

    st.download_button(
        "⬇ Download CSV Report",
        data=csv,
        file_name="my_bi_report.csv",
        mime="text/csv"
    )

# --------------------------------
# 7. DATA EXPLORER
# --------------------------------

elif page == "Data Explorer":

    st.title("📁 Data Explorer")

    st.write("Explore your uploaded business data.")

    st.metric("Total Rows", len(df))
    st.metric("Total Columns", len(df.columns))

    st.subheader("Data Preview")

    st.dataframe(
        df,
        use_container_width=True
    )

    st.subheader("Data Information")

    info = pd.DataFrame({
        "Column": df.columns,
        "Data Type": df.dtypes.astype(str).values,
        "Missing Values": df.isna().sum().values
    })

    st.dataframe(
        info,
        use_container_width=True,
        hide_index=True
    )

# --------------------------------
# 8. ABOUT SOFTWARE
# --------------------------------

elif page == "About Software":

    st.title("About BHARAT BI ANALYTICS")

    st.markdown("""
    ### Our Software

    BHARAT BI ANALYTICS is an independent
    Business Intelligence application.

    **Features**

    - CSV and Excel Upload
    - Business Analytics
    - KPI Cards
    - Interactive Charts
    - Data Explorer
    - Data Filtering
    - CSV Report Download

    **Version:** 2.0
    **Platform:** Web Application
    """)
