# { "Depends": "py-genlayer:1jb45aa8ynh2a9c9xn3b7qqh8sm5q93hwfp7jqmwsfhh8jpz09h6" }

from genlayer import *
import json


class AgreementVerifier(gl.Contract):

    agreement: str
    claim: str
    result: str

    def __init__(self):
        self.agreement = ""
        self.claim = ""
        self.result = ""

    @gl.public.write
    def verify_agreement(self, agreement: str, claim: str) -> str:

        def evaluate():
            prompt = f"""
You are verifying whether a claim satisfies an agreement.

AGREEMENT:
{agreement}

CLAIM:
{claim}

Return ONLY JSON in this format:

{{
  "verified": true,
  "reason": "short explanation"
}}

Rules:
- verified must be true only if the claim satisfies the agreement.
- verified must be false if the claim contradicts or fails to satisfy the agreement.
- Do not invent information.
"""

            response = gl.nondet.exec_prompt(prompt)
            return json.loads(response)

        def validator(leader_result):
            if not isinstance(leader_result, gl.vm.Return):
                return False

            validator_result = evaluate()

            leader_data = leader_result.calldata

            return (
                leader_data["verified"]
                == validator_result["verified"]
            )

        result = gl.vm.run_nondet_unsafe(
            evaluate,
            validator
        )

        self.agreement = agreement
        self.claim = claim
        self.result = json.dumps(result)

        return self.result

    @gl.public.view
    def get_result(self) -> str:
        return self.result
