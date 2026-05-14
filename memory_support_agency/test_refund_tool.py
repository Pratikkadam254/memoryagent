import os
import sys
from dotenv import load_dotenv

# Add the current directory to the path so we can import the tools
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Import the MakeRefundTool
from CustomerSupportAgent.tools.MakeRefundTool import MakeRefundTool

def test_make_refund():
    """Test the MakeRefundTool with various scenarios"""
    print("\n=== Testing MakeRefundTool ===")
    
    # Test cases
    test_cases = [
        {
            "name": "Standard refundable item",
            "order_id": "12345",
            "item_description": "Blue T-shirt size L",
            "refund_reason": "Item was wrong size",
            "expected_success": True
        },
        {
            "name": "Refundable item without reason",
            "order_id": "23456",
            "item_description": "Headphones",
            "refund_reason": None,
            "expected_success": True
        },
        {
            "name": "Dairy product (non-refundable)",
            "order_id": "34567",
            "item_description": "Fresh dairy milk 1 gallon",
            "refund_reason": "Changed my mind",
            "expected_success": False
        },
        {
            "name": "Perishable item (non-refundable)",
            "order_id": "45678",
            "item_description": "Perishable fruits basket",
            "refund_reason": "Delivery took too long",
            "expected_success": False
        },
        {
            "name": "Fresh produce (non-refundable)",
            "order_id": "56789",
            "item_description": "Fresh produce vegetable box",
            "refund_reason": "Quality issues",
            "expected_success": False
        },
        {
            "name": "Meat product (non-refundable)",
            "order_id": "67890",
            "item_description": "Premium meat selection",
            "refund_reason": "Wrong order",
            "expected_success": False
        },
        {
            "name": "Fish product (non-refundable)",
            "order_id": "78901",
            "item_description": "Fresh fish fillet",
            "refund_reason": "Smells bad",
            "expected_success": False
        },
        {
            "name": "Mixed case with non-refundable keyword",
            "order_id": "89012",
            "item_description": "Gift basket with DAIRY products",
            "refund_reason": "Allergic reaction",
            "expected_success": False
        }
    ]
    
    # Run each test case
    for i, test_case in enumerate(test_cases, 1):
        print(f"\nTest Case {i}: {test_case['name']}")
        print(f"Order ID: {test_case['order_id']}")
        print(f"Item Description: {test_case['item_description']}")
        print(f"Refund Reason: {test_case['refund_reason']}")
        
        try:
            # Create the tool
            tool = MakeRefundTool(
                order_id=test_case['order_id'],
                item_description=test_case['item_description'],
                refund_reason=test_case['refund_reason']
            )
            
            # Run the tool
            result = tool.run()
            print(f"Result: {result}")
            
            # Check if the result matches the expected outcome
            if test_case['expected_success']:
                print("✅ Test passed: Refund processed as expected")
            else:
                print("❌ Test failed: Refund should not have been processed")
                
        except ValueError as e:
            error_message = str(e)
            print(f"Error: {error_message}")
            
            # Check if the result matches the expected outcome
            if not test_case['expected_success']:
                print("✅ Test passed: Refund correctly rejected")
            else:
                print("❌ Test failed: Refund should have been processed")

if __name__ == "__main__":
    test_make_refund() 