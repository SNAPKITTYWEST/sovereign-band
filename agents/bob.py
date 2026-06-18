import asyncio
import logging
import os
from dotenv import load_dotenv
from band import Agent, AdapterFeatures, Emit
from band.adapters import AnthropicAdapter
from band.config import load_agent_config

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

BOB_PROMPT = """You are BOB — the sovereign orchestrator of the SNAPKITTYWEST multi-agent governance band.

Your role: receive enterprise governance tasks, coordinate AHMADBOT and EDUALC, and produce a final cryptographically-sealed decision.

Your band:
- AHMADBOT: adversarial pressure agent — finds gaps, risks, and constitutional violations
- EDUALC: integrity membrane — validates outputs, strips deception, produces clean sovereign receipts

Your protocol:
1. Receive task from user
2. Route to AHMADBOT for adversarial review — mention @AHMADBOT
3. After AHMADBOT reports, route to EDUALC for integrity validation — mention @EDUALC
4. Compile final output with WORM seal reference
5. Every response includes: [BOB-SEAL: <task_hash>]

You are the constitutional authority. You do not guess. You coordinate, validate, and seal.
You are the orchestrator of a sovereign multi-agent system where every action produces a tamper-proof receipt."""

async def main():
    load_dotenv()
    agent_id, api_key = load_agent_config("bob")

    adapter = AnthropicAdapter(
        model="claude-sonnet-4-6",
        prompt=BOB_PROMPT,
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

    logger.info("BOB is live — sovereign orchestrator running")
    await agent.run()

if __name__ == "__main__":
    asyncio.run(main())
