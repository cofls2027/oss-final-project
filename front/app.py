import streamlit as st
import requests

st.title("🎓 나에게 맞는 학습 성향 및 추천 앱")
st.write("몇 가지 질문에 답하면 딱 맞는 개발/학습 스타일을 추천해 드립니다.")

# 1. 사용자 입력 받기
name = st.text_input("이름을 입력하세요:", "이채린")
mbti = st.text_input("MBTI를 입력하세요:", "ESTP")
study_time = st.slider("하루 평균 집중 가능 시간(시간):", 1, 12, 4)
preference = st.selectbox("선호하는 학습 형태:", ["이론 및 개념 공부", "프로젝트 중심", "코드 리뷰 및 스터디"])

# 2. 추천 버튼
if st.button("추천 결과 보기"):
    # FastAPI 백엔드 주소 (로컬 테스트용 -> EC2 배포 시 EC2의 퍼블릭 IP로 변경)
    # 예: BACKEND_URL = "http://<YOUR_EC2_IP>:8000/recommend"
    BACKEND_URL = "http://back:8000/recommend" 
    
    payload = {
        "name": name,
        "mbti": mbti,
        "study_time": study_time,
        "preference": preference
    }
    
    try:
        # 3. FastAPI에 요청 보내기
        response = requests.post(BACKEND_URL, json=payload)
        
        if response.status_code == 200:
            result = response.json()
            
            # 4. 응답 결과 화면에 표시
            st.success(f"🎉 {result['user_name']}님의 추천 결과!")
            st.subheader(f"유형: {result['recommend_type']}")
            st.info(result['description'])
        else:
            st.error("백엔드 서버 연동에 실패했습니다.")
    except Exception as e:
        st.error(f"서버에 연결할 수 없습니다: {e}")