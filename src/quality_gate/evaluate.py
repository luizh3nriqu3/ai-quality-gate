
from src.core.contracts import CaseEvaluation
from src.quality_gate.evaluator.summary_quality.summary_relevance_evaluator import evaluator
from src.quality_gate.evaluator.exact_match.exact_match_evaluator import exact_match_evaluator
from src.util.load_prompt import load_prompt
from src.quality_gate.run_agent import run_agent

def run_evaluation():
    prompt_agent = load_prompt(prompt_path="agent/prompts/agent_prompt.yaml")
    prompt_evaluator = load_prompt(prompt_path="quality_gate/evaluator/summary_quality/prompts/evaluator_prompt.yaml")

    cases = run_agent(prompt_config=prompt_agent, dataset_path="src/quality_gate/datasets/customer_support/v1.0.0.json")

    results = []

    for case in cases:
        summary_quality = evaluator(prompt=prompt_evaluator, email=case.email, expected_summary=case.expected.summary, actual_summary=case.actual.summary)
        exact_match = exact_match_evaluator(test_case=case)
        result = CaseEvaluation(
            case_id=case.case_id,
            email=case.email,
            exact_match=exact_match,
            summary_relevance_score=summary_quality,
            latency_seconds=case.latency_seconds,
            token_usage=case.token_usage,
            expected=case.expected,
            actual=case.actual,
        )
        results.append(result)

        break
    return results




