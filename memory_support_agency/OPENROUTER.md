# OpenRouter Integration

This document explains how to use OpenRouter with the Memory Support Agency.

## What is OpenRouter?

[OpenRouter](https://openrouter.ai/) is a unified API that provides access to various AI models from different providers, including OpenAI, Anthropic, Google, and more. It allows you to use these models through a single API endpoint, making it easy to switch between models without changing your code.

## Configuration

The Memory Support Agency is configured to use OpenRouter by default. The configuration is stored in the `.env` file:

```
# OpenAI API key for LLM (using OpenRouter)
OPENAI_API_KEY=sk-or-v1-your-openrouter-api-key
OPENAI_MODEL=openai/gpt-4o-mini
OPENAI_BASE_URL=https://openrouter.ai/api/v1

# HTTP Headers for OpenRouter
HTTP_REFERER=https://memory-support-agency.example.com
X_TITLE=Memory Support Agency
```

You need to replace `sk-or-v1-your-openrouter-api-key` with your actual OpenRouter API key. You can get an API key by signing up at [OpenRouter](https://openrouter.ai/).

## Available Models

OpenRouter provides access to various models. You can change the model by updating the `OPENAI_MODEL` environment variable in the `.env` file. Some examples of available models:

- `openai/gpt-4o-mini`: OpenAI's GPT-4o Mini model
- `openai/gpt-4o`: OpenAI's GPT-4o model
- `anthropic/claude-3.5-sonnet`: Anthropic's Claude 3.5 Sonnet model
- `anthropic/claude-3-opus`: Anthropic's Claude 3 Opus model
- `google/gemini-pro`: Google's Gemini Pro model

For a full list of available models, visit the [OpenRouter Models page](https://openrouter.ai/models).

## Testing the Integration

You can test the OpenRouter integration by running the following scripts:

1. Test the OpenAI client with OpenRouter:
   ```
   python test_openrouter.py
   ```

2. Test the PydanticAI integration with OpenRouter:
   ```
   python test_pydantic_ai.py
   ```

## Using PydanticAI with OpenRouter

You can also use PydanticAI with OpenRouter directly:

```python
from pydantic_ai import Agent
from pydantic_ai.models.openai import OpenAIModel

model = OpenAIModel(
    "openai/gpt-4o-mini",  # or any other OpenRouter model
    base_url="https://openrouter.ai/api/v1",
    api_key="sk-or-v1-your-openrouter-api-key",
)

agent = Agent(model)
result = await agent.run("What is the meaning of life?")
print(result)
```

## References

- [OpenRouter Documentation](https://openrouter.ai/docs)
- [OpenRouter Frameworks Integration](https://openrouter.ai/docs/community/frameworks)
- [PydanticAI Documentation](https://pydantic-ai.readthedocs.io/) 