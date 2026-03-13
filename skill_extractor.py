import spacy
import re
import logging

logger = logging.getLogger(__name__)

# Try loading the spaCy English NLP model
try:
    nlp = spacy.load("en_core_web_sm")
except OSError:
    nlp = None
    logger.warning("spaCy model 'en_core_web_sm' not found. Run 'python -m spacy download en_core_web_sm' first.")

# Extended predefined list of common technical and AI/ML skills (must be lowercase)
TECHNICAL_SKILLS = {
    # Programming Languages
    "python", "java", "javascript", "typescript", "c++", "c#", "c", "ruby", "go", 
    "rust", "php", "swift", "kotlin", "r", "scala", "dart", "shell", "bash", "html", "css",
    "sql", "nosql", "graphql", "matlab", "perl",
    
    # Frameworks & Libraries
    "react", "angular", "vue", "node.js", "express", "django", "flask", "fastapi",
    "spring boot", "ruby on rails", "asp.net", "next.js", "svelte", "tailwind css",
    "pandas", "numpy", "scikit-learn", "tensorflow", "pytorch", "keras", "opencv",
    "matplotlib", "seaborn", "xgboost", "hugging face", "langchain",
    
    # Tools & Platforms
    "docker", "kubernetes", "aws", "azure", "gcp", "google cloud", "git", "github",
    "gitlab", "bitbucket", "jenkins", "github actions", "terraform", "ansible",
    "linux", "unix", "jira", "confluence", "trello",
    
    # Domains & Methodologies
    "machine learning", "deep learning", "artificial intelligence", "nlp",
    "natural language processing", "computer vision", "data science", 
    "data engineering", "data analytics", "big data", "cloud computing",
    "devops", "mlops", "agile", "scrum", "ci/cd", "microservices",
    "rest api", "system design", "blockchain", "cybersecurity",
    
    # Databases
    "mysql", "postgresql", "mongodb", "sqlite", "redis", "elasticsearch",
    "cassandra", "oracle", "sql server", "dynamodb", "neo4j", "firebase"
}

def extract_skills(resume_text: str) -> list[str]:
    """
    Extracts technical skills from the given resume text.
    Uses regex and spaCy (if available) for robust, case-insensitive, 
    and multi-word matching to avoid partial word matches.
    Ensures duplicate skills are removed.
    """
    if not resume_text:
        return []
        
    extracted_skills = set()
    
    # 1. Advanced NLP extraction using spaCy (if loaded)
    # spaCy helps capture context and extract noun chunks
    if nlp is not None:
        doc = nlp(resume_text)
        
        # Check individual tokens (words)
        for token in doc:
            token_lower = token.text.lower()
            if token_lower in TECHNICAL_SKILLS:
                extracted_skills.add(token_lower)
                
        # Check noun chunks (phrases)
        for chunk in doc.noun_chunks:
            chunk_lower = chunk.text.lower()
            if chunk_lower in TECHNICAL_SKILLS:
                extracted_skills.add(chunk_lower)

    # 2. Regex word-boundary matching (Case-insensitive)
    # This prevents partial matches like "machine" from matching "mac".
    # And properly supports multi-word skills like "machine learning".
    for skill in TECHNICAL_SKILLS:
        # We skip if we already matched this skill
        if skill in extracted_skills:
            continue
            
        escaped_skill = re.escape(skill)
        
        # Build boundary regex based on whether skill starts/ends with alphanumeric characters.
        # This allows accurate matching for skills with special characters (e.g., C++, C#).
        start_bound = r'\b' if skill[0].isalnum() else r'(^|\s)'
        end_bound = r'\b' if skill[-1].isalnum() else r'($|\s)'
        
        pattern = f"{start_bound}{escaped_skill}{end_bound}"
        
        # re.IGNORECASE enforces case-insensitive matching
        if re.search(pattern, resume_text, re.IGNORECASE):
            extracted_skills.add(skill)

    # Return a unique and sorted list to guarantee clean JSON response
    return sorted(list(extracted_skills))
