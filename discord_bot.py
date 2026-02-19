"""
discord_bot.py — minimal discord.py (v2+) bot skeleton.

Usage:
  1) Set environment variable DISCORD_TOKEN to your bot token.
     (optional) Set DISCORD_GUILD_ID to a guild ID for instant command sync.
  2) Run: python discord_bot.py

Features:
  - /ping (returns latency)
  - /echo <text> (echoes back provided text)

Notes:
  - Uses only slash (application) commands so MESSAGE_CONTENT intent is not required.
  - Make sure your bot has the `applications.commands` scope in OAuth2.
"""

import os
import sys
import logging

import discord
from discord import app_commands
from discord.ext import commands

# --- configuration ---------------------------------------------------------
TOKEN = os.getenv("DISCORD_TOKEN")
GUILD_ID = os.getenv("DISCORD_GUILD_ID")  # optional; set to speed up command sync during development

# --- logging ----------------------------------------------------------------
logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
log = logging.getLogger(__name__)

# --- bot setup --------------------------------------------------------------
intents = discord.Intents.default()  # no privileged intents required for slash commands
bot = commands.Bot(command_prefix="!", intents=intents)

# --- events & commands -----------------------------------------------------
@bot.event
async def on_ready():
    log.info("Bot ready: %s (id=%s)", bot.user, bot.user.id)

    # sync application commands (to a guild if GUILD_ID is provided)
    try:
        if GUILD_ID:
            guild = discord.Object(id=int(GUILD_ID))
            await bot.tree.sync(guild=guild)
            log.info("Synced commands to guild %s", GUILD_ID)
        else:
            await bot.tree.sync()
            log.info("Synced global commands")
    except Exception as exc:
        log.exception("Failed to sync commands: %s", exc)


@bot.tree.command(name="ping", description="Check bot latency")
async def ping(interaction: discord.Interaction):
    """Returns websocket latency in milliseconds."""
    await interaction.response.send_message(f"Pong! {bot.latency * 1000:.0f} ms")


@bot.tree.command(name="echo", description="Echo back the provided text")
@app_commands.describe(text="Text to echo back")
async def echo(interaction: discord.Interaction, text: str):
    """Echo command for quick testing."""
    await interaction.response.send_message(text)


# --- entry point -----------------------------------------------------------
if __name__ == "__main__":
    if not TOKEN:
        log.error("DISCORD_TOKEN environment variable is not set. Exiting.")
        sys.exit(1)

    # run the bot
    bot.run(TOKEN)
