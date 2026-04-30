import streamlit as st
import requests
import json

# 앱 헤더 설정
st.set_page_config(page_title="ASD 전문 소셜 스토리 생성기", layout="wide")

# BAREUN_AI API 설정 (예시 - 실제 사용 시 해당 API의 명세를 확인하세요)
BAREUN_API_URL = "https://api.bareun.ai/v1/generate" 

def generate_social_story(api_key, child_info, story_info):
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }
    
    # 전문가용 페르소나 및 상세 가이드라인 설정
    prompt = f"""
    당신은 자폐 스펙트럼 장애(ASD) 전문 언어재활사 및 특수교육 전문가입니다. 
    아래 아동의 임상 정보를 바탕으로 사회적 기술 향상을 위한 '소셜 스토리'를 작성하세요.
    
    [아동 임상 프로필]
    - 이름: {child_info['name']}
    - 자폐 중증도: {child_info['severity']}
    - 언어 발달 연령: 만 {child_info['lang_age']}세 수준
    - 주요 어려움: {', '.join(child_info['difficulty'])}
    - 감각 및 기타 특성: {child_info['sensory']}
    
    [스토리 생성 가이드라인]
    1. 발화 난이도 엄격 준수: 현재 {story_info['level']} 단계입니다. 
       - '낱말 수준'일 경우 핵심 명사/동사 위주로 구성.
       - '이어조합 수준'일 경우 두 단어 조합 위주로 구성.
       - '문장 수준'일 경우 완전한 문장으로 구성하되 아동의 언어 연령에 맞는 어휘 사용.
    2. 목표 상황: {story_info['situation']}
    3. 긍정적 행동 지침: 아동이 해야 할 바람직한 행동을 구체적이고 긍정적인 문구로 포함하세요.
    4. 시점: 아동의 이해를 돕기 위해 {story_info['pov']} 시점으로 작성하세요.
    
    [출력 형식]
    - 스토리에 제목을 붙여주세요.
    - 문장마다 번호를 매기지 말고 자연스럽게 줄바꿈하여 작성하세요.
    """
    
    # API 요청 페이로드 (BAREUN_AI 실제 규격에 맞춰 조정 필요)
    data = {
        "prompt": prompt,
        "max_tokens": 800,
        "temperature": 0.7
    }
    
    try:
        # 참고: BAREUN_AI의 실제 API 엔드포인트와 규격에 따라 requests 코드는 수정될 수 있습니다.
        response = requests.post(BAREUN_API_URL, headers=headers, json=data)
        if response.status_code == 200:
            return response.json().get('text', '결과를 가져오지 못했습니다.')
        else:
            return f"에러 발생: {response.status_code} - {response.text}"
    except Exception as e:
        return f"연결 오류: {str(e)}"

# UI 시작
st.title("🧩 ASD 전문 소셜 스토리 생성기")
st.markdown("---")

# 사이드바: 아동 및 임상 정보 입력
with st.sidebar:
    st.header("📋 임상 프로필 설정")
    api_key = st.text_input("BAREUN_AI API Key", type="password")
    
    st.subheader("👶 아동 정보")
    name = st.text_input("아동 성명", "사랑이")
    severity = st.selectbox("ASD 중증도", ["경도 (Level 1)", "중등도 (Level 2)", "중증 (Level 3)"])
    lang_age = st.slider("언어 발달 연령 (세)", 1, 15, 3)
    sensory = st.text_input("감각 특성 (예: 소음 민감, 특정 소리 선호)", "소음 민감")
    
    st.subheader("📊 발달 수준")
    level = st.select_slider("발화 난이도 선택", options=["낱말 수준", "이어조합 수준", "문장 수준"])
    pov = st.radio("작성 시점", ["1인칭 (나)", "3인칭 (아이 이름)"])

# 메인 화면: 상황 설정
st.subheader("📍 목표 사회적 상황 및 화용론적 목표")
col1, col2 = st.columns(2)

with col1:
    situation = st.text_area("상황 설명 (Context)", placeholder="예: 친구가 가지고 놀던 장난감을 나도 가지고 놀고 싶을 때", height=150)
    
with col2:
    difficulty = st.multiselect(
        "집중 치료 목표", 
        ["상호 주관성", "공동 주의", "차례 지키기", "정서 조절", "요구하기", "거절하기"],
        default=["차례 지키기"]
    )

if st.button("전문 소셜 스토리 생성 ✨"):
    if not api_key:
        st.warning("사이드바에서 API Key를 입력해주세요.")
    elif not situation:
        st.warning("상황 설명을 입력해주세요.")
    else:
        child_info = {
            "name": name, "severity": severity, "lang_age": lang_age,
            "sensory": sensory, "difficulty": difficulty
        }
        story_info = {"situation": situation, "level": level, "pov": pov}
        
        with st.spinner("전문가 엔진이 스토리를 구성 중입니다..."):
            # 실제 API 연동 전 테스트를 위해 임시 텍스트를 출력하거나 함수를 호출하세요.
            result = generate_social_story(api_key, child_info, story_info)
            st.success("소셜 스토리가 생성되었습니다!")
            st.markdown("---")
            st.write(result)
            st.download_button("텍스트 파일로 저장", result, file_name=f"{name}_소셜스토리.txt")
