# Anthropic 프롬프트 엔지니어링 인터랙티브 튜토리얼에 오신 것을 환영합니다

> **Note:** This is a Korean translation of [anthropics/prompt-eng-interactive-tutorial](https://github.com/anthropics/prompt-eng-interactive-tutorial).
>
> **참고:** 이 저장소는 [anthropics/prompt-eng-interactive-tutorial](https://github.com/anthropics/prompt-eng-interactive-tutorial)의 한국어 번역본입니다.
> 한국어 소스는 kor 폴더 참고바랍니다


## 강좌 소개 및 목표

이 강좌는 Claude 내에서 최적의 프롬프트를 작성하는 방법을 단계별로 포괄적으로 이해할 수 있도록 구성되었습니다.

**이 강좌를 완료하면 다음을 할 수 있습니다**:
- 좋은 프롬프트의 기본 구조 마스터하기
- 일반적인 실패 모드를 인식하고 이를 해결하기 위한 '80/20' 기법 배우기
- Claude의 장단점 이해하기
- 일반적인 사용 사례에 대해 처음부터 강력한 프롬프트 작성하기

## 강좌 구조 및 내용

이 강좌는 직접 프롬프트를 작성하고 문제를 해결할 수 있는 많은 연습 기회를 제공하도록 구성되었습니다. 강좌는 **9개의 챕터와 accompanying 연습문제**, 그리고 더 많은 고급 방법을 다루는 부록으로 구성되어 있습니다. **챕터 순서대로 진행**하는 것을 권장합니다.



**각 레슨 하단에는 "예제 놀이터" 영역**이 있어 레슨의 예제를 자유롭게 실험하고 프롬프트를 변경했을 때 Claude의 응답이 어떻게 달라지는지 직접 확인할 수 있습니다. 또한 [정답 키](https://docs.google.com/spreadsheets/d/1jIxjzUWG-6xBVIa2ay6yDpLyeuOh_hR_ZB75a47KX_E/edit?usp=sharing)도 제공됩니다.

참고: 이 튜토리얼은 가장 작고 빠르며 저렴한 모델인 Claude 3 Haiku를 사용합니다. Anthropic은 Claude 3 Sonnet과 Claude 3 Opus라는 [두 개의 다른 모델](https://docs.anthropic.com/claude/docs/models-overview)을 보유하고 있으며, 이들은 Haiku보다 더 지능적이며, Opus가 가장 지능적입니다.

*이 튜토리얼은 Anthropic의 Claude for Sheets 확장을 사용하여 [Google Sheets 버전](https://docs.google.com/spreadsheets/d/19jzLgRruG9kjUQNKtCg1ZjdD6l6weA6qRXG5zLIAhC8/edit?usp=sharing)으로도 제공됩니다. 더 사용자 친화적인 해당 버전을 사용하는 것을 권장합니다.*

준비가 되면 `01_Basic Prompt Structure`로 이동하여 계속 진행하세요.

## 목차

각 챕터는 레슨과 연습문제 세트로 구성되어 있습니다.

### 초급
- **챕터 1:** 기본 프롬프트 구조

- **챕터 2:** 명확하고 직접적으로

- **챕터 3:** 역할 부여하기

### 중급
- **챕터 4:** 데이터와 지시 분리하기

- **챕터 5:** 출력 포맷팅 및 Claude를 위해 말하기

- **챕터 6:** 예지력 (단계별 생각하기)

- **챕터 7:** 예제 사용하기

### 고급
- **챕터 8:** 할루시네이션 방지하기

- **챕터 9:** 복잡한 프롬프트 구축 (산업 사용 사례)
  - 처음부터 복잡한 프롬프트 작성 - 챗봇
  - 법률 서비스를 위한 복잡한 프롬프트
  - **연습문제:** 금융 서비스를 위한 복잡한 프롬프트
  - **연습문제:** 코딩을 위한 복잡한 프롬프트
  - 축하합니다 & 다음 단계

- **부록:** 표준 프롬프팅을 넘어서
  - 프롬프트 체이닝
  - 도구 사용
  - 검색 & 검색
