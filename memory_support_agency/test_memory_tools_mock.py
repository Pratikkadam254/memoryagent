import os
import sys
import unittest
from unittest.mock import patch, MagicMock
from dotenv import load_dotenv

# Add the current directory to the path so we can import the tools
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Import the tools
from CustomerSupportAgent.tools.AddMemoryTool import AddMemoryTool
from CustomerSupportAgent.tools.SearchMemoryTool import SearchMemoryTool
from CustomerSupportAgent.tools.DeleteMemoryTool import DeleteMemoryTool

# Load environment variables
load_dotenv()

class TestMemoryTools(unittest.TestCase):
    """Test class for memory tools with mocked API responses"""
    
    @patch('requests.post')
    def test_add_memory(self, mock_post):
        """Test the AddMemoryTool with a mocked response"""
        print("\n=== Testing AddMemoryTool (Mocked) ===")
        
        # Set up the mock response
        mock_response = MagicMock()
        mock_response.status_code = 201
        mock_response.json.return_value = {"id": "mock_memory_123"}
        mock_post.return_value = mock_response
        
        # Create a test message
        test_message = "Customer prefers to be contacted via email at test@example.com"
        test_user_id = "test_user_123"
        
        # Create the tool
        tool = AddMemoryTool(message=test_message, user_id=test_user_id)
        
        # Run the tool
        result = tool.run()
        print(f"Result: {result}")
        
        # Verify the result
        self.assertIn("successfully stored", result)
        self.assertIn("mock_memory_123", result)
        
        # Verify the API was called with the correct parameters
        mock_post.assert_called_once()
        args, kwargs = mock_post.call_args
        self.assertEqual(kwargs['json']['content'], test_message)
        self.assertEqual(kwargs['json']['metadata']['user_id'], test_user_id)
    
    @patch('requests.post')
    def test_search_memory(self, mock_post):
        """Test the SearchMemoryTool with a mocked response"""
        print("\n=== Testing SearchMemoryTool (Mocked) ===")
        
        # Set up the mock response
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.json.return_value = {
            "memories": [
                {
                    "id": "mock_memory_123",
                    "content": "Customer prefers to be contacted via email at test@example.com"
                },
                {
                    "id": "mock_memory_456",
                    "content": "Customer reported an issue with their email delivery"
                }
            ]
        }
        mock_post.return_value = mock_response
        
        # Create a test query
        test_query = "email"
        test_user_id = "test_user_123"
        
        # Create the tool
        tool = SearchMemoryTool(query=test_query, user_id=test_user_id)
        
        # Run the tool
        result = tool.run()
        print(f"Result: {result}")
        
        # Verify the result
        self.assertIn("Memories found", result)
        self.assertIn("mock_memory_123", result)
        self.assertIn("mock_memory_456", result)
        
        # Verify the API was called with the correct parameters
        mock_post.assert_called_once()
        args, kwargs = mock_post.call_args
        self.assertEqual(kwargs['json']['query'], test_query)
        self.assertEqual(kwargs['json']['filter']['metadata']['user_id'], test_user_id)
    
    @patch('requests.delete')
    def test_delete_memory(self, mock_delete):
        """Test the DeleteMemoryTool with a mocked response"""
        print("\n=== Testing DeleteMemoryTool (Mocked) ===")
        
        # Set up the mock response
        mock_response = MagicMock()
        mock_response.status_code = 204
        mock_delete.return_value = mock_response
        
        # Create a test memory ID
        test_memory_id = "mock_memory_123"
        
        # Create the tool
        tool = DeleteMemoryTool(memory_id=test_memory_id)
        
        # Run the tool
        result = tool.run()
        print(f"Result: {result}")
        
        # Verify the result
        self.assertIn("successfully deleted", result)
        self.assertIn(test_memory_id, result)
        
        # Verify the API was called with the correct parameters
        mock_delete.assert_called_once()
        args, kwargs = mock_delete.call_args
        self.assertIn(test_memory_id, args[0])

if __name__ == "__main__":
    unittest.main(argv=['first-arg-is-ignored'], exit=False) 