import streamlit as st
import google.generativeai as genai
import time

# 1. Gemini API 설정 (발급받은 키를 정확히 따옴표 안에 넣으세요)
GOOGLE_API_KEY = "AlzaSyCQS6XEgGaZCGiXNnVibCpRepXnzjonw9C" 
genai.configure(api_key=GOOGLE_API_KEY)
model = genai.GenerativeModel('gemini-1.5-flash')

# 2. 페이지 설정
st.set_page_config(page_title="유튜브 글로벌 AI 최적화", layout="wide")

# 3. 언어 리스트 (가장 많이 쓰는 국가 10개 우선 테스트)
youtube_langs = {
    '영어 (미국)': 'English', '일본어': 'Japanese', '중국어 (간체)': 'Simplified Chinese', 
    '중국어 (번체)': 'Traditional Chinese', '독일어': 'German', '프랑스어': 'French', 
    '스페인어': 'Spanish', '러시아어': 'Russian', '베트남어': 'Vietnamese', '태국어': 'Thai'
}

if 'ai_results' not in st.session_state:
    st.session_state.ai_results = None

col1, col2 = st.columns([1, 1.2])

with col1:
    st.subheader("📝 원문 입력")
    title_in = st.text_input("동영상 제목", placeholder="제목을 입력하세요")
    desc_in = st.text_area("동영상 설명", height=250)
    st.divider()
    run_btn = st.button("🚀 AI 번역 시작", use_container_width=True, type="primary")

    if run_btn and title_in and desc_in:
        results = []
        prog = st.progress(0)
        lang_list = list(youtube_langs.items())
        
        for i, (name, lang_name) in enumerate(lang_list):
            prog.progress((i+1)/len(lang_list))
            try:
                # AI 프롬프트 (조건 강화)
                prompt = f"Translate to {lang_name}. Title must be under 100 characters. \nTitle: {title_in}\nDescription: {desc_in}\nOutput format:\nTITLE: [translation]\nDESC: [translation]"
                
                response = model.generate_content(prompt)
                full_text = response.text
                
                # 결과 파싱 시도
                if "TITLE:" in full_text and "DESC:" in full_text:
                    t_title = full_text.split("TITLE:")[1].split("DESC:")[0].strip()
                    t_desc = full_text.split("DESC:")[1].strip()
                    results.append({'name': name, 'title': t_title, 'desc': t_desc})
                else:
                    results.append({'name': name, 'title': "형식 오류", 'desc': full_text})
            except Exception as e:
                results.append({'name': name, 'title': "번역 실패", 'desc': str(e)})
        
        st.session_state.ai_results = results

with col2:
    st.subheader("🌐 번역 결과")
    if st.session_state.ai_results:
        for item in st.session_state.ai_results:
            title_len = len(item['title'])
            with st.expander(f"📍 {item['name']} ({title_len}/100자)"):
                st.code(item['title'], language=None)
                st.caption("설명")
                st.code(item['desc'], language=None)
