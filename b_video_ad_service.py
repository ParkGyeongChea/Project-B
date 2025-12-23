"""
B 파트: 광고 영상 시나리오 생성 AI

역할:
- A 파트에서 받은 노트북 추천 결과(dict)를 입력으로 받음
- SNS 광고 영상 시나리오를 JSON 형태로 생성
"""

from dotenv import load_dotenv
import os
import json
import re
from openai import OpenAI

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


def load_prompt_template(path: str) -> str:
    with open(path, "r", encoding="utf-8") as f:
        return f.read()


def extract_json(text: str) -> str:
    match = re.search(r"\{[\s\S]*\}", text)
    if not match:
        raise ValueError("B 파트: JSON 형식을 찾을 수 없습니다.")
    return match.group()


def generate_video_ad(recommendation: dict) -> dict:
    """
    A 파트 추천 결과를 바탕으로 광고 영상 시나리오 생성
    """

    # 1️⃣ 프롬프트 템플릿 로드
    prompt_template = load_prompt_template("video_prompt.txt")

    # 2️⃣ 추천 정보 삽입
    prompt = prompt_template.format(
        recommended_model=recommendation["recommended_model"],
        target_user=recommendation["target_user"],
        key_strengths=", ".join(recommendation["key_strengths"]),
        spec_summary=", ".join(
            f"{k}: {v}" for k, v in recommendation["spec_summary"].items()
        )
    )

    # 3️⃣ OpenAI 호출
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "당신은 광고 영상 기획 전문가입니다."},
            {"role": "user", "content": prompt}
        ]
    )

    # 4️⃣ 결과 파싱
    raw_text = response.choices[0].message.content
    json_text = extract_json(raw_text)

    return json.loads(json_text)
