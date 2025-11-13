"""
Fake News Detection Backend API
FastAPI application that provides news classification endpoint using OpenAI LLM.

Run with: uvicorn backend.main:app --reload --host 0.0.0.0 --port 8000
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from openai import OpenAI
from dotenv import load_dotenv
import os
from typing import Literal

# Load environment variables
load_dotenv()

# Initialize FastAPI app
app = FastAPI(
    title="Fake News Detection API",
    description="API for detecting fake news using LLM-based classification",
    version="1.0.0"
)

# Configure CORS for Streamlit frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize OpenAI client
openai_client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
MODEL = os.getenv("OPENAI_MODEL", "gpt-3.5-turbo")
TEMPERATURE = float(os.getenv("OPENAI_TEMPERATURE", "0.3"))


# Request and Response models
class NewsRequest(BaseModel):
    """Request model for news classification"""
    text: str = Field(..., min_length=10, description="News headline or article text to classify")


class NewsResponse(BaseModel):
    """Response model for news classification results"""
    label: Literal["Fake", "Real", "Unsure"]
    confidence: float = Field(..., ge=0.0, le=1.0, description="Confidence score between 0 and 1")
    rationale: str = Field(..., description="Brief explanation for the classification")


def classify_news_with_llm(text: str) -> dict:
    """
    Classify news text using OpenAI LLM with structured prompting.
    
    Args:
        text: The news text to classify
        
    Returns:
        dict with keys: label, confidence, rationale
    """
    system_prompt = """You are an expert fact-checker and misinformation analyst. 
Your task is to analyze news headlines or articles and determine if they are likely Fake, Real, or Unsure.

Classification criteria:
- **Fake**: Contains clear misinformation, sensationalist claims without evidence, impossible facts, or known false narratives
- **Real**: Contains verifiable information, reasonable claims, proper sourcing indicators, or well-known factual events
- **Unsure**: Ambiguous, lacks context, opinion-based, or requires external verification

You must respond in this EXACT JSON format:
{
  "label": "Fake" or "Real" or "Unsure",
  "confidence": <float between 0.0 and 1.0>,
  "rationale": "<brief 1-2 sentence explanation>"
}

Be objective and base your analysis on logical reasoning, known facts, and linguistic patterns."""

    user_prompt = f"""Analyze this news text and classify it:

"{text}"

Provide your classification in the required JSON format."""

    try:
        response = openai_client.chat.completions.create(
            model=MODEL,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            temperature=TEMPERATURE,
            max_tokens=200,
            response_format={"type": "json_object"}
        )
        
        # Parse the response
        import json
        result = json.loads(response.choices[0].message.content)
        
        # Validate and normalize the response
        label = result.get("label", "Unsure")
        if label not in ["Fake", "Real", "Unsure"]:
            label = "Unsure"
        
        confidence = float(result.get("confidence", 0.5))
        confidence = max(0.0, min(1.0, confidence))  # Clamp between 0 and 1
        
        rationale = result.get("rationale", "Unable to provide detailed analysis.")
        
        return {
            "label": label,
            "confidence": confidence,
            "rationale": rationale
        }
        
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error during classification: {str(e)}"
        )


@app.get("/")
async def root():
    """Health check endpoint"""
    return {
        "message": "Fake News Detection API is running",
        "status": "healthy",
        "version": "1.0.0"
    }


@app.post("/classify", response_model=NewsResponse)
async def classify_news(request: NewsRequest):
    """
    Classify news text as Fake, Real, or Unsure.
    
    Args:
        request: NewsRequest containing the text to classify
        
    Returns:
        NewsResponse with label, confidence, and rationale
    """
    if not os.getenv("OPENAI_API_KEY"):
        raise HTTPException(
            status_code=500,
            detail="OpenAI API key not configured. Please set OPENAI_API_KEY in .env file."
        )
    
    try:
        result = classify_news_with_llm(request.text)
        return NewsResponse(**result)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Unexpected error: {str(e)}"
        )


@app.get("/health")
async def health_check():
    """Detailed health check with API key validation"""
    api_key_configured = bool(os.getenv("OPENAI_API_KEY"))
    return {
        "status": "healthy" if api_key_configured else "degraded",
        "openai_configured": api_key_configured,
        "model": MODEL
    }


if __name__ == "__main__":
    import uvicorn
    port = int(os.getenv("BACKEND_PORT", 8000))
    host = os.getenv("BACKEND_HOST", "0.0.0.0")
    uvicorn.run(app, host=host, port=port)
