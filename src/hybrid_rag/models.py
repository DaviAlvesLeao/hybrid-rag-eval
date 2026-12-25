from dataclasses import dataclass, field


@dataclass
class Chunk:
    id: str
    doc_id: str
    source: str
    page: int | None
    text: str


@dataclass
class Hit:
    chunk_id: str
    text: str
    source: str
    page: int | None
    score: float
    scores: dict[str, float] = field(default_factory=dict)  # score from each stage
