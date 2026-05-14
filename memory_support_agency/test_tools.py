import os
import sys
from dotenv import load_dotenv
import time

# Add the current directory to the path so we can import the tools
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Import the tools
from CustomerSupportAgent.tools.AddMemoryTool import AddMemoryTool
from CustomerSupportAgent.tools.SearchMemoryTool import SearchMemoryTool
from CustomerSupportAgent.tools.DeleteMemoryTool import DeleteMemoryTool
from CustomerSupportAgent.tools.MakeRefundTool import MakeRefundTool

# Load environment variables
load_dotenv()

def test_add_memory():
    """Test the AddMemoryTool"""
    print("\n=== Testing AddMemoryTool ===")
    
    # Create a test message
    test_message = "Customer prefers to be contacted via email at test@example.com"
    test_user_id = "test_user_123"
    
    # Create the tool
    tool = AddMemoryTool(message=test_message, user_id=test_user_id)
    
    # Run the tool
    result = tool.run()
    print(f"Result: {result}")
    
    # Extract memory_id from the result if successful
    if "successfully stored" in result:
        memory_id = result.split("memory_id: ")[1]
        print(f"Memory ID: {memory_id}")
        return memory_id
    return None

def test_search_memory(user_id):
    """Test the SearchMemoryTool"""
    print("\n=== Testing SearchMemoryTool ===")
    
    # Create a test query
    test_query = "email"
    
    # Create the tool
    tool = SearchMemoryTool(query=test_query, user_id=user_id)
    
    # Run the tool
    result = tool.run()
    print(f"Result: {result}")
    
    # Extract memory_id from the result if successful
    if "Memory ID:" in result:
        lines = result.split("\n")
        for line in lines:
            if "Memory ID:" in line:
                memory_id = line.split("Memory ID: ")[1]
                return memory_id
    return None

def test_delete_memory(memory_id):
    """Test the DeleteMemoryTool"""
    print("\n=== Testing DeleteMemoryTool ===")
    
    if not memory_id:
        print("No memory ID provided, skipping delete test")
        return
    
    # Create the tool
    tool = DeleteMemoryTool(memory_id=memory_id)
    
    # Run the tool
    result = tool.run()
    print(f"Result: {result}")

def test_make_refund():
    """Test the MakeRefundTool"""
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

def main():
    """Run all tests"""
    # Check if MEMO_API_KEY is set
    memo_api_key = os.getenv("MEMO_API_KEY")
    if not memo_api_key:
        print("Warning: MEMO_API_KEY environment variable is not set.")
        print("Memory tools will not work without an API key.")
        print("Please set the MEMO_API_KEY environment variable and try again.")
        print("Continuing with tests anyway...")
    
    # Test the MakeRefundTool (doesn't require API key)
    test_make_refund()
    
    # If we have an API key, test the memory tools
    if memo_api_key:
        # Test adding a memory
        memory_id = test_add_memory()
        
        # Wait a moment for the memory to be indexed
        print("Waiting for memory to be indexed...")
        time.sleep(2)
        
        # Test searching for the memory
        user_id = "test_user_123"
        found_memory_id = test_search_memory(user_id)
        
        # Test deleting the memory
        if memory_id:
            test_delete_memory(memory_id)
        elif found_memory_id:
            test_delete_memory(found_memory_id)

if __name__ == "__main__":
    main() 