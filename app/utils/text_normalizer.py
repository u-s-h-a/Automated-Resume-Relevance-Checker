import re
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize

# Make spaCy optional to avoid heavy build on environments without wheels
try:
    import spacy  # type: ignore
except Exception:
    spacy = None

class TextNormalizer:
    def __init__(self):
        # Ensure required NLTK datasets are present (download quietly if missing)
        for resource in ["punkt", "stopwords"]:
            try:
                nltk.data.find(f"corpora/{resource}" if resource == "stopwords" else f"tokenizers/{resource}")
            except LookupError:
                nltk.download(resource, quiet=True)

        self.stop_words = set(stopwords.words('english'))

        # spaCy is not required for current methods; keep None if unavailable
        self.nlp = None
        if spacy is not None:
            try:
                self.nlp = spacy.load("en_core_web_sm")
            except Exception:
                # Skip automatic model download to avoid long installs; proceed without spaCy
                self.nlp = None

    def clean_text(self, text: str) -> str:
        """Clean and normalize text"""
        if not text:
            return ""
        
        # Convert to lowercase
        text = text.lower()
        
        # Remove special characters and digits
        text = re.sub(r'[^a-zA-Z\s]', ' ', text)
        
        # Remove extra whitespace
        text = re.sub(r'\s+', ' ', text).strip()
        
        return text

    def extract_skills(self, text: str) -> list:
        """Extract skills from text using simple pattern matching"""
        # Common technical skills patterns
        skill_patterns = [
            r'\bpython\b', r'\bjava\b', r'\bjavascript\b', r'\bhtml\b', r'\bcss\b',
            r'\breact\b', r'\bnode\.js\b', r'\bexpress\b', r'\bmongodb\b',
            r'\bsql\b', r'\bmysql\b', r'\bpostgresql\b', r'\baws\b', r'\bazure\b',
            r'\bdocker\b', r'\bkubernetes\b', r'\bgit\b', r'\bjenkins\b',
            r'\bmachine learning\b', r'\bdeep learning\b', r'\bai\b',
            r'\bdata analysis\b', r'\bdata science\b', r'\btableau\b', r'\bpower bi\b',
            r'\bpandas\b', r'\br\b', r'\bexcel\b', r'\bstatistics\b'
        ]
        
        skills = []
        for pattern in skill_patterns:
            if re.search(pattern, text, re.IGNORECASE):
                skills.append(pattern.strip('\\b'))
        
        return list(set(skills))