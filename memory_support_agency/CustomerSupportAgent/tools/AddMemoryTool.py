from agency_swarm.tools import BaseTool
from pydantic import Field
import os
import requests
from dotenv import load_dotenv

load_dotenv()  # Load environment variables from .env file

memo_api_key = os.getenv("MEMO_API_KEY")

class AddMemoryTool(BaseTool):
    """
    A tool to add a memory to the Mem0.ai API for a specific user.
    This tool stores customer messages in long-term memory, allowing the 
    customer support agent to recall past interactions.
    """
    message: str = Field(
        ..., description="The message content to be stored in memory."
    )
    user_id: str = Field(
        ..., description="The unique identifier for the user whose memory this belongs to."
    )

    def run(self):
        """
        Stores a message in memory using the Mem0.ai API.
        
        Returns:
            A response message indicating success or failure.
        """
        if not memo_api_key:
            return "Error: MEMO_API_KEY environment variable is not set."
        
        # Mem0.ai API endpoint for creating a memory
        url = "https://api.mem0.ai/v1/memories"
        
        # Prepare the request headers
        headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {memo_api_key}"
        }
        
        # Prepare the request payload
        payload = {
            "content": self.message,
            "metadata": {
                "user_id": self.user_id
            }
        }
        
        try:
            # Make the API request
            response = requests.post(url, headers=headers, json=payload)
            
            # Check if the request was successful
            if response.status_code == 201 or response.status_code == 200:
                memory_data = response.json()
                memory_id = memory_data.get("id", "unknown")
                return f"Memory successfully stored for user {self.user_id} with memory_id: {memory_id}"
            else:
                return f"Error storing memory: {response.status_code} - {response.text}"
                
        except Exception as e:
            return f"Exception occurred while storing memory: {str(e)}"


if __name__ == "__main__":
    # Test the tool with example values
    tool = AddMemoryTool(message="Customer called about order #12345", user_id="user123")
    print(tool.run()) 