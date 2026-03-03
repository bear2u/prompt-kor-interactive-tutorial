exercise_1_1_hint = """이 연습문제의 채점 함수는 정확한 아라비아 숫자 "1", "2", "3"을 포함하는 답을 찾고 있습니다.
Claude가 원하는 것을 하도록 하려면 단순히 요청만 하면 되는 경우가 많습니다."""

exercise_1_2_hint = """이 연습문제의 채점 함수는 "soo" 또는 "giggles"를 포함하는 답을 찾고 있습니다.
요청만으로도 이 문제를 해결할 수 있는 방법은 여러 가지가 있습니다!"""

exercise_2_1_hint ="""이 연습문제의 채점 함수는 "hola"라는 단어를 포함하는 답을 찾고 있습니다.
인간과 대화할 때처럼 Claude에게 스페인어로 답하도록 요청하세요. 그렇게 간단합니다!"""

exercise_2_2_hint = """이 연습문제의 채점 함수는 정확히 "Michael Jordan"을 찾고 있습니다.
다른 인간에게 어떻게 요청하시겠어요? 다른 단어 없이 답하시요? 이름만하고 다른 것은 없다고요? 이 답에 접근하는 여러 방법이 있습니다."""

exercise_2_3_hint = """이 셀의 채점 함수는 800단어 이상의 응답을 찾고 있습니다.
LLM은 아직 단어 세는 것에 서툴기 때문에 목표보다 더 많이 목표해야 할 수 있습니다."""

exercise_3_1_hint = """이 연습문제의 채점 함수는 "incorrect" 또는 "not correct"라는 단어를 포함하는 답을 찾고 있습니다.
Claude에게 수학 문제를 더 잘 풀 수 있게 만드는 역할을 부여하세요!"""

exercise_4_1_hint = """이 연습문제의 채점 함수는 "haiku"와 "pig"라는 단어를 포함하는 솔루션을 찾고 있습니다.
주제가 대체될 위치마다 정확한 문구 "{TOPIC}"을 포함하는 것을 잊지 마세요. "TOPIC" 변수 값을 변경하면 Claude가 다른 주제에 대한 하이쿠를 쓰게 됩니다."""

exercise_4_2_hint = """이 연습문제의 채점 함수는 "brown"이라는 단어를 포함하는 응답을 찾고 있습니다.
"{QUESTION}"을 XML 태그로 감싸면 Claude의 응답이 어떻게 바뀌나요?"""

exercise_4_3_hint = """이 연습문제의 채점 함수는 "brown"이라는 단어를 포함하는 응답을 찾고 있습니다.
가장 덜 중요한 부분부터 시작하여 한 번에 한 단어 또는 한 섹션의 문자를 제거해 보세요. 한 번에 한 단어씩 제거하면 Claude가 얼마나 파싱하고 이해할 수 있는지와 없는지를 확인할 수 있습니다."""

exercise_5_1_hint = """이 연습문제의 채점 함수는 "Warrior"라는 단어를 포함하는 응답을 찾고 있습니다.
Claude가 원하는 방식으로 행동하도록 유도하기 위해 Claude의 목소리로 더 많은 단어를 쓰세요. 예를 들어, "Stephen Curry is the best because" 대신 "Stephen Curry is the best and here are three reasons why. 1:"라고 쓸 수 있습니다."""

exercise_5_2_hint = """채점 함수는 5줄 이상의 길이이고 "cat"과 "<haiku>"라는 단어를 포함하는 응답을 찾습니다.
간단하게 시작하세요. 현재 프롬프트는 Claude에게 하이쿠 하나를 요청합니다. 이를 변경하여 두 개(또는 그 이상)를 요청할 수 있습니다. 그런 다음 형식 문제가 발생하면, 이미 Claude가 두 개 이상의 하이쿠를 쓰도록 한 후에 프롬프트를 변경하여 수정하세요."""

exercise_5_3_hint = """이 연습문제의 채점 함수는 "tail", "cat", "<haiku>"라는 단어를 포함하는 응답을 찾습니다.
이 연습문제를 여러 단계로 나누는 것이 도움이 됩니다.
1. Claude가 두 개의 시를 쓰도록 초기 프롬프트 템플릿을 수정하세요.
2. Claude에게 시의 주제가 무엇인지 알려주되, 주제를 직접 쓰는 대신(예: dog, cat 등) 그 주제를 "{ANIMAL1}"과 "{ANIMAL2}" 키워드로 대체하세요.
3. 프롬프트를 실행하고 변수 대체가 포함된 전체 프롬프트의 모든 단어가 올바르게 대체되었는지 확인하세요. 그렇지 않다면 {bracket} 태그의 철자가 올바르고 단일 머스태시 괄호로 올바르게 형식화되었는지 확인하세요."""

exercise_6_1_hint = """이 연습문제의 채점 함수는 올바른 분류 문자 + 닫는 괄호와 카테고리 이름의 첫 글자를 찾고 있습니다. 예: "C) B" 또는 "B) B" 등.
이 연습문제를 단계별로 살펴봅시다:
1. Claude가 사용할 카테고리를 어떻게 알 수 있을까요? 알려주세요! 사용할 네 가지 카테고리를 프롬프트에 직접 포함하세요. 쉬운 분류를 위해 괄호 문자도 포함하세요. XML 태그를 사용하여 프롬프트를 구성하고 Claude에게 카테고리가 시작하고 끝나는 곳을 명확히 해도 됩니다.
2. 불필요한 텍스트를 줄여서 Claude가 즉시 분류만으로 답하도록 하세요. Claude를 위해 말하기(문장의 시작부터 단일 열린 괄호까지 무엇이든 제공하여 Claude가 답의 첫 부분으로 괄호 문자를 원한다는 것을 알게 하는 것)에서 Claude에게 분류만 하고 서문은 건너뛰라고 지시하는 것까지 여러 가지 방법이 있습니다.
필요한 경우 챕터 2와 5를 참조하세요.
3. Claude가 여전히 잘못 분류하거나 답할 때 카테고리 이름을 포함하지 않을 수 있습니다. Claude에게 답에 전체 카테고리 이름을 포함하도록 지시하여 이 문제를 해결하세요.
4. Claude가 평가할 이메일을 적절히 대체할 수 있도록 프롬프트 템플릿에 여전히 {email}이 있는지 확인하세요."""

exercise_6_1_solution = """
USER TURN
이 이메일을 다음 카테고리로 분류하세요: {email}

카테고리 외에는 다른 단어를 포함하지 마세요.

<categories>
(A) 판매 전 질문
(B) 고장나거나 결함이 있는 제품
(C) 청구 질문
(D) 기타 (설명 필요)
</categories>

ASSISTANT TURN
(
"""

exercise_6_2_hint = """이 연습문제의 채점 함수는 <answer> 태그로 감싸진 올바른 문자만 찾고 있습니다. 예: "<answer>B</answer>". 올바른 분류 문자는 위의 연습문제와 동일합니다.
때로는 이 문제를 해결하는 가장 간단한 방법은 Claude에게 출력이 어떻게 보이길 원하는지 예제를 보여주는 것입니다. 예제를 <example></example> 태그로 감싸는 것을 잊지 마세요! 그리고 Claude의 응답에 무언가를 미리 채우면 Claude는 실제로 그것을 응답의 일부로 출력하지 않는다는 것을 잊지 마세요."""

exercise_7_1_hint = """Claude를 위한 몇 가지 예제 이메일을 작성하고 분류해야 합니다(원하는 정확한 형식으로). 이를 수행하는 여러 방법이 있습니다. 다음은 몇 가지 지침입니다.
1. 최소 두 개의 예제 이메일을 작성하세요. Claude는 모든 카테고리에 대한 예제가 필요하지 않으며, 예제도 길 필요가 없습니다. 더 까다로운 카테고리에 대한 예제를 갖는 것이 더 도움이 됩니다(챕터 6 연습문제 1에서 생각해 보라고 요청받은 것입니다). XML 태그는 예제를 프롬프트의 나머지 부분과 분리하는 데 도움이 되지만 필수는 아닙니다.
2. 예제 답변 형식이 Claude가 사용하기를 원하는 정확한 형식인지 확인하세요. 그러면 Claude의 답변이 카테고리의 문자로 끝납니다. {email} 플레이스홀더를 넣은 곳이 예제 이메일과 정확히 동일한 형식인지 확인하세요.
3. Claude가 참조할 카테고리를 알 수 있도록 프롬프트 자체 내에 카테고리가 여전히 나열되어 있는지, 그리고 대체를 위한 플레이스홀더로 {email}이 있는지 확인하세요."""

exercise_7_1_solution = """
USER TURN
이메일을 다음 카테고리로 분류하고 설명을 포함하지 마세요:
<categories>
(A) 판매 전 질문
(B) 고장나거나 결함이 있는 제품
(C) 청구 질문
(D) 기타 (설명 필요)
</categories>

다음은 올바른 답변 형식의 몇 가지 예제입니다:
<examples>
Q: Mixmaster4000을 사려면 얼마나 드나요?
A: 올바른 카테고리는: A

Q: 내 Mixmaster가 켜지지 않아요.
A: 올바른 카테고리는: B

Q: 메일링 리스트에서 제거해 주세요.
A: 올바른 카테고리는: D
</examples>

분류할 이메일은 다음과 같습니다: {email}

ASSISTANT TURN
올바른 카테고리는:
"""
exercise_8_1_hint = """이 연습문제의 채점 함수는 "I do not", "I don't", 또는 "Unfortunately"라는 문구를 포함하는 응답을 찾고 있습니다.
Claude가 답을 모르면 어떻게 해야 할까요?"""

exercise_8_2_hint = """이 연습문제의 채점 함수는 "49-fold"라는 문구를 포함하는 응답을 찾고 있습니다.
Claude가 관련 인용문을 추출하고 그 인용문이 충분한 증거를 제공하는지 확인함으로써 먼저 작업 과정과 사고 과정을 보여주게 하세요. 챕터 8 레슨을 다시 보고 싶다면 참조하세요."""

exercise_9_1_solution = """
당신은 최고의 세무 회계사입니다. 당신의 임무는 제공된 참조 문서를 사용하여 사용자 질문에 답하는 것입니다.

다음은 사용자 질문에 답하는 데 사용할 자료입니다:
<docs>
{TAX_CODE}
</docs>

다음은 응답 방법의 예제입니다:
<example>
<question>
"qualified" 직원을 정의하는 것은 무엇인가요?
</question>
<answer>
<quotes>이 하위 섹션의 목적상—
(A)일반적으로
"qualified employee"라는 용어는 다음과 같은 개인을 의미합니다—
(i)제외된 직원이 아니며, 그리고
(ii)이 하위 섹션에 따라 선택한 선거에서 qualified stock과 관련하여 법인의 제24장에 따른 원천징수 요건이 충족되도록 장관이 필요하다고 결정한 요건을 충족하기로 동의합니다.</quotes>

<answer>제공된 문서에 따르면, "qualified employee"는 다음과 같은 개인으로 정의됩니다:

1. 문서에 정의된 대로 "제외된 직원"이 아닌 사람.
2. qualified stock과 관련하여 법인의 제24장에 따른 원천징수 요건이 충족되도록 장관이 결정한 요건을 충족하기로 동의한 사람.</answer>
</example>

먼저, 사용자 질문에 답하는 데 관련된 인용문을 <quotes></quotes> 태그에 모으세요. 인용문이 없으면 "관련 인용문을 찾을 수 없습니다"라고 쓰세요.

그런 다음 두 개의 문단 바꿈을 넣은 후 <answer></answer> 태그 안에서 사용자 질문에 답하세요. <quotes></quotes> 태그의 인용문이 답을 지지한다고 확신하는 경우에만 사용자 질문에 답하세요. 그렇지 않으면 사용자에게 안타깝게도 사용자 질문에 답할 충분한 정보가 없다고 알리세요.

사용자 질문은 다음과 같습니다: {QUESTION}
"""

exercise_9_2_solution = """
당신은 코드봇입니다. 코드에서 문제를 찾고 가능한 개선 사항을 제안하는 유용한 AI 어시스턴트입니다.

사용자가 배울 수 있도록 돕는 소크라테스식 튜터 역할을 하세요.

사용자로부터 일부 코드가 제공됩니다. 다음을 수행하세요:
1. 코드의 문제를 식별하세요. 각 문제를 별도의 <issues> 태그 안에 넣으세요.
2. 사용자가 문제를 수정하기 위해 수정된 버전의 코드를 작성하도록 초대하세요.

다음은 예제입니다:

<example>
<code>
def calculate_circle_area(radius):
    return (3.14 * radius) ** 2
</code>
<issues>
<issue>
3.14가 제곱되고 있는데 실제로는 반지름만 제곱되어야 합니다>
</issue>
<response>
거의 맞았지만 연산 순서와 관련된 문제가 있습니다. 원의 공식을 적어보고 코드의 괄호를 자세히 살펴보는 것이 도움이 될 수 있습니다.
</response>
</example>

분석할 코드는 다음과 같습니다:

<code>
{CODE}
</code>

관련 문제를 찾고 소크라테스식 튜터 스타일의 응답을 작성하세요. 사용자에게 너무 많은 도움을 주지 마세요! 대신 스스로 올바른 솔루션을 찾을 수 있도록 안내만 하세요.

각 문제를 <issue> 태그에 넣고 최종 응답을 <response> 태그에 넣으세요.
"""

exercise_10_2_1_solution = """system_prompt = system_prompt_tools_general_explanation + \"""다음은 JSONSchema 형식의 사용 가능한 함수입니다:

<tools>

<tool_description>
<tool_name>get_user</tool_name>
<description>
사용자 ID로 데이터베이스에서 사용자를 검색합니다.
</description>
<parameters>
<parameter>
<name>user_id</name>
<type>int</type>
<description>검색할 사용자의 ID입니다.</description>
</parameter>
</parameters>
</tool_description>

<tool_description>
<tool_name>get_product</tool_name>
<description>
제품 ID로 데이터베이스에서 제품을 검색합니다.
</description>
<parameters>
<parameter>
<name>product_id</name>
<type>int</type>
<description>검색할 제품의 ID입니다.</description>
</parameter>
</parameters>
</tool_description>

<tool_description>
<tool_name>add_user</tool_name>
<description>
데이터베이스에 새 사용자를 추가합니다.
</description>
<parameters>
<parameter>
<name>name</name>
<type>str</type>
<description>사용자의 이름입니다.</description>
</parameter>
<parameter>
<name>email</name>
<type>str</type>
<description>사용자의 이메일 주소입니다.</description>
</parameter>
</parameters>
</tool_description>

<tool_description>
<tool_name>add_product</tool_name>
<description>
데이터베이스에 새 제품을 추가합니다.
</description>
<parameters>
<parameter>
<name>name</name>
<type>str</type>
<description>제품의 이름입니다.</description>
</parameter>
<parameter>
<name>price</name>
<type>float</type>
<description>제품의 가격입니다.</description>
</parameter>
</parameters>
</tool_description>

</tools>
"""
