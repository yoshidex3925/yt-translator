import streamlit as st
from deep_translator import GoogleTranslator
import time

# 1. 페이지 설정
st.set_page_config(page_title="유튜브 글로벌 메타데이터 최적화", layout="wide")

# 2. 스타일 설정
st.markdown("""
    <style>
    .limit-over { color: #ff4b4b; font-weight: bold; border: 2px solid #ff4b4b; padding: 10px; border-radius: 5px; background-color: #fff1f1; margin-bottom: 10px; }
    .limit-ok { color: #28a745; font-weight: bold; }
    .stCodeBlock { border: 1px solid #ddd !important; }
    </style>
    """, unsafe_allow_html=True)

st.title("📺 YouTube 영상 제목/더보기 번역기(made by 창수바시)")
st.info("💡 너무 오래 앉아 있지 않기. 체력과 건강은 곧 성공의 지름길!”)

# 언어 리스트 48개
youtube_langs = {
    '광둥어 (홍콩)': 'zh-HK', '구자라트어': 'gu', '그리스어': 'el', '네덜란드어': 'nl', 
    '네팔어': 'ne', '노르웨이어': 'no', '덴마크어': 'da', '독일어': 'de', '러시아어': 'ru', 
    '루마니아어': 'ro', '마라티어': 'mr', '말레이어': 'ms', '말라얄람어': 'ml', 
    '베트남어': 'vi', '벵골어': 'bn', '불가리아어': 'bg', '세르비아어': 'sr', 
    '스웨덴어': 'sv', '스페인어': 'es', '슬로바키아어': 'sk', '아랍어': 'ar', 
    '영어 (미국)': 'en', '우즈베크어': 'uz', '우크라이나어': 'uk', '이탈리아어': 'it', 
    '인도네시아어': 'id', '일본어': 'ja', '자바어': 'jw', '중국어 (간체)': 'zh-CN', 
    '중국어 (번체)': 'zh-TW', '체코어': 'cs', '카자흐어': 'kk', '칸나다어': 'kn', 
    '크로아티아어': 'hr', '크메르어': 'km', '타갈로그어': 'tl', '타밀어': 'ta', 
    '태국어': 'th', '터키어': 'tr', '텔루구어': 'te', '펀자브어': 'pa', '페르시아어': 'fa', 
    '포르투갈어 (브라질)': 'pt', '폴란드어': 'pl', '프랑스어': 'fr', '핀란드어': 'fi', 
    '헝가리어': 'hu', '힌디어': 'hi'
}

# [핵심] 번역 결과를 저장할 세션 메모리 초기화
if 'translated_data' not in st.session_state:
    st.session_state.translated_data = None

col1, col2 = st.columns([1, 1.2])

with col1:
    st.subheader("📝 원문 입력")
    title_in = st.text_input("동영상 제목", placeholder="한국어 30~40자 내외 권장")
    desc_in = st.text_area("동영상 설명", height=300)
    st.divider()
    run_btn = st.button("🚀 글로벌 번역 시작", use_container_width=True, type="primary")

    # 버튼 클릭 시 번역 수행 및 세션 저장
    if run_btn and title_in and desc_in:
        results = []
        prog = st.progress(0)
        items = list(youtube_langs.items())
        
        for i, (name, code) in enumerate(items):
            time.sleep(0.02) # 속도 개선
            prog.progress((i+1)/len(items))
            try:
                try:
                    t_title = GoogleTranslator(source='auto', target=code).translate(title_in)
                    t_desc = GoogleTranslator(source='auto', target=code).translate(desc_in)
                except:
                    # 광둥어 실패 시 번체 우회
                    t_title = GoogleTranslator(source='auto', target='zh-TW').translate(title_in)
                    t_desc = GoogleTranslator(source='auto', target='zh-TW').translate(desc_in)
                results.append({'name': name, 'code': code, 'title': t_title, 'desc': t_desc})
            except:
                results.append({'name': name, 'code': code, 'title': "Error", 'desc': "Error"})
        
        st.session_state.translated_data = results
        st.success("번역 완료! 이제 오른쪽에서 편집하세요.")

with col2:
    st.subheader("🌐 번역 결과 및 실시간 교정")
    
    # 세션에 데이터가 있을 때만 화면에 표시 (마우스 클릭해도 안 사라짐)
    if st.session_state.translated_data:
        for item in st.session_state.translated_data:
            name = item['name']
            code = item['code']
            
            # 초기 번역값
            initial_title = item['title']
            title_len = len(initial_title)
            
            with st.expander(f"📍 {name} ({title_len}/100자)"):
                if title_len > 100:
                    st.markdown(f"<div class='limit-over'>⚠️ {title_len}자로 제한 초과! 내용을 줄여주세요.</div>", unsafe_allow_html=True)
                    # 수정한 내용을 실시간으로 확인 (새로운 입력창)
                    edited_title = st.text_area(f"{name} 제목 편집", value=initial_title, key=f"fixed_{code}")
                    st.write(f"현재 글자 수: **{len(edited_title)}자**")
                    if len(edited_title) <= 100:
                        st.success("이제 안전합니다! 복사하세요.")
                    st.code(edited_title, language=None)
                else:
                    st.markdown(f"글자 수: <span class='limit-ok'>{title_len}/100자 (안전)</span>", unsafe_allow_html=True)
                    st.code(initial_title, language=None)
                
                st.caption("📝 설명")
                st.code(item['desc'], language=None)
    else:
        st.info("왼쪽에서 번역 시작 버튼을 눌러주세요.")
