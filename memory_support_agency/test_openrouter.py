import os
from dotenv import load_dotenv
from openai import OpenAI

# Load environment variables
load_dotenv()

def test_openrouter():
    """Test the OpenRouter integration"""
    print("Testing OpenRouter integration...")
    
    # Get API key and base URL from environment variables
    api_key = os.getenv("OPENAI_API_KEY")
    base_url = os.getenv("OPENAI_BASE_URL", "https://openrouter.ai/api/v1")
    model = os.getenv("OPENAI_MODEL", "openai/gpt-4o-mini")
    
    if not api_key:
        print("Error: OPENAI_API_KEY environment variable is not set")
        return
    
    # Set up default headers for OpenRouter
    default_headers = {
        "HTTP-Referer": os.getenv("HTTP_REFERER", "https://memory-support-agency.example.com"),
        "X-Title": os.getenv("X_TITLE", "Memory Support Agency"),
    }
    
    # Create the OpenAI client
    client = OpenAI(
        api_key=api_key,
        base_url=base_url,
        default_headers=default_headers
    )
    
    print(f"OpenAI client configured with model: {model}")
    print(f"Base URL: {client.base_url}")
    
    try:
        # Make a simple test request
        response = client.chat.completions.create(
            model=model,
            messages=[
                {"role": "system", "content": "You are a helpful assistant."},
                {"role": "user", "content": "Hello, what can you do?"}
            ],
            max_tokens=100
        )
        
        # Print the response
        print("\nResponse from OpenRouter:")
        print(response.choices[0].message.content)
        print("\nTest completed successfully!")
        
    except Exception as e:
        print(f"Error making request to OpenRouter: {str(e)}")

if __name__ == "__main__":
    test_openrouter() 