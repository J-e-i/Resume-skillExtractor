from fastapi import FastAPI
from pydantic import BaseModel, Field
from skill_extractor import extract_skills
import logging

# Configure basic logging for visibility in environments like Railway
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(
    title="Resume Skill Extractor API",
    description="A robust, production-ready API to extract technical skills from resume text.",
    version="1.1.0"
)

# ----------------- Models -----------------

class ResumeRequest(BaseModel):
    resume_text: str = Field(
        ..., 
        description="The full text content of the resume.",
        example="I know Python, SQL, Machine Learning and Docker."
    )

class SkillResponse(BaseModel):
    extracted_skills: list[str] = Field(
        ..., 
        description="A list of technical skills found in the resume, duplicates removed.",
        example=["docker", "machine learning", "python", "sql"]
    )

# ----------------- Routes -----------------

@app.get("/")
def read_root():
    """
    Health check route to verify the API is online.
    Useful for Railway deployment status checks.
    """
    return {
        "status": "online",
        "message": "Welcome to the Resume Skill Extractor API. Send a POST request to /extract-skills."
    }

@app.post("/extract-skills", response_model=SkillResponse)
def extract_skills_endpoint(request: ResumeRequest):
    """
    Receives resume text in JSON format and returns a clean list of matching technical skills.
    Skill matching is case-insensitive, unique, and captures multi-word skills.
    """
    logger.info("Received request to extract skills.")
    
    # Extract skills
    skills = extract_skills(request.resume_text)
    
    logger.info(f"Successfully extracted {len(skills)} skills.")
    
    # Returns clean JSON according to the SkillResponse Pydantic model
    return {
        "extracted_skills": skills
    }
