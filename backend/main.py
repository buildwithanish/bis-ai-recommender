from __future__ import annotations

from typing import List

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

from backend.model import StandardRecommender


app = FastAPI(
    title="BIS Standard Recommendation System",
    description="Hackathon prototype for recommending BIS standards using rule-based RAG simulation.",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

recommender = StandardRecommender()


class RecommendationRequest(BaseModel):
    product_description: str = Field(
        ...,
        min_length=3,
        description="Free-text description of the product for which BIS standards are needed.",
        examples=["High-strength cement for commercial building columns"],
    )


class StandardResponse(BaseModel):
    standard_id: str
    title: str
    category: str
    confidence_score: float
    explanation: str
    explainability: str
    matched_keywords: List[str]


class RecommendationResponse(BaseModel):
    query: str
    detected_category: str
    retrieval_mode: str
    processing_time_ms: float
    standards: List[StandardResponse]


@app.get("/")
def health_check() -> dict:
    return {
        "message": "BIS Standard Recommendation System API is running.",
        "endpoint": "/recommend",
        "docs": "/docs",
    }


@app.post("/recommend", response_model=RecommendationResponse)
def recommend_standards(payload: RecommendationRequest) -> RecommendationResponse:
    product_description = payload.product_description.strip()
    if not product_description:
        raise HTTPException(status_code=400, detail="product_description cannot be empty.")

    result = recommender.recommend(product_description=product_description, top_k=5)
    return RecommendationResponse(**result)
