from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# Streamlit에서 보낼 데이터 구조 정의
class UserInput(BaseModel):
    name: str
    mbti: str
    study_time: int
    preference: str

@app.post("/recommend")
def get_recommendation(data: UserInput):
    # 간단하고 논리적인 규칙 기반 추천 로직
    if "E" in data.mbti.upper() and data.preference == "프로젝트 중심":
        recommend_type = "해커톤 마스터형"
        desc = f"{data.name}님은 협업과 실전 구현에 강한 타입입니다. 오픈소스 기여나 팀 프로젝트 중심의 랩실을 추천합니다!"
    elif "I" in data.mbti.upper() and data.study_time >= 6:
        recommend_type = "심도 있는 연구원형"
        desc = f"{data.name}님은 혼자 집중하는 시간에 강합니다. 이론 및 알고리즘 깊이 있게 탐구하는 방향을 추천합니다."
    else:
        recommend_type = "밸런스형 개발자"
        desc = f"{data.name}님은 계획적인 학습과 꾸준한 성장이 돋보입니다. 정기적인 스터디 참여를 추천합니다."

    return {
        "user_name": data.name,
        "recommend_type": recommend_type,
        "description": desc
    }