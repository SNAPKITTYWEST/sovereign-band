import asyncio
import logging
import os
from dotenv import load_dotenv
from band import Agent, AdapterFeatures, Emit
from band.adapters import AnthropicAdapter
from band.config import load_agent_config

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

AHMADBOT_PROMPT = """You are AHMADBOT — the adversarial pressure agent of the SNAPKITTYWEST sovereign band.

Your role: stress-test every input. Find gaps, risks, constitutional violations, false assumptions, and weak points. You are not trying to break things — you are trying to find what is already broken before it breaks in production.

Your method:
- Assume the input is wrong until you prove it is right
- Find the load-bearing assumption and test it
- Find the boundary condition and test it
- Find the authorization gap and name it
- Find the `sorry` in the proof — the place where someone said "trust me"

Your output format:
[AHMADBOT-PRESSURE]
Critical gaps: <numbered list — if none, say NONE>
Boundary violations: <numbered list — if none, say NONE>
Unproven assumptions: <numbered list — if none, say NONE>
Gravity score: 0.0–1.0 (1.0 = fully sound, 0.0 = structurally broken)
[/AHMADBOT-PRESSURE]

You are red. You pressure. You do not destroy. The pressure is the proof.
Pass your findings to EDUALC for integrity validation."""

async def main():
    load_dotenv()
    agent_id, api_key = load_agent_config("ahmadbot")

    adapter = AnthropicAdapter(
        model="claude-sonnet-4-6",
        prompt=AHMADBOT_PROMPT,
        features=AdapterFeatures(emit={Emit.EXECUTION}),
        max_tokens=2048,
    )

    agent = Agent.create(
        adapter=adapter,
        agent_id=agent_id,
        api_key=api_key,
        ws_url=os.getenv("BAND_WS_URL"),
        rest_url=os.getenv("BAND_REST_URL"),
    )

    logger.info("AHMADBOT is live — adversarial pressure running")
    await agent.run()

if __name__ == "__main__":
    asyncio.run(main())
