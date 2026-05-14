import os
from dotenv import load_dotenv
from openai import OpenAI

# Load environment variables
load_dotenv()

class OpenRouterClient:
    """
    A wrapper around the OpenAI client to handle OpenRouter integration.
    This class provides a simple interface for making requests to OpenRouter.
    """
    
    def __init__(self):
        """Initialize the OpenRouter client with environment variables."""
        # Get API key and base URL from environment variables
        self.api_key = os.getenv("OPENAI_API_KEY")
        self.base_url = os.getenv("OPENAI_BASE_URL", "https://openrouter.ai/api/v1")
        self.model = os.getenv("OPENAI_MODEL", "openai/gpt-4o-mini")
        
        if not self.api_key:
            raise ValueError("OPENAI_API_KEY environment variable is not set")
        
        # Set up default headers for OpenRouter
        self.default_headers = {
            "HTTP-Referer": os.getenv("HTTP_REFERER", "https://memory-support-agency.example.com"),
            "X-Title": os.getenv("X_TITLE", "Memory Support Agency"),
        }
        
        # Create the OpenAI client
        self.client = OpenAI(
            api_key=self.api_key,
            base_url=self.base_url,
            default_headers=self.default_headers
        )
    
    def chat_completion(self, messages, max_tokens=1000, temperature=0.7):
        """
        Create a chat completion using OpenRouter.
        
        Args:
            messages (list): List of message dictionaries with 'role' and 'content' keys
            max_tokens (int): Maximum number of tokens to generate
            temperature (float): Sampling temperature
            
        Returns:
            The response from OpenRouter
        """
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                max_tokens=max_tokens,
                temperature=temperature
            )
            return response
        except Exception as e:
            print(f"Error making request to OpenRouter: {str(e)}")
            raise
    
    def get_completion_content(self, messages, max_tokens=1000, temperature=0.7):
        """
        Get just the content of the completion response.
        
        Args:
            messages (list): List of message dictionaries with 'role' and 'content' keys
            max_tokens (int): Maximum number of tokens to generate
            temperature (float): Sampling temperature
            
        Returns:
            The content of the completion response as a string
        """
        response = self.chat_completion(messages, max_tokens, temperature)
        return response.choices[0].message.content

# Example usage
if __name__ == "__main__":
    client = OpenRouterClient()
    
    # Test the client
    messages = [
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "Hello, what can you do?"}
    ]
    
    response = client.get_completion_content(messages)
    print("Response from OpenRouter:")
    print(response) 