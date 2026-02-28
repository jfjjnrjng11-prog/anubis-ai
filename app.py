import streamlit as st
from openai import OpenAI

# 1. API 키 로드 (Streamlit Secrets 사용)
try:
    if "GROQ_API_KEY" in st.secrets:
        api_key = st.secrets["GROQ_API_KEY"]
    else:
        st.error(".streamlit/secrets.toml 파일에 GROQ_API_KEY를 설정해주세요.")
        st.stop()
except Exception as e:
    st.error(f"설정 오류가 발생했습니다: {e}")
    st.stop()

# 2. 클라이언트 설정
client = OpenAI(api_key=api_key, base_url="https://api.groq.com/openai/v1")

# 3. UI 설정
st.set_page_config(page_title="생성형 AI 아누비스", page_icon="⚖️")

# 이미지 깨짐 방지: 안정적인 외부 이미지 링크 사용
st.image("https://cdn.pixabay.com/photo/2017/09/07/08/54/egypt-2724255_1280.jpg", 
         caption="진리의 저울을 지키는 자, 아누비스", use_container_width=True)

st.title("⚖️ 생성형 AI 아누비스")

# 4. 대화 로직 및 강력한 언어 제정
if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "system", 
            "content": "너는 '생성형 AI 아누비스'다. 너는 오직 한국어로만 답변해야 한다. 한자(漢字), 일본어, 영어 등 다른 언어를 절대 섞어 쓰지 마라. 위엄 있고 정중한 한국어 문어체만 사용하라."
        }
    ]

# 대화 내용 표시
for message in st.session_state.messages:
    if message["role"] != "system":
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

# 사용자 입력 및 응답 생성
if prompt := st.chat_input("질문을 저울 위에 올리십시오."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        try:
            # temperature를 낮춰서 엉뚱한 언어가 섞일 확률을 줄임
            response = client.chat.completions.create(
                model="llama-3.3-70b-versatile",
                messages=st.session_state.messages,
                temperature=0.3 
            )
            full_response = response.choices[0].message.content
            st.markdown(full_response)
            st.session_state.messages.append({"role": "assistant", "content": full_response})
        except Exception as e:
            st.error(f"응답 생성 중 오류: {e}")