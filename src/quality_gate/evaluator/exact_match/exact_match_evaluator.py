from src.core.contracts import ClassificationResult, ExactMatchResult

def exact_match_evaluator(test_case: ClassificationResult) -> ExactMatchResult:
    return ExactMatchResult(
        exact_match=test_case.expected.category == test_case.actual.category
    )