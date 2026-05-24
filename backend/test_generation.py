from app.slm.generation.response_generator import (
    ResponseGenerator
)

prompt = """

Farmer Query:
When should maize irrigation be done?

Backend Advisory:
Critical irrigation required
during tasseling stage.

Provide farmer-friendly answer.
"""

response = (
    ResponseGenerator.generate(
        prompt
    )
)

print(response)
