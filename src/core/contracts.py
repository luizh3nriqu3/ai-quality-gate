from pydantic import BaseModel, Field
from dataclasses import dataclass
from typing import Literal

Category = Literal[
    "billing",
    "technical",
    "account",
    "general"
]


Difficulty = Literal[
    "easy",
    "medium",
    "hard"
]

class DatasetInput(BaseModel):
    email: str

@dataclass(frozen=True)
class PromptConfig:
    name: str
    version: str
    system_prompt: str
    user_prompt: str

class EmailClassification(BaseModel):
    category: Category
    summary: str


class TestCase(BaseModel):
    id: str
    input: DatasetInput
    expected: EmailClassification
    expected_difficulty: Difficulty
    notes: str

class GoldenDataset(BaseModel):
    dataset_name: str
    version: str
    description: str
    cases: list[TestCase]

class ClassificationResult(BaseModel):
    case_id: str
    expected: EmailClassification
    actual: EmailClassification
    expected_difficulty: Difficulty
    email: str
    latency: float

class ExactMatchResult(BaseModel):
    score: bool

class SummaryEvaluation(BaseModel):
    score: float = Field(ge=0.0, le=1.0, description="Nota de qualidade do resumo entre 0.0 e 1.0.")
    reasoning: str = Field(description="Justificativa objetiva para a nota atribuída.")

class TokenUsage(BaseModel):
    prompt_tokens: int | None = None
    completion_tokens: int | None = None
    total_tokens: int | None = None

class CaseEvaluation(BaseModel):
    case_id: str
    email: str
    exact_match: ExactMatchResult
    summary_relevance_score: SummaryEvaluation
    latency_seconds: float
    expected: EmailClassification
    actual: EmailClassification