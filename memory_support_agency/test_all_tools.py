import os
import sys
from dotenv import load_dotenv

# Add the current directory to the path so we can import the tools
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Import the tools
from CustomerSupportAgent.tools.AddMemoryTool import AddMemoryTool
from CustomerSupportAgent.tools.SearchMemoryTool import SearchMemoryTool
from CustomerSupportAgent.tools.DeleteMemoryTool import DeleteMemoryTool
from CustomerSupportAgent.tools.MakeRefundTool import MakeRefundTool
from openrouter_client import OpenRouterClient

# Load environment variables
load_dotenv()

def test_make_refund():
    """Test the MakeRefundTool with various scenarios"""
    print("\n=== Testing MakeRefundTool ===")
    
    # Test with a refundable item
    print("Testing with a refundable item:")
    try:
        refundable_tool = MakeRefundTool(
            order_id="12345", 
            item_description="Blue T-shirt size L",
            refund_reason="Item was wrong size"
        )
        result = refundable_tool.run()
        print(f"Result: {result}")
    except ValueError as e:
        print(f"Error: {str(e)}")
    
    # Test with a non-refundable item
    print("\nTesting with a non-refundable item:")
    try:
        non_refundable_tool = MakeRefundTool(
            order_id="67890", 
            item_description="Fresh dairy milk 1 gallon",
            refund_reason="Changed my mind"
        )
        result = non_refundable_tool.run()
        print(f"Result: {result}")
    except ValueError as e:
        print(f"Error: {str(e)}")

def test_memory_tools():
    """Test the memory tools with real API if available, otherwise print a message"""
    memo_api_key = os.getenv("MEMO_API_KEY")
    
    if not memo_api_key or memo_api_key == "your_api_key_here":
        print("\n=== Memory Tools Test ===")
        print("Skipping memory tools test because MEMO_API_KEY is not set or is a placeholder.")
        print("To test memory tools, please set a valid MEMO_API_KEY in the .env file.")
        return
    
    # Test AddMemoryTool
    print("\n=== Testing AddMemoryTool ===")
    add_tool = AddMemoryTool(
        message="Customer prefers to be contacted via email at test@example.com",
        user_id="test_user_123"
    )
    add_result = add_tool.run()
    print(f"Result: {add_result}")
    
    # Extract memory_id if available
    memory_id = None
    if "memory_id:" in add_result:
        memory_id = add_result.split("memory_id:")[1].strip()
    
    # Test SearchMemoryTool
    print("\n=== Testing SearchMemoryTool ===")
    search_tool = SearchMemoryTool(
        query="email",
        user_id="test_user_123"
    )
    search_result = search_tool.run()
    print(f"Result: {search_result}")
    
    # Test DeleteMemoryTool if we have a memory_id
    if memory_id:
        print("\n=== Testing DeleteMemoryTool ===")
        delete_tool = DeleteMemoryTool(
            memory_id=memory_id
        )
        delete_result = delete_tool.run()
        print(f"Result: {delete_result}")

def test_openrouter():
    """Test the OpenRouter client"""
    print("\n=== Testing OpenRouter Client ===")
    
    try:
        # Create the OpenRouter client
        client = OpenRouterClient()
        
        # Test a simple query
        messages = [
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": "Hello, what can you do?"}
        ]
        
        response = client.get_completion_content(messages, max_tokens=100)
        print("Response from OpenRouter:")
        print(response[:200] + "..." if len(response) > 200 else response)
        print("\nOpenRouter test completed successfully!")
        
    except Exception as e:
        print(f"Error testing OpenRouter: {str(e)}")

def main():
    """Run all tests"""
    print("=== Starting Comprehensive Tool Tests ===")
    
    # Test the MakeRefundTool
    test_make_refund()
    
    # Test the memory tools
    test_memory_tools()
    
    # Test the OpenRouter client
    test_openrouter()
    
    print("\n=== All Tests Completed ===")

if __name__ == "__main__":
    main() 