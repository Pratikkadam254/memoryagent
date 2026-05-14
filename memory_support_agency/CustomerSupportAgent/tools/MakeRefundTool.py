from agency_swarm.tools import BaseTool
from pydantic import Field
from typing import Optional

class MakeRefundTool(BaseTool):
    """
    A tool to process refunds for customer orders, with validation to check if items are eligible for refund.
    This tool will check if the item description contains any non-refundable keywords and process the refund accordingly.
    """
    order_id: str = Field(
        ..., description="The unique identifier of the order to be refunded."
    )
    item_description: str = Field(
        ..., description="Description of the item to be refunded. This will be checked against non-refundable keywords."
    )
    refund_reason: Optional[str] = Field(
        None, description="Optional reason for the refund request."
    )

    def run(self):
        """
        Processes a refund request after validating if the item is eligible for refund.
        
        Raises:
            ValueError: If the item is not eligible for refund.
            
        Returns:
            A confirmation message indicating the refund has been processed.
        """
        # List of non-refundable keywords
        non_refundable_keywords = ["dairy", "perishable", "fresh produce", "meat", "fish"]
        
        # Convert item description to lowercase for case-insensitive comparison
        item_desc_lower = self.item_description.lower()
        
        # Check if the item description contains any non-refundable keywords
        for keyword in non_refundable_keywords:
            if keyword in item_desc_lower:
                raise ValueError(f"Refund cannot be processed. Items containing '{keyword}' are not eligible for refunds.")
        
        # If we get here, the item is eligible for refund
        # Format the confirmation message
        confirmation = f"Refund for order #{self.order_id} has been processed successfully."
        
        # Add the reason if provided
        if self.refund_reason:
            confirmation += f" Reason: {self.refund_reason}"
            
        return confirmation


if __name__ == "__main__":
    # Test with a refundable item
    try:
        refundable_tool = MakeRefundTool(
            order_id="12345", 
            item_description="Blue T-shirt size L",
            refund_reason="Item was wrong size"
        )
        print(refundable_tool.run())
    except ValueError as e:
        print(f"Error: {str(e)}")
    
    # Test with a non-refundable item
    try:
        non_refundable_tool = MakeRefundTool(
            order_id="67890", 
            item_description="Fresh dairy milk 1 gallon",
            refund_reason="Changed my mind"
        )
        print(non_refundable_tool.run())
    except ValueError as e:
        print(f"Error: {str(e)}") 