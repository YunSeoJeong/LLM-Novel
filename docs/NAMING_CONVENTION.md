# 명명 규칙 (Naming Convention)

본 문서는 LLM 기반 소설 자동 작성 프로그램의 코드 일관성, 가독성, 유지보수성을 향상시키기 위한 명명 규칙을 정의합니다. 모든 코드는 PEP 8 스타일 가이드를 기본으로 따르며, 아래 규칙을 추가로 준수합니다.

## 1. 파일 (Files)

*   **파이썬 파일**: 소문자와 언더스코어(`_`)를 사용합니다. (Snake Case)
    *   예: `main_presenter.py`, `llm_service.py`

*   **문서 파일**: 대문자와 언더스코어(`_`)를 사용합니다. (Screaming Snake Case)
    *   예: `DESIGN.md`, `NAMING_CONVENTION.md`

## 2. 클래스 (Classes)

*   **일반 클래스**: 파스칼 케이스(PascalCase)를 사용합니다. 각 단어의 첫 글자를 대문자로 작성합니다.
    *   예: `MainView`, `NovelModel`, `LLMService`

*   **Tkinter 위젯 변수**: 클래스 내에서 Tkinter 위젯을 참조하는 변수는 `widget_type_description` 형식을 따릅니다.
    *   `widget_type`: `btn`, `lbl`, `entry`, `txt`, `frm` 등 위젯 종류를 나타내는 축약어
    *   `description`: 위젯의 역할을 설명
    *   예: `self.btn_generate`, `self.entry_character`, `self.txt_novel_content`

## 3. 함수 및 메서드 (Functions and Methods)

*   **일반 함수/메서드**: 소문자와 언더스코어(`_`)를 사용하는 스네이크 케이스(snake_case)를 따릅니다.
    *   예: `request_generation`, `get_user_inputs`

*   **이벤트 핸들러 메서드**: `handle_` 접두사를 사용하여 UI 이벤트 처리 메서드임을 명확히 합니다.
    *   예: `handle_generate_click`, `handle_save_menu`

*   **내부용(Private) 메서드**: 외부 호출을 권장하지 않는 내부 헬퍼 메서드는 언더스코어 한 개(`_`)로 시작합니다.
    *   예: `_create_widgets`, `_format_prompt`

## 4. 변수 (Variables)

*   **일반 변수**: 함수 및 메서드와 동일하게 스네이크 케이스(snake_case)를 사용합니다.
    *   예: `user_inputs`, `generated_text`

*   **상수 (Constants)**: 모듈 레벨에서 정의되는 상수는 전체를 대문자로 작성하고, 단어는 언더스코어(`_`)로 구분합니다. (Screaming Snake Case)
    *   예: `DEFAULT_WIDTH = 800`, `API_TIMEOUT = 30`

## 5. 주석 (Comments)

*   **Docstrings**: 모든 모듈, 클래스, 함수, 메서드의 시작 부분에는 `"""Docstring"""`을 사용하여 목적, 매개변수, 반환값 등을 명확히 설명합니다.
*   **인라인 주석**: 복잡한 로직이나 특정 결정의 이유를 설명할 때 `#`을 사용하여 간결한 주석을 추가합니다.

---
이 규칙을 따름으로써 프로젝트의 코드를 누구나 쉽게 이해하고 수정할 수 있도록 합니다.