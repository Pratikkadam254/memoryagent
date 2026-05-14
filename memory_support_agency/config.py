import os
from dotenv import load_dotenv
from agency_swarm.util import set_openai_key

# Load environment variables
load_dotenv()

def configure_openai():
    """Configure OpenAI client with OpenRouter settings"""
    # Set the OpenAI API key
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise ValueError("OPENAI_API_KEY environment variable is not set")
    
    # Set the OpenAI API key for agency-swarm
    set_openai_key(api_key)
    
    # Set the OpenAI model as an environment variable
    model = os.getenv("OPENAI_MODEL", "openai/gpt-4o-mini")
    os.environ["OPENAI_MODEL"] = model
    
    # Set the OpenAI base URL as an environment variable
    base_url = os.getenv("OPENAI_BASE_URL", "https://openrouter.ai/api/v1")
    os.environ["OPENAI_BASE_URL"] = base_url
    
    # Set OpenRouter headers as environment variables
    os.environ["OPENAI_ORGANIZATION"] = ""  # Not needed for OpenRouter
    os.environ["HTTP_REFERER"] = os.getenv("HTTP_REFERER", "https://memory-support-agency.example.com")
    os.environ["X_TITLE"] = os.getenv("X_TITLE", "Memory Support Agency")
    
    print(f"OpenAI configured with model: {model}")
    print(f"Base URL: {base_url}")

if __name__ == "__main__":
    # Test the configuration
    configure_openai()
    print("OpenAI configuration completed successfully!") 