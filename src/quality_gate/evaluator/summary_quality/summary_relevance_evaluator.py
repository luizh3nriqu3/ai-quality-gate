from src.core.contracts import PromptConfig, SummaryEvaluation
from langchain_core.prompts import ChatPromptTemplate
from src.core.llm_config import llm_4_1_mini


def evaluator(prompt=PromptConfig, email=str, expected_summary=str, actual_summary=str) -> SummaryEvaluation:    

    prompt_template = ChatPromptTemplate.from_messages([
        ("system", prompt.system_prompt),
        ("user", prompt.user_prompt)
    ])

    # Executar LLM
    chain = prompt_template | llm_4_1_mini.with_structured_output(SummaryEvaluation)
    response = chain.invoke({"email": email, "expected_summary": expected_summary, "actual_summary": actual_summary})

    return response
        






