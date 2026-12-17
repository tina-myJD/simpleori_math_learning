# 심플올이 엄마표 수학
무료 초등 수학 학습 자료. 기존 mathNN.html 주소 유지.

새 자료는 mathNN.html로 저장하고 head에 math-grade, math-semester, math-unit-number, math-title, math-description, math-detail 메타 태그를 추가하세요. 예: `<meta name="math-unit-number" content="4">`. curriculum.json에 학년-학기별 단원 배열을 추가하면 확장됩니다. 분류가 불완전한 자료는 미분류 메뉴에 표시됩니다.

로컬 목록 갱신: `python3 build.py --preview`. GitHub Actions는 main 푸시 시 자동으로 목록을 생성하고 Pages에 배포합니다.
