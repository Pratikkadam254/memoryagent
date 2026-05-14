from agency_swarm.tools import BaseTool
from pydantic import Field
import os
import requests
from dotenv import load_dotenv

load_dotenv()  # Load environment variables from .env file

memo_api_key = os.getenv("MEMO_API_KEY")

class SearchMemoryTool(BaseTool):
    """
    A tool to search memories in Mem0.ai for a specific user.
    This tool helps retrieve past customer interactions based on a search query.
    """
    query: str = Field(
        ..., description="The search query to find relevant memories."
    )
    user_id: str = Field(
        ..., description="The unique identifier for the user whose memories to search."
    )

    def run(self):
        """
        Searches for memories using the Mem0.ai API.
        
        Returns:
            A string containing the search results or an error message.
        """
        if not memo_api_key:
            return "Error: MEMO_API_KEY environment variable is not set."
        
        # Mem0.ai API endpoint for searching memories
        url = "https://api.mem0.ai/v1/memories/search"
        
        # Prepare the request headers
        headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {memo_api_key}"
        }
        
        # Prepare the request payload with the search query and user-specific filter
        payload = {
            "query": self.query,
            "filter": {
                "metadata": {
                    "user_id": self.user_id
                }
            }
        }
        
        try:
            # Make the API request
            response = requests.post(url, headers=headers, json=payload)
            
            # Check if the request was successful
            if response.status_code == 200:
                results = response.json()
                
                # Format the results
                if not results.get("memories", []):
                    return f"No memories found for user {self.user_id} matching the query: '{self.query}'."
                
                formatted_results = f"Memories found for user {self.user_id} matching '{self.query}':\n\n"
                
                for i, memory in enumerate(results.get("memories", []), 1):
                    memory_id = memory.get("id", "unknown")
                    content = memory.get("content", "No content")
                    formatted_results += f"{i}. Memory ID: {memory_id}\nContent: {content}\n\n"
                
                return formatted_results
            else:
                return f"Error searching memories: {response.status_code} - {response.text}"
                
        except Exception as e:
            return f"Exception occurred while searching memories: {str(e)}"


if __name__ == "__main__":
    # Test the tool with example values
    tool = SearchMemoryTool(query="order", user_id="user123")
    print(tool.run()) 