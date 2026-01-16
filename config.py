import os

# arXiv API
ARXIV_BASE_URL = 'http://export.arxiv.org/api/query?'

# LLM Configuration
DEFAULT_LLM_MODEL = 'gpt-3.5-turbo'

# API Keys
# You can set this here (not recommended for sharing) or use an environment variable
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
