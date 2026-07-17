import streamlit as st
from streamlit_option_menu import option_menu

# =============================
# CẤU HÌNH TRANG
# =============================
st.set_page_config(
    page_title="SmartLoan AI",
    page_icon="🏦",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =============================
# CSS
# =============================
st.markdown("""
<style>

.main{
    background-color:#F6F8FC;
}

h1,h2,h3{
    color:#0F4C81;
}

.block-container{
    padding-top:2rem;
}

div[data-testid="metric-container"]{
    background:white;
    border-radius:15px;
    padding:15px;
    box-shadow:0px 3px 10px rgba(0,0,0,0.08);
}

.sidebar .sidebar-content{
    background:#0F4C81;
}

</style>
""", unsafe_allow_html=True)

# =============================
# SIDEBAR
# =============================

with st.sidebar:

    st.image(
        "https://cdn-icons-png.flaticon.com/512/3135/3135706.png",
        width=100
    )

    st.markdown("# 🏦 SmartLoan AI")
    st.caption("Hệ thống thẩm định tín dụng cá nhân")

    selected = option_menu(
        menu_title="Menu",
        options=[
            "Trang chủ",
            "Dashboard",
            "Khách hàng",
            "Khoản vay",
            "Thu nhập",
            "TSĐB",
            "Phân tích",
            "AI Decision",
            "Báo cáo"
        ],
        icons=[
            "house",
            "speedometer2",
            "person",
            "cash-stack",
            "wallet2",
            "building",
            "graph-up-arrow",
            "robot",
            "file-earmark-text"
        ],
        default_index=0
    )

# =============================
# HEADER
# =============================

st.title("🏦 SmartLoan AI")
st.subheader("Hệ thống thẩm định tín dụng cá nhân")

st.markdown("---")

# =============================
# HERO
# =============================

left, right = st.columns([2,1])

with left:

    st.markdown("""
### 🎯 Giới thiệu

SmartLoan AI là hệ thống hỗ trợ ngân hàng đánh giá hồ sơ vay vốn
dành cho khách hàng cá nhân.

### Chức năng

✅ Phân tích hồ sơ khách hàng

✅ Tính khoản trả góp (EMI)

✅ Tính DTI

✅ Tính LTV/LAV

✅ Chấm điểm tín dụng

✅ Đánh giá rủi ro

✅ Đề xuất quyết định cho vay

✅ Xuất báo cáo PDF
""")

with right:

    st.info("""
📌 Phiên bản

SmartLoan AI v1.0

Công nghệ

• Streamlit

• Plotly

• Pandas

• Python

• GitHub
""")

# =============================
# THỐNG KÊ
# =============================

st.markdown("## 📊 Tổng quan")

c1, c2, c3, c4 = st.columns(4)

c1.metric("Khách hàng", "124", "+8")
c2.metric("Được duyệt", "87", "+5")
c3.metric("Từ chối", "37", "-2")
c4.metric("Tỷ lệ duyệt", "70%", "+2%")

st.markdown("---")

# =============================
# MODULE
# =============================

st.markdown("## 🚀 Các Module")

a, b, c = st.columns(3)

with a:
    st.success("""
👤 Hồ sơ khách hàng

- Thông tin cá nhân
- Nghề nghiệp
- CIC
- Người phụ thuộc
""")

with b:
    st.warning("""
💰 Khoản vay

- Số tiền vay
- Lãi suất
- Thời hạn
- EMI
""")

with c:
    st.info("""
🤖 AI

- Credit Score

- Risk Level

- Loan Decision
""")

st.markdown("---")

# =============================
# QUY TRÌNH
# =============================

st.markdown("## 🔄 Quy trình thẩm định")

st.markdown("""
1️⃣ Nhập thông tin khách hàng

⬇

2️⃣ Nhập khoản vay

⬇

3️⃣ Tính DTI & LTV

⬇

4️⃣ Chấm điểm tín dụng

⬇

5️⃣ AI đánh giá

⬇

6️⃣ Quyết định cho vay

⬇

7️⃣ Xuất báo cáo PDF
""")

st.markdown("---")

st.success("✅ Chọn một chức năng ở thanh bên trái để bắt đầu.")
