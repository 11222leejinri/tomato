import streamlit as st
import pandas as pd
import joblib

# 페이지 설정
st.set_page_config(
    page_title="토마토 착과율 예측",
    page_icon="🍅",
    layout="centered"
)

# CSS 스타일 꾸미기
st.markdown("""
<style>
/* 전체 배경 */
.stApp {
    background: linear-gradient(to bottom, #ffe5e5, #fff5f5);
}

/* 제목 */
.title {
    text-align: center;
    color: #c62828;
    font-size: 42px;
    font-weight: bold;
}

/* 설명 텍스트 */
.subtitle {
    text-align: center;
    color: #7f1d1d;
    font-size: 18px;
    margin-bottom: 20px;
}

/* 카드 박스 */
.card {
    background-color: white;
    padding: 30px;
    border-radius: 20px;
    box-shadow: 0px 4px 20px rgba(200, 0, 0, 0.15);
    border: 2px solid #ffcccc;
}

/* 버튼 */
div.stButton > button {
    background-color: #d32f2f;
    color: white;
    border-radius: 12px;
    border: none;
    padding: 10px 24px;
    font-size: 18px;
    font-weight: bold;
    width: 100%;
    transition: 0.3s;
}

div.stButton > button:hover {
    background-color: #b71c1c;
    transform: scale(1.02);
}

/* 결과 박스 */
.result-box {
    background: #ffebee;
    border-left: 8px solid #d32f2f;
    padding: 20px;
    border-radius: 12px;
    text-align: center;
    font-size: 28px;
    font-weight: bold;
    color: #b71c1c;
    margin-top: 20px;
}
</style>
""", unsafe_allow_html=True)

# 모델 불러오기
rf_model = joblib.load("tomato_model.pkl")

# 제목
st.markdown('<p class="title">🍅 토마토 착과율 예측 프로그램 🍅</p>', unsafe_allow_html=True)
st.markdown(
    '<p class="subtitle">온도와 습도를 입력하면 예상 착과율을 알려드려요!</p>',
    unsafe_allow_html=True
)

# 카드 시작
st.markdown('<div class="card">', unsafe_allow_html=True)

# 입력 UI
temp = st.number_input(
    "🌡️ 내부온도 입력 (°C)",
    min_value=-50.0,
    max_value=100.0,
    value=25.0
)

humidity = st.number_input(
    "💧 내부습도 입력 (%)",
    min_value=0.0,
    max_value=100.0,
    value=50.0
)

soil_temp = st.number_input(
    "🌱 지온 입력 (°C)",
    min_value=-50.0,
    max_value=100.0,
    value=20.0
)

# 예측 버튼
if st.button("🍅 착과율 예측하기"):
    input_data = pd.DataFrame(
        [[temp, humidity, soil_temp]],
        columns=['내부온도', '내부습도', '지온']
    )

    predicted = rf_model.predict(input_data)

    st.markdown(
        f"""
        <div class="result-box">
            🍅 예측 착과율 <br>
            {predicted[0]:.1f}%
        </div>
        """,
        unsafe_allow_html=True
    )

st.markdown('</div>', unsafe_allow_html=True)