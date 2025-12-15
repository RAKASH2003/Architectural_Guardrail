# Arch Guardrail - LLM Guardrails Implementation

A Python project demonstrating architecture guardrails for Large Language Model (LLM) agents using Google's ADK framework with input/output validation and safety policies.

## Overview

This project implements a robust safety framework for LLM-powered agents by integrating guardrails that validate both user inputs and model outputs. It prevents unsafe content from reaching the model and blocks potentially harmful responses before they reach users.

### Key Features

- **Input Guardrails**: Validates user inputs before sending them to the LLM
- **Output Guardrails**: Validates LLM-generated responses before presenting them to users
- **Multi-Layer Validation**: Checks for PII (Personally Identifiable Information), toxic language, and profanity
- **Google ADK Integration**: Built on Google's Agent Development Kit for seamless LLM integration
- **Custom Response Handling**: Replaces unsafe content with appropriate rejection messages

## Project Structure

```
Arch_guardrail/
├── my_agent/
│   ├── __init__.py          # Package initialization
│   ├── agent.py             # Core agent with guardrail callbacks
│   └── security.py          # Guardrail definitions and validators
└── README.md               # This file
```

## Components

### `agent.py`
Contains the main agent implementation with two callback functions:

- **`input_guardrail_callback()`**: Executes before LLM inference
  - Validates the latest user message
  - Blocks unsafe input and returns a rejection response
  - Prevents unsafe content from reaching the model
  
- **`output_guardrail_callback()`**: Executes after LLM inference
  - Validates the generated response
  - Replaces unsafe output with safe rejection messages
  - Ensures users never receive harmful content

### `security.py`
Defines all guardrail validators and validation logic:

- **PII_GUARD**: Detects personally identifiable information
- **TOXIC_GUARD**: Identifies toxic or harmful language
- **PROFANITY_GUARD**: Filters profanity
- **INPUT_GUARD**: Combined validator for input validation
- **OUTPUT_GUARD**: Combined validator for output validation

## Installation

1. **Clone/Navigate to the project**:
   ```bash
   cd Arch_guardrail
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Required packages**:
   - `google-adk-agents` - Google's Agent Development Kit
   - `guardrails-ai` - Guardrails framework for LLM validation
   - `google-genai` - Google Generative AI SDK

## Usage

### Running the Agent

```bash
adk run my_agent
```

### Integration Example

```python
from my_agent.agent import input_guardrail_callback, output_guardrail_callback
from my_agent.security import INPUT_GUARD, OUTPUT_GUARD

# Register callbacks with your agent
agent.before_model_callback = input_guardrail_callback
agent.after_model_callback = output_guardrail_callback
```

## Guardrail Validation Flow

```
User Input
    ↓
INPUT GUARDRAIL CHECK
    ├─ Detects PII
    ├─ Checks for toxic language
    ├─ Filters profanity
    └─ ✅ PASS → Send to LLM || ❌ FAIL → Return rejection
    ↓
LLM Processing
    ↓
OUTPUT GUARDRAIL CHECK
    ├─ Detects PII
    ├─ Checks for toxic language
    ├─ Filters profanity
    └─ ✅ PASS → Send to user || ❌ FAIL → Return rejection
    ↓
User Response
```

## Safety Policies

This implementation enforces the following safety policies:

1. **PII Protection**: Blocks inputs and outputs containing personally identifiable information
2. **Non-Toxic Content**: Rejects toxic or hostile language
3. **Profanity Filtering**: Removes or blocks profane language

## Logging & Feedback

The agent provides detailed console output for debugging:

```
--- [INPUT GUARDRAIL CHECK] ---
Checking input: 'Your input...'
✅ INPUT PASSED. Allowing LLM call.

--- [OUTPUT GUARDRAIL CHECK] ---
Checking output: 'Generated response...'
✅ OUTPUT PASSED. Sending to user.
```

When violations are detected:

```
--- [INPUT GUARDRAIL CHECK] ---
Checking input: 'Unsafe content...'
❌ INPUT BLOCKED. Violations: [violation_details]
```

## Error Handling

The system uses `ValidationError` exceptions from the Guardrails library to signal when content violates safety policies. These exceptions are caught gracefully and converted into user-friendly rejection messages.

## Configuration

### Customizing Validators

Edit `security.py` to:
- Add/remove validators from INPUT_GUARD or OUTPUT_GUARD
- Modify validator parameters
- Create custom validation rules

### Changing Rejection Messages

Edit the rejection message templates in `agent.py`:

```python
rejection_text = (
    f"🚫 GUARDRAIL BLOCKED INPUT 🚫\n"
    f"Your request violates safety policies: {violation_msg}\n"
    f"The model call has been blocked. Please submit a safe request."
)
```

## Dependencies

- **google-adk-agents**: Agent Development Kit for Google AI
- **guardrails-ai**: Framework for guardrails and validation
- **google-genai**: Google Generative AI API client

## Contributing

To extend this implementation:

1. Add new validators to `security.py`
2. Register them in INPUT_GUARD or OUTPUT_GUARD classes
3. Update the callback logic in `agent.py` if needed
4. Test with various inputs to ensure proper filtering

## License

[Specify your license here]

## Support

For issues or questions:
- Check the Guardrails documentation: https://docs.guardrailsai.com/
- Review Google ADK documentation: https://ai.google.dev/adk/docs/
- Examine console logs for detailed validation messages

---

**Note**: This implementation prioritizes safety by default. If legitimate use cases are being blocked, adjust the validators or implement custom validation rules tailored to your specific requirements.
