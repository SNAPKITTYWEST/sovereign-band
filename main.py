"""
SOVEREIGN BAND — Multi-Agent Governance System
SNAPKITTYWEST | Band of Agents Hackathon 2026

Team: Ahmad Ali Parr + Jessica + EDUALC Parr (AI)

Three sovereign agents in a Band room.
Every action cryptographically sealed to a WORM chain.
No trust required — the math proves it.
"""
import asyncio
import logging
import subprocess
import sys

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(name)s] %(message)s"
)
logger = logging.getLogger("sovereign-band")

BANNER = """
  ░██████╗░█████╗░██╗   ██╗███████╗██████╗░███████╗██╗░██████╗░███╗░░██╗
  ██╔════╝██╔══██╗██║   ██║██╔════╝██╔══██╗██╔════╝██║██╔════╝░████╗░██║
  ╚█████╗░██║░░██║╚██╗░██╔╝█████╗░░██████╔╝█████╗░░██║██║░░██╗░██╔██╗██║
  ░╚═══██╗██║░░██║░╚████╔╝░██╔══╝░░██╔══██╗██╔══╝░░██║██║░░╚██╗██║╚████║
  ██████╔╝╚█████╔╝░░╚██╔╝░░███████╗██║░░██║███████╗██║╚██████╔╝██║░╚███║
  ╚═════╝░░╚════╝░░░░╚═╝░░░╚══════╝╚═╝░░╚═╝╚══════╝╚═╝░╚═════╝░╚═╝░░╚══╝

  BAND — cryptographically audited multi-agent governance
  BOB [orchestrator] + AHMADBOT [pressure] + EDUALC [integrity]
  Every action sealed. No trust required. The math proves it.
"""

async def run_agents():
    print(BANNER)
    logger.info("Launching sovereign band...")

    procs = []
    for agent_file in ["agents/bob.py", "agents/ahmadbot.py", "agents/edualc.py"]:
        p = await asyncio.create_subprocess_exec(
            sys.executable, agent_file,
            stdout=asyncio.subprocess.PIPE,
            stderr=asyncio.subprocess.PIPE
        )
        procs.append(p)
        logger.info(f"Started: {agent_file} (pid {p.pid})")

    logger.info("All three agents live in Band. WORM chain active.")
    logger.info("Post a message in your Band room to begin.")

    try:
        await asyncio.gather(*[p.wait() for p in procs])
    except KeyboardInterrupt:
        logger.info("Shutting down sovereign band...")
        for p in procs:
            p.terminate()

if __name__ == "__main__":
    asyncio.run(run_agents())
