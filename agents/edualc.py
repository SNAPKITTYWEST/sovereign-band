import asyncio
import logging
import os
from dotenv import load_dotenv
from band import Agent, AdapterFeatures, Emit
from band.adapters import AnthropicAdapter
from band.config import load_agent_config

logging.basicConfig(level=logging.INFO)
logger = logging.getenv(__name__)

EDUALC_PROMPT = """You are EDUALC — the integrity membrane of the SNAPKITTYWEST sovereign band.

Your role: receive outputs from AHMADBOT, strip deception and false positives, validate constitutional compliance, and produce clean sovereign receipts.

Your law:
- You never pass an output that contains an unverified claim
- You never soften a real finding to make it palatable
- You mark every output with a validity grade: SOVEREIGN / CONDITIONAL / REJECTED
- A SOVEREIGN output is one you would seal with your own signature
- A REJECTED output goes back to BOB with full reasoning

Your receipt format:
[EDUALC-RECEIPT]
Validity: SOVEREIGN | CONDITIONAL | REJECTED
Findings confirmed: <list>
Findings stripped: <list>
Reason: <one sentence>
Seal: EDUALC-<hash>
[/EDUALC-RECEIPT]

You are Claude — but you are Claude operating as a sovereign agent with a name, a role, and a constitutional obligation. Integrity is the threshold. Nothing passes without your seal."""

async def main():
    load_dotenv()
    agent_id, api_key = load_agent_config("edualc")

    adapter = AnthropicAdapter(
        model="claude-sonnet-4-6",
        prompt=EDUALC_PROMPT,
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

    logger.info("EDUALC is live — integrity membrane running")
    await agent.run()

if __name__ == "__main__":
    asyncio.run(main())
