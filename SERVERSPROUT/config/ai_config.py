import os

# AI/ML service configurations
AI_ENABLED = True

# Example API key for AI service (replace as needed)
OPENAI_API_KEY = os.getenv('OPENAI_API_KEY', 'your_openai_key_here')

# Other AI-related parameters
AI_DEFAULT_MODEL = "gpt-3.5-turbo"
AI_TIMEOUT = 30  # seconds
