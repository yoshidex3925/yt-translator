import streamlit as st
from deep_translator import GoogleTranslator
import time

st.set_page_config(page_title="유튜브 글로벌 메타데이터 최적화", layout="wide")

# 디자인: 100자 초과 시 시각적 효과 강화
st.markdown("""
    <style>
    .limit-over { color: #ff4b4b; font-weight: bold; border: 2px solid #ff4b4b; padding: 10px; border-radius: 5px; background-color: #fff1f1; }
    .limit-ok { color: #28a745; font-weight: bold; }
    .stCodeBlock { border: 1px solid #ddd !important; }
    </style>
    """, unsafe_allow_html=True)

st.title("📺 YouTube 영상 제목/더보기 번역기(made by 창수바시)")
st.info("💡 너무 오래 앉아 있지 않기. 체력과 건강은 곧 성공의 지름길!”)


# 언어 리스트 (생략 가능 언어 위주 48개)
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

col1, col2 = st.columns([1, 1.2])

with col1:
    st.subheader("📝 원문 입력")
    title_in = st.text_input("동영상 제목 (100자 제한 대응)", placeholder="한국어 30~40자 내외가 가장 안전합니다.")
    desc_in = st.text_area("동영상 설명 (제한 없음)", height=300)
    st.divider()
    run_btn = st.button("🚀 글로벌 번역 및 검사 시작", use_container_width=True, type="primary")

with col2:
    st.subheader("🌐 번역 결과 및 실시간 교정")
    
    if run_btn and title_in and desc_in:
        prog = st.progress(0)
        items = list(youtube_langs.items())
        
        for i, (name, code) in enumerate(items):
            time.sleep(0.05)
            prog.progress((i+1)/len(items))
            
            try:
                # 번역 실행 (광둥어 예외처리 포함)
                try:
                    t_title = GoogleTranslator(source='auto', target=code).translate(title_in)
                    t_desc = GoogleTranslator(source='auto', target=code).translate(desc_in)
                except:
                    if code == 'zh-HK':
                        t_title = GoogleTranslator(source='auto', target='zh-TW').translate(title_in)
                        t_desc = GoogleTranslator(source='auto', target='zh-TW').translate(desc_in)
                    else: raise Exception()

                title_len = len(t_title)
                
                with st.expander(f"📍 {name} ({title_len}/100자)"):
                    if title_len > 100:
                        st.markdown(f"<div class='limit-over'>⚠️ {title_len}자로 제한을 초과했습니다! 아래 편집기에서 핵심만 남기고 지워주세요.</div>", unsafe_allow_html=True)
                        # 실시간 수정이 가능한 텍스트 영역 제공
                        edited_title = st.text_area(f"{name} 제목 수정하기", value=t_title, key=f"edit_{code}", help="내용을 지우면 실시간으로 복사 가능해집니다.")
                        st.info(f"수정 후 현재 글자 수: **{len(edited_title)}자**")
                        st.code(edited_title, language=None)
                    else:
                        st.markdown(f"글자 수: <span class='limit-ok'>{title_len}/100자 (안전)</span>", unsafe_allow_html=True)
                        st.code(t_title, language=None)
                    
                    st.caption("📝 설명 (복사 후 붙여넣기)")
                    st.code(t_desc, language=None)
            except:
                st.error(f"{name} 번역 실패")
