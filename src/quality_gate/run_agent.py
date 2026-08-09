from src.core.contracts import PromptConfig, ClassificationResult
from src.agent.agent import email_classifier
from src.quality_gate.datasets.load_dataset import load_dataset
from src.util.load_prompt import load_prompt

def run_agent(prompt_config: PromptConfig, dataset_path: str,) -> list[ClassificationResult]:
    dataset = load_dataset(dataset_path)
    results = []

    for case in dataset.cases:
        response = email_classifier(prompt=prompt_config, email=case.input.email)

        result = ClassificationResult(
            case_id=case.id,
            expected=case.expected,
            actual=response[0],
            expected_difficulty=case.expected_difficulty,
            email=case.input.email,
            latency_seconds=response[1]
        )
        results.append(result)
        break

    return results


prompt_agent = load_prompt(prompt_path="agent/prompts/agent_prompt.yaml")

cases = run_agent(prompt_config=prompt_agent, dataset_path="src/quality_gate/datasets/customer_support/v1.0.0.json")
print(cases)