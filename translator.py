import streamlit as st
import google.generativeai as genai
import time

# 1. Gemini API 설정
# 발급받으신 API 키를 아래 따옴표 안에 넣어주세요.
GOOGLE_API_KEY = "AIzaSyCQS6XEgGaZCGiXNnVibCpRepXnzjonw9c"
genai.configure(api_key=GOOGLE_API_KEY)
model = genai.GenerativeModel('gemini-1.5-flash')

# 2. 페이지 설정
st.set_page_config(page_title="유튜브 글로벌 AI 최적화 도구", layout="wide")

st.markdown("""
    <style>
    .limit-ok { color: #28a745; font-weight: bold; }
    .limit-over { color: #ff4b4b; font-weight: bold; border: 2px solid #ff4b4b; padding: 10px; border-radius: 5px; background-color: #fff1f1; }
    .stCodeBlock { border: 1px solid #ddd !important; }
    </style>
    """, unsafe_allow_html=True)

st.title("📺 YouTube AI 지능형 다국어 번역기")
st.info("이 도구는 AI가 맥락을 분석하여 유튜브 제목 제한(100자) 내에 들어오도록 핵심만 살려 의역합니다.")

# 언어 설정 (유튜브 지원 48개국)
youtube_langs = {
    '영어 (미국)': 'English', '일본어': 'Japanese', '중국어 (간체)': 'Simplified Chinese', 
    '중국어 (번체)': 'Traditional Chinese', '독일어': 'German', '프랑스어': 'French', 
    '스페인어': 'Spanish', '러시아어': 'Russian', '베트남어': 'Vietnamese', '태국어': 'Thai'
    # (나머지 언어들도 AI가 언어 이름만 알면 알아서 번역하므로 이름 위주로 구성)
}

if 'ai_results' not in st.session_state:
    st.session_state.ai_results = None

col1, col2 = st.columns([1, 1.2])

with col1:
    st.subheader("📝 원문 입력")
    title_in = st.text_input("동영상 제목", placeholder="제목을 입력하세요")
    desc_in = st.text_area("동영상 설명", height=250)
    st.divider()
    run_btn = st.button("🚀 AI 의역 및 번역 시작", use_container_width=True, type="primary")

    if run_btn and title_in and desc_in:
        results = []
        prog = st.progress(0)
        lang_list = list(youtube_langs.items())
        
        for i, (name, lang_name) in enumerate(lang_list):
            prog.progress((i+1)/len(lang_list))
            try:
                # AI에게 전달하는 고도화된 프롬프트
                prompt = f"""
                유튜브 제목과 설명을 {lang_name}로 번역하세요.
                
                [지침]
                1. 제목은 반드시 공백 포함 100자 이내여야 합니다. 
                2. {lang_name}로 번역 시 100자가 넘을 것 같으면, 의미를 훼손하지 않는 선에서 핵심 키워드 위주로 아주 짧고 강렬하게 의역하세요.
                3. 설명은 길이에 제한 없이 정확하게 번역하세요.
                
                제목: {title_in}
                설명: {desc_in}
                
                결과는 반드시 아래 형식을 지키세요:
                TITLE: 번역된 제목
                DESC: 번역된 설명
                """
                
                response = model.generate_content(prompt)
                full_text = response.text
                
                # 결과 파싱
                translated_title = full_text.split("TITLE:")[1].split("DESC:")[0].strip()
                translated_desc = full_text.split("DESC:")[1].strip()
                
                results.append({'name': name, 'title': translated_title, 'desc': translated_desc})
            except:
                results.append({'name': name, 'title': "번역 오류", 'desc': "내용을 가져올 수 없습니다."})
        
        st.session_state.ai_results = results

with col2:
    st.subheader("🌐 AI 최적화 결과")
    if st.session_state.ai_results:
        for item in st.session_state.ai_results:
            title_len = len(item['title'])
            with st.expander(f"📍 {item['name']} ({title_len}/100자)"):
                if title_len > 100:
                    st.markdown(f"<div class='limit-over'>⚠️ {title_len}자 (AI 요약 재시도 권장)</div>", unsafe_allow_html=True)
                    st.text_area("수동 수정", value=item['title'], key=f"fix_{item['name']}")
                else:
                    st.markdown(f"글자 수: <span class='limit-ok'>{title_len}/100자 (최적화 완료)</span>", unsafe_allow_html=True)
                    st.code(item['title'], language=None)
                
                st.caption("📝 설명")
                st.code(item['desc'], language=None)
    else:
        st.info("왼쪽에서 버튼을 눌러 AI 번역을 시작하세요.")
