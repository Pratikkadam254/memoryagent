import os
import asyncio
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

async def test_pydantic_ai():
    """Test the integration of PydanticAI with OpenRouter"""
    try:
        # Import PydanticAI
        from pydantic_ai import Agent
        from pydantic_ai.models.openai import OpenAIModel
        
        # Get API key and model from environment variables
        api_key = os.getenv("OPENAI_API_KEY")
        model_name = os.getenv("OPENAI_MODEL", "openai/gpt-4o-mini")
        base_url = os.getenv("OPENAI_BASE_URL", "https://openrouter.ai/api/v1")
        
        print(f"Testing PydanticAI with OpenRouter...")
        print(f"Model: {model_name}")
        print(f"Base URL: {base_url}")
        
        # Create the model
        model = OpenAIModel(
            model_name,
            base_url=base_url,
            api_key=api_key,
        )
        
        # Create the agent
        agent = Agent(model)
        
        # Run the agent
        print("\nAsking: What is the meaning of life?")
        result = await agent.run("What is the meaning of life?")
        print(f"\nResponse: {result}")
        
        print("\nTest completed successfully!")
        
    except ImportError:
        print("Error: PydanticAI is not installed. Please install it with 'pip install pydantic-ai-slim[openai]'")
    except Exception as e:
        print(f"Error: {str(e)}")

if __name__ == "__main__":
    # Run the async test
    asyncio.run(test_pydantic_ai()) 