"""
A 파트: 노트북 추천 AI

역할:
- Streamlit이나 다른 코드로부터 사용자 정보를 dict로 전달받음
- OpenAI API를 호출하여 노트북 추천 결과를 생성
- 결과를 JSON 문자열 형태로 반환

❗ 중요:
- 이 파일은 절대 input()이나 print()를 사용하지 않는다
- 오직 함수 호출로만 동작한다
"""

from dotenv import load_dotenv
import os
import json
import re
from openai import OpenAI

# 1️⃣ .env 파일에서 API Key 로드
load_dotenv()

# 2️⃣ OpenAI 클라이언트 생성
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


def recommend_laptop(user_profile: dict) -> dict:
    """
    사용자 프로필을 받아 노트북 추천 결과를 반환한다.

    user_profile 예시:
    {
        "purpose": "휴대용",
        "usage": "사무",
        "budget": "150"
    }
    """

    # 3️⃣ 사용자 정보 꺼내기
    purpose = user_profile["purpose"]
    usage = user_profile["usage"]
    budget = user_profile["budget"]

    # 4️⃣ GPT에게 전달할 프롬프트 구성
    # JSON 형식으로만 출력하도록 강제하는 것이 핵심
    prompt = f"""
    너는 노트북 전문 판매 상담원이다.

    아래 조건에 맞는 노트북 **1개만** 추천하라.
    반드시 JSON 형식으로만 출력하라.
    설명 문장이나 추가 텍스트는 절대 포함하지 마라.

    출력 형식:
    {{
      "recommended_model": "",
      "target_user": "",
      "key_strengths": [],
      "spec_summary": {{}}
    }}

    [사용자 조건]
    - 사용 목적: {purpose}
    - 용도: {usage}
    - 예산: {budget}만원 이하
    """

    # 5️⃣ OpenAI API 호출
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "너는 노트북 쇼핑 전문 어드바이저다."},
            {"role": "user", "content": prompt}
        ],
        temperature=0.7
    )

    # 6️⃣ GPT가 생성한 텍스트 결과
    raw_text = response.choices[0].message.content

    # 7️⃣ JSON 부분만 추출 (GPT가 실수로 앞뒤에 문장 붙일 수도 있음)
    match = re.search(r"\{[\s\S]*\}", raw_text)
    if not match:
        raise ValueError("A 파트: JSON 형식을 찾을 수 없습니다.")

    # 8️⃣ JSON 문자열 → Python dict 변환
    recommendation = json.loads(match.group())

    # 9️⃣ 최종 추천 결과 반환
    return recommendation
