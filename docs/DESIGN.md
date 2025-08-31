# LLM 기반 소설 자동 작성 프로그램 설계 문서

## 1. 프로젝트 개요 (Project Overview)

*   **프로젝트명**: LLM 기반 소설 자동 작성 데스크톱 애플리케이션
*   **목표**: 사용자가 LLM(거대 언어 모델)의 생성 능력을 활용하여 소설의 플롯, 캐릭터, 배경 등을 설정하고, 이를 기반으로 소설 텍스트를 자동으로 생성, 편집, 관리할 수 있는 직관적인 GUI 애플리케이션을 개발한다.
*   **핵심 기술**: Python, Tkinter, LLM API
*   **주요 특징**:
    *   MVP(Model-View-Presenter) 아키텍처를 적용하여 코드의 유지보수성과 확장성을 확보한다.
    *   파이썬 표준 라이브러리인 Tkinter를 사용하여 별도 설치 없이 쉽게 사용할 수 있는 GUI 환경을 제공한다.
    *   LLM 서비스와의 연동을 별도 모듈(`llm_service.py`)로 분리하여 다양한 LLM 모델(OpenAI, Anthropic 등)로 쉽게 교체하거나 확장할 수 있도록 설계한다.
    *   PyInstaller 또는 cx_Freeze를 통해 단일 실행 파일로 배포하여 최종 사용자의 편의성을 높인다.

## 2. 아키텍처: MVP (Model-View-Presenter)

본 애플리케이션은 코드의 **유지보수성**, **확장성**, **테스트 용이성**을 극대화하기 위해 MVP 패턴을 채택합니다.

```mermaid
graph TD
    subgraph User Interface
        View["View<br>main_view.py"]
    end

    subgraph Control Logic
        Presenter["Presenter<br>main_presenter.py"]
    end

    subgraph Business Logic and Data
        Model["Model<br>novel_model.py"]
        LLM_Service["LLM Service<br>llm_service.py"]
    end

    subgraph External
        LLM_API["LLM API<br>e.g., OpenAI"]
    end

    View -- "1. User Input" --> Presenter
    Presenter -- "2. Request Data/Logic" --> Model
    Model -- "3. Request Text Generation" --> LLM_Service
    LLM_Service -- "4. API Call" --> LLM_API
    LLM_API -- "5. API Response" --> LLM_Service
    LLM_Service -- "6. Return Generated Text" --> Model
    Model -- "7. Return Result" --> Presenter
    Presenter -- "8. Update UI" --> View

    style View fill:#D5F5E3,stroke:#2ECC71
    style Presenter fill:#EBF5FB,stroke:#3498DB
    style Model fill:#FDEDEC,stroke:#E74C3C
    style LLM_Service fill:#FEF9E7,stroke:#F1C40F
```

## 3. 컴포넌트별 핵심 기능 상세 정의

### 3.1. View (`views/main_view.py`)
*   **역할**: UI 생성 및 사용자 입력 전달.
*   **핵심 기능**: UI 요소 생성/배치, 이벤트 핸들링(Presenter 위임), UI 업데이트.

### 3.2. Presenter (`presenters/main_presenter.py`)
*   **역할**: View와 Model 사이의 중재자, 핵심 제어 로직 담당.
*   **핵심 기능**: 이벤트 처리, Model과 상호작용, View 업데이트 지시.

### 3.3. Model (`models/novel_model.py`)
*   **역할**: 데이터와 비즈니스 로직 관리.
*   **핵심 기능**: 데이터 관리, 프롬프트 생성, 서비스 계층 호출.

### 3.4. LLM Service (`services/llm_service.py`)
*   **역할**: 외부 LLM API와의 통신 캡슐화.
*   **핵심 기능**: API 연동, 요청/응답 처리, 예외 처리.

## 4. 데이터 흐름도 (User Action: "Generate Novel Text")

```mermaid
sequenceDiagram
    actor User
    participant View as MainView
    participant Presenter as MainPresenter
    participant Model as NovelModel
    participant Service as LLMService
    participant API as External LLM API

    User->>View: 1. '생성' 버튼 클릭
    View->>Presenter: 2. handle_generate_click() 호출
    Presenter->>View: 3. get_user_inputs() 요청
    View-->>Presenter: 4. 사용자 입력값 (캐릭터, 플롯 등) 반환
    Presenter->>Model: 5. generate_next_paragraph(inputs) 호출
    Model->>Model: 6. 입력값을 기반으로 프롬프트 생성
    Model->>Service: 7. request_generation(prompt) 호출
    Service->>API: 8. LLM API 요청 (POST /v1/completions)
    API-->>Service: 9. API 응답 (JSON)
    Service->>Service: 10. 응답에서 텍스트 추출
    Service-->>Model: 11. 생성된 텍스트 반환
    Model->>Model: 12. 소설 데이터에 새 텍스트 추가
    Model-->>Presenter: 13. 업데이트된 전체 소설 텍스트 반환
    Presenter->>View: 14. update_text_area(full_text) 호출
    View->>User: 15. UI 텍스트 영역 업데이트
```

## 5. 내부 API 명세 초안 (Key Methods Definition)

*   **`MainPresenter`**: `__init__(view, model)`, `handle_generate_click()`
*   **`MainView`**: `__init__(root)`, `set_presenter(presenter)`, `get_user_inputs() -> dict`, `update_text_area(text)`, `show_error_message(title, message)`
*   **`NovelModel`**: `__init__(llm_service)`, `generate_next_paragraph(user_inputs) -> str`
*   **`LLMService`**: `__init__(api_key)`, `request_generation(prompt) -> str`

## 6. `config.ini` 설정 파일 구조 정의

```ini
[LLM]
default_service = openai

[OpenAI]
api_key = YOUR_OPENAI_API_KEY_HERE
model_name = gpt-4o

[Anthropic]
api_key = YOUR_ANTHROPIC_API_KEY_HERE
model_name = claude-3-opus-20240229

[UI]
default_width = 800
default_height = 600
theme = light