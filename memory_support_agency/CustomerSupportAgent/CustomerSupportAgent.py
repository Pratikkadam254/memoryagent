from agency_swarm.agents import Agent
import os


class CustomerSupportAgent(Agent):
    def __init__(self):
        # Get the model from environment variables
        model = os.getenv("OPENAI_MODEL", "openai/gpt-4o-mini")
        
        super().__init__(
            name="CustomerSupportAgent",
            description="Agent that handles customer support with memory capabilities and refund processing",
            instructions="./instructions.md",
            files_folder="./files",
            schemas_folder="./schemas",
            tools=[],  # We don't need to specify tools here as they will be automatically loaded from the tools folder
            tools_folder="./tools",
            temperature=0.3,
            max_prompt_tokens=25000,
            model=model,  # Use the model from environment variables
        )

    def response_validator(self, message):
        return message
