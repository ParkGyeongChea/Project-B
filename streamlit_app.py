import streamlit as st

from a_laptop_recommender import recommend_laptop
from b_video_ad_service import generate_video_ad

st.title("SNS 광고 영상 생성기")

st.write("사용자 조건을 입력하면 노트북 추천과 광고 시나리오를 생성합니다.")

# 사용자 입력 UI
purpose = st.text_input("사용 목적", "휴대용")
usage = st.text_input("주요 용도", "사무")
budget = st.text_input("예산 (만원)", "150")

if st.button("광고 영상 생성"):
    # 1️⃣ 사용자 프로필 dict 생성
    ...
    st.subheader("🎵 배경 음악")
    st.audio("Spring_Migration.mp3")
    user_profile = {
        "purpose": purpose,
        "usage": usage,
        "budget": budget
    }

    # 2️⃣ A 파트 실행
    recommendation = recommend_laptop(user_profile)

    # 3️⃣ B 파트 실행
    video_ad = generate_video_ad(recommendation)

    # 4️⃣ 결과 출력
    st.subheader("🎬 광고 영상 시나리오")

    st.write(f"영상 길이: {video_ad['video_duration']}")
    st.write(f"BGM 분위기: {video_ad['bgm_mood']}")

    for scene in video_ad["scenes"]:
        st.divider()
        st.subheader(scene["time"])
        st.write(scene["visual"])
        for line in scene["text"]:
            st.write(f"- {line}")
