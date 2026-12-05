import importlib
import logging.config
import os
from pathlib import Path
import asyncio
from .token_provider import get_token_for_bot

source_path = Path(__file__).resolve()
source_dir = source_path.parent


logging.config.fileConfig(Path(source_dir / "logging.ini"))

LOG = logging.getLogger(__name__)

# Bot name -> module with a discord `client`. Modules are imported only when enabled:
# rba_bot reads its eBird secret at import time.
BOT_MODULES = {
    "agree": ".agree.agree_bot",
    "rba": ".rare_bird_alerts.rba_bot",
}

# Comma-separated, e.g. ENABLED_BOTS=agree. Defaults to every bot.
enabled_bots = [
    name.strip()
    for name in os.getenv("ENABLED_BOTS", "rba,agree").split(",")
    if name.strip()
]

unknown = [name for name in enabled_bots if name not in BOT_MODULES]
if unknown:
    raise SystemExit(f"Unknown bot(s) in ENABLED_BOTS: {', '.join(unknown)}")
if not enabled_bots:
    raise SystemExit("ENABLED_BOTS is empty")

loop = asyncio.new_event_loop()
asyncio.set_event_loop(loop)

for name in enabled_bots:
    client = importlib.import_module(BOT_MODULES[name], __package__).client
    token = get_token_for_bot(name)
    LOG.info("Starting \"%s\" bot", name)
    loop.create_task(client.start(token))

loop.run_forever()
