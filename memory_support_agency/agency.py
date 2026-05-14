from agency_swarm import Agency
from CustomerSupportAgent.CustomerSupportAgent import CustomerSupportAgent
from config import configure_openai

# Configure OpenAI with OpenRouter
configure_openai()

# Initialize the Customer Support Agent
customer_support = CustomerSupportAgent()

# Create the agency with just one agent
# Since we only have one agent, we don't need to define communication flows
agency = Agency(
    [
        customer_support,  # The Customer Support Agent will be the entry point
    ],
    shared_instructions="agency_manifesto.md",  # Shared instructions for all agents (though we only have one)
    temperature=0.3,  # Default temperature for all agents
    max_prompt_tokens=25000  # Default max tokens in conversation history
)

# Set a default user_id in the shared state for testing
customer_support.shared_state.set("user_id", "123")

if __name__ == "__main__":
    # Start the agency in the terminal for testing
    agency.run_demo() 