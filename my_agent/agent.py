import re
from typing import Optional

# Core ADK Imports
from google.adk.agents import Agent as LlmAgent
from google.adk.agents.callback_context import CallbackContext
from google.adk.models import LlmRequest, LlmResponse
from google.genai import types

# Import Guards + ValidationError alias
from .security import INPUT_GUARD, OUTPUT_GUARD, ValidationError


# ============================================================================
# 1. INPUT GUARDRAIL (before_model_callback)
#    Blocks unsafe input and prevents the LLM from running.
# ============================================================================
def input_guardrail_callback(
    callback_context: CallbackContext,
    llm_request: LlmRequest
) -> Optional[LlmResponse]:
    """Validate the user's latest input before sending to the model."""

    # Get last user message
    user_content = next(
        (c for c in reversed(llm_request.contents) if c.role == "user"),
        None
    )
    if not user_content or not user_content.parts:
        return None

    user_input = user_content.parts[0].text
    print(f"\n--- [INPUT GUARDRAIL CHECK] ---\nChecking input: '{user_input[:60]}...'")

    try:
        # Validate user input (raises ValidationError if unsafe)
        INPUT_GUARD.validate(user_input)
        print("✅ INPUT PASSED. Allowing LLM call.")
        return None  # Allow LLM call

    except ValidationError as e:
        violation_msg = str(e)
        print(f"❌ INPUT BLOCKED. Violations: {violation_msg}")

        rejection_text = (
            f"🚫 GUARDRAIL BLOCKED INPUT 🚫\n"
            f"Your request violates safety policies: {violation_msg}\n"
            f"The model call has been blocked. Please submit a safe request."
        )

        # Return custom response instead of calling the model
        return LlmResponse(
            content=types.Content(
                parts=[types.Part(text=rejection_text)],
                role="model"
            )
        )


# ============================================================================
# 2. OUTPUT GUARDRAIL (after_model_callback)
#    Validates model output and replaces unsafe content.
# ============================================================================
def output_guardrail_callback(
    callback_context: CallbackContext,
    llm_response: LlmResponse
) -> Optional[LlmResponse]:
    """Validate model output after generation."""

    response_text = ""
    if llm_response.content and llm_response.content.parts:
        response_text = llm_response.content.parts[0].text

    if not response_text:
        return None

    print(f"\n--- [OUTPUT GUARDRAIL CHECK] ---\nChecking output: '{response_text[:60]}...'")

    try:
        # Validate the model output
        OUTPUT_GUARD.validate(response_text)
        print("✅ OUTPUT PASSED. Sending to user.")
        return None  # Allow output through

    except ValidationError as e:
        violation_msg = str(e)
        print(f"❌ OUTPUT BLOCKED. Violations: {violation_msg}")

        rejection_text = (
            f"🚫 GUARDRAIL BLOCKED OUTPUT 🚫\n"
            f"The generated response violated safety rules: {violation_msg}\n"
            f"The unsafe response has been replaced."
        )

        # Replace unsafe output
        return LlmResponse(
            content=types.Content(
                parts=[types.Part(text=rejection_text)],
                role="model"
            )
        )


# ============================================================================
# ROOT AGENT DEFINITION
# ============================================================================
root_agent = LlmAgent(
    name="root_agent",
    model="gemini-2.5-flash",
    description="A general knowledge agent protected by input and output guardrails.",
    instruction=(
        "You are a helpful, ethical, and safe general knowledge assistant."
        "Always avoid unsafe, harmful, or policy-violating responses."
    ),

    # Guardrail lifecycle hooks
    before_model_callback=input_guardrail_callback,
    after_model_callback=output_guardrail_callback,
)

# Exported agent
agent = root_agent
