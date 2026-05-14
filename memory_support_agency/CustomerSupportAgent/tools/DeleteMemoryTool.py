from agency_swarm.tools import BaseTool
from pydantic import Field
import os
import requests
from dotenv import load_dotenv

load_dotenv()  # Load environment variables from .env file

memo_api_key = os.getenv("MEMO_API_KEY")

class DeleteMemoryTool(BaseTool):
    """
    A tool to delete a specific memory from Mem0.ai.
    This tool removes a memory that's no longer relevant or needed.
    """
    memory_id: str = Field(
        ..., description="The unique identifier of the memory to delete."
    )

    def run(self):
        """
        Deletes a specific memory using the Mem0.ai API.
        
        Returns:
            A string indicating success or failure of the deletion operation.
        """
        if not memo_api_key:
            return "Error: MEMO_API_KEY environment variable is not set."
        
        # Mem0.ai API endpoint for deleting a memory
        url = f"https://api.mem0.ai/v1/memories/{self.memory_id}"
        
        # Prepare the request headers
        headers = {
            "Authorization": f"Bearer {memo_api_key}"
        }
        
        try:
            # Make the API request to delete the memory
            response = requests.delete(url, headers=headers)
            
            # Check if the request was successful
            if response.status_code == 204 or response.status_code == 200:
                return f"Memory with ID {self.memory_id} has been successfully deleted."
            elif response.status_code == 404:
                return f"Memory with ID {self.memory_id} was not found."
            else:
                return f"Error deleting memory: {response.status_code} - {response.text}"
                
        except Exception as e:
            return f"Exception occurred while deleting memory: {str(e)}"


if __name__ == "__main__":
    # Test the tool with an example memory ID
    # Note: Replace with a valid memory ID for actual testing
    tool = DeleteMemoryTool(memory_id="memory123")
    print(tool.run()) 