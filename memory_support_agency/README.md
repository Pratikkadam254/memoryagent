# Memory Support Agency

A customer support agency with long-term memory capabilities using the Agency Swarm framework and Mem0.ai API.

## Features

- ✅ Long-term memory storage for customer interactions
- ✅ Semantic search of past customer conversations
- ✅ Memory management (add, search, delete)
- ✅ Refund processing with validation logic
- ✅ Easy to extend with additional capabilities

## Architecture

This agency consists of a single Customer Support Agent with four main tools:

1. **AddMemoryTool**: Stores customer messages in Mem0.ai
2. **SearchMemoryTool**: Retrieves relevant past conversations
3. **DeleteMemoryTool**: Removes specific memories when no longer needed
4. **MakeRefundTool**: Processes refunds with validation for non-refundable items

## Requirements

- Python 3.8+
- Mem0.ai API key (sign up at https://mem0.ai)

## Setup

1. **Clone this repository**:
   ```
   git clone <repository_url>
   cd memory_support_agency
   ```

2. **Install dependencies**:
   ```
   pip install -r requirements.txt
   ```

3. **Set up environment variables**:
   - Rename `.env.example` to `.env`
   - Add your Mem0.ai API key to the `.env` file
   ```
   MEMO_API_KEY=your_api_key_here
   ```

## Usage

Run the agency in terminal demo mode:

```
python agency.py
```

When interacting with the agency, you can:

- Add memories with a user ID: "Please save this note for user123: They prefer email contact."
- Search for past information: "What do we know about user456?"
- Delete specific memories: "Delete memory abc123"
- Process refunds: "Process a refund for order #12345 for a damaged t-shirt"

## Extending the Agency

To extend this agency:

1. Add new tools in the `CustomerSupportAgent/tools/` directory
2. Update the agent instructions in `CustomerSupportAgent/instructions.md`
3. If adding new agents, update the communication flows in `agency.py`

## License

This project is licensed under the MIT License - see the LICENSE file for details. 