# =============================================================
#  [메인 페이지]  담당: 팀장
#  실행 방법:  streamlit run app.py
#
#  팀장은 아래 "✏️ 여기만 바꾸세요" 부분의 글자만 바꾸면 됩니다.
#  팀원 페이지를 합칠 때는 4) 페이지 목록에 한 줄씩 추가하세요.
#  코드는 고치지 않아도 됩니다.
# =============================================================
from pathlib import Path

import streamlit as st

# ✏️ 여기만 바꾸세요 ------------------------------------------

# 1) 앱 이름과 한 줄 소개
PROJECT_TITLE = "🏫 부산대학교 캠퍼스 최적 동선 앱"
ONE_LINE = "동선낭비없이 학생들이 최적경로와 추천경로를 통해 강의동을 찾아가고, 카페나 편의점의 정보도 받는 앱입니다."

# 2) 목표 한 문장 (누가 / 무엇을 하려고 / 이 앱을 쓰나요?)
GOAL = "짧은 공강 및 쉬는 시간을 활용해 동선 낭비 없이 최적의 보행 경로로 강의동을 찾아가고, 교내외 카페와 편의점을 가장 효율적으로 이용할 수 있도록 돕는 캠퍼스 생활 도우미입니다."

# 3) 팀원 소개: (역할, 이름, 학과, 담당 페이지)
TEAM = [
    ("팀장", "김유진", "영어영문학과", "메인 페이지"),
    ("팀원", "박하은", "영어영문학과", "강의동 최적경로"),
    ("팀원", "한지원", "일어일문학과", "경유지 추천경로"),
    ("팀원", "이찬두", "사회학과", "카페·편의점 정보"),
]

# 4) 페이지 목록: (파일 경로, 아이콘, 메뉴에 보일 이름, 이 페이지에서 할 수 있는 것)
#    팀원 페이지를 pages 폴더에 넣고 여기에 한 줄씩 추가하세요.
#    여기 적은 순서대로 왼쪽 메뉴에 나옵니다.
PAGES = [
    ("pages/1_route_page.py", "🧩", "강의동 최적경로", "출발·도착 강의동 간 도보 소요 시간 및 경사도 분석"),
    ("pages/2_stop.py", "🧩", "경유지 추천경로", "이동 동선 내 최적의 카페·편의점 경유지를 추천합니다."),
    ("pages/3_cafe.py", "🧩", "카페·편의점 정보", "카페 대표 메뉴 3종 가격 비교 및 편의점 편의시설을 안내합니다.")]


# 5) 데이터 출처 (데이터 이름과 어디서 받았는지)
DATA_SOURCES = [
    ("건물 좌표 및 이동 경로 데이터 (buildings_locations.csv, buildings_routes.csv)", "카카오맵 API, 부산대학교 공식 홈페이지 캠퍼스맵·마스코트 UI"),
    ("교내외 카페·편의점 위치 및 메뉴/편의시설 데이터 (stores.csv, menus.csv 등)", "카카오/네이버 지도, 공공데이터포털, 부산대 생협"),
]

st.markdown("### 📚 데이터 출처")
for data_name, source_org in DATA_SOURCES:
    st.markdown(f"- **{data_name}**: {source_org}")

def show_header():
    st.title(PROJECT_TITLE)
    st.write(ONE_LINE)
    st.info(f"🎯 **목표**  \n{GOAL}")


def show_team():
    st.subheader("👥 팀원 소개")
    rows = [
        {"역할": role, "이름": name, "학과": major, "담당": page}
        for role, name, major, page in TEAM
    ]
    st.dataframe(rows, hide_index=True)


def show_pages():
    st.subheader("🗂️ 페이지 안내")
    st.caption("왼쪽 메뉴에서 페이지를 고르세요.")
    for _, icon, name, desc in PAGES:
        st.markdown(f"- {icon} **{name}**: {desc}")


def show_sources():
    st.subheader("📚 데이터 출처")
    for src in DATA_SOURCES:
        st.markdown(f"- {src}")


def home():
    show_header()
    show_team()
    show_pages()
    show_sources()


# ---------------- 여기부터는 바꾸지 마세요 ----------------
# 왼쪽 메뉴를 만들고, 고른 페이지를 보여 줍니다.
def main():
    st.set_page_config(page_title=PROJECT_TITLE, page_icon="🏠", layout="wide")
    here = Path(__file__).resolve().parent
    menu = [st.Page(home, title="메인", icon="🏠", default=True)]
    for path, icon, name, _ in PAGES:
        if (here / path).exists():
            menu.append(st.Page(path, title=name, icon=icon))
        else:
            st.sidebar.warning(f"파일이 없어요: {path}")
    st.navigation(menu).run()


main()
