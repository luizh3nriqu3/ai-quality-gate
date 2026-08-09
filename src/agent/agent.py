from src.util.load_prompt import load_prompt
from src.core.llm_config import llm_4_1_mini
from langchain_core.prompts import ChatPromptTemplate
from src.core.contracts import PromptConfig, EmailClassification
import time


def email_classifier(prompt: PromptConfig, email: str) -> tuple[EmailClassification, float]:
    # Carregar prompts
    
    # Construir chain de prompts com a variável {input}
    prompt_template = ChatPromptTemplate.from_messages([
        ("system", prompt.system_prompt),
        ("user", prompt.user_prompt)
    ])

    # Executar LLM
    chain = prompt_template | llm_4_1_mini.with_structured_output(EmailClassification)
    
    start = time.perf_counter()
    response = chain.invoke({"email": email})
    latency_seconds = time.perf_counter() - start

    return response, latency_seconds

if __name__ == "__main__":
    prompt = load_prompt(prompt_path="agent/prompts/agent_prompt.yaml")
    result = email_classifier(
        prompt=prompt,
        email="O meu cartão de crédito não funciona!",
    )

    print(result)