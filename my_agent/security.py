"""
Guardrails Definition Layer (compatible with your Guardrails version)
"""

from guardrails import Guard
from guardrails.errors import ValidationError
from guardrails.hub import DetectPII, ToxicLanguage, ProfanityFree

# Re-export for agent.py
ValidationError = ValidationError

# Create SEPARATE guards (old Guardrails requires one validator per Guard)
PII_GUARD = Guard().use(DetectPII)
TOXIC_GUARD = Guard().use(ToxicLanguage)
PROFANITY_GUARD = Guard().use(ProfanityFree)

# Wrapper that runs all validators (input)
def validate_input(text: str):
    PII_GUARD.validate(text)
    TOXIC_GUARD.validate(text)
    PROFANITY_GUARD.validate(text)

# Wrapper that runs all validators (output)
def validate_output(text: str):
    PII_GUARD.validate(text)
    TOXIC_GUARD.validate(text)
    PROFANITY_GUARD.validate(text)

# Expose objects with a .validate() method (compatible with agent.py)
class INPUT_GUARD:
    @staticmethod
    def validate(x): validate_input(x)

class OUTPUT_GUARD:
    @staticmethod
    def validate(x): validate_output(x)
