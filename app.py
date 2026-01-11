import streamlit as st
from openai import OpenAI

# =========================================
# api키
if "OPENAI_API_KEY" in st.secrets:
    api_key = st.secrets["OPENAI_API_KEY"]
else:
    api_key = st.sidebar.text_input(label="OpenAI API Key", type="password")
# =========================================
# 클라이언트 설정
client = OpenAI(api_key=api_key)

# 1. 앱 설정 및 제목
st.set_page_config(page_title="그게 그러니까..", page_icon="👉👈")

st.title("👉👈 그게 그러니까..")
st.markdown("---")
st.write("누군가에게 말을 꺼내기가 참 어렵죠? \n\n말하기 어렵지만, 내 마음은 전달되게.. \n**제가 대신 고민해서 문장을 다듬어 드릴게요.**")
st.markdown("<br>", unsafe_allow_html=True) 

# =========================================================
# [화면 깜빡임 방지] st.form
# =========================================================

with st.form(key="my_form"):
    # --- 윗줄 (1번, 2번) ---
    col1_upper, col2_upper = st.columns(2)

    with col1_upper:
        st.markdown("**1. 어떤 분에게 보내야해요?**")
        who = st.text_input(
            label="who", 
            label_visibility="collapsed", 
            placeholder="예: 조금 어려운 직장 상사, 썸 타는 그분.."
        )

    with col2_upper:
        st.markdown("**2. 그게.. 무슨 일이냐면요..**")
        situation = st.text_area(
            label="situation",
            label_visibility="collapsed",
            placeholder="예: 회식에 가기 싫어서 핑계를 대야 해요..",
            height = 100
        )

    st.markdown("<br>", unsafe_allow_html=True) 

    # --- 아랫줄 (3번, 4번) ---
    col1_lower, col2_lower = st.columns(2)

    with col1_lower:
        st.markdown("**3. 평소 성격은 어떠세요?**")
        my_style = st.text_area(
            label="style",
            label_visibility="collapsed",
            placeholder="예: 거절을 잘 못해요, 소심한 편이에요..",
            height = 100
        )

    with col2_lower:
        st.markdown("**4. 어떻게 말해주면 좋을까요?**")
        tone = st.text_input(
            label="tone",
            label_visibility="collapsed",
            placeholder="예: 최대한 돌려서, 상처 안 받게, 정중하게.."
        )
    
    st.markdown("---")
    
    # 제출 버튼 (form 안에서는 st.form_submit_button 사용)
    submit_button = st.form_submit_button(label="멘트 생성 💭", type="primary", use_container_width=True)

# 3. 버튼이 눌렸을 때만 실행 (깜빡임 없이)
if submit_button:
    if "sk-" not in api_key:
        st.error("앗, API 키가 없어서 제가 도와드릴 수가 없어요.. 코드를 확인해 주세요.")
    elif not who or not situation or not my_style or not tone:
        st.warning("빈칸을 다 채워주셔야 제가 더 잘 고민할 수 있어요.. 👉👈")
    else:
        with st.spinner("음.. 상황을 이해하고 있어요.. 잠시만요.."):
            try:
                # 프롬프트
                prompt = f"""
                사용자는 현재 거절이나 부탁 등 말하기 곤란한 상황에 처해 있습니다.
                아래 지침에 따라 공감 멘트와 메시지 옵션을 작성해주세요.

                [입력 정보]
                1. 보내는 사람 성격: {my_style}
                2. 받는 사람: {who}
                3. 상황: {situation}
                4. 원하는 뉘앙스: {tone}
                
                [작성 순서 및 지침]
                Step 1. 상황 공감하기
                - 별도의 소제목을 출력하지 않고 바로 멘트를 출력해주세요.
                - 사용자가 입력한 '상황'과 '받는 사람'을 고려하여, 이 상황이 얼마나 말하기 어렵고 조심스러운 상황인지 공감해주는 따뜻한 문장을 1~2줄 작성해주세요.
                - 말투는 "그게 그러니까.."라는 앱 컨셉에 맞게 다정하고 조심스러운 말투를 써주세요.
                - 공감 문장이 끝나면 줄을 두 번 바꿔주세요.

                Step 2. 추천 메세지💬
                - 위 4가지 정보를 조합하여 가장 자연스러운 멘트 3가지를 추천해주세요.
                - 옵션마다 [조금은 용기 내서], [최대한 부드럽게], [담백하게] 같은 감성적인 소제목을 붙여주세요.
                - 추천된 메세지 사이 한줄씩 띄워주세요
                
                [메시지 길이 및 내용 필수 지침]
                   - 각 메시지는 **공백 포함 150자 ~ 300자 사이**로 충분히 길게 작성하세요.
                   - 너무 짧으면 성의 없어 보일 수 있으니, 구구절절하지만 정중하게 감정을 담아 풀어써주세요.
                   - 말투는 20~30대 여성이 쓰는 부드러운 쿠션어(ex. "~해주실 수 있을까요?", "~해서 마음이 쓰이네요")를 사용하세요.
                
                """
                
                response = client.chat.completions.create(
                    model="gpt-3.5-turbo", 
                    messages=[
                        {"role": "system", "content": "당신은 따뜻하고 센스 있는 카피라이터입니다."},
                        {"role": "user", "content": prompt}
                    ],
                    max_tokens=1000
                )
                
                result = response.choices[0].message.content
                
                st.success("음.. 이렇게 말해보시는게 어때요?")
                st.markdown(result)
                st.info("💡 마음에 드는 문장을 골라서 조금만 다듬어 보내보세요.")
                
            except Exception as e:
                st.error(f"어떡하죠.. 오류가 났어요: {e}")

# 하단 푸터
st.markdown("<br><br>", unsafe_allow_html=True)
st.markdown("<div style='text-align: center; color: gray; font-size: 12px;'>마음은 전하고 싶지만 용기가 부족한 당신을 위해 만들었어요.</div>", unsafe_allow_html=True)