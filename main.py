import discord
from discord.ext import commands
import os
from dotenv import load_dotenv

load_dotenv()

intents = discord.Intents.default()
intents.members = True
intents.message_content = True

bot = commands.Bot(command_prefix="/", intents=intents)

@bot.event
async def on_ready():
    print(f'{bot.user} is online!')
    try:
        synced = await bot.tree.sync()
        print(f"Synced {len(synced)} command(s)")
    except Exception as e:
        print(f"Failed to sync commands: {e}")

# Load reaction_roles cog
async def load_cogs():
    await bot.load_extension('commands.reaction_roles')
    await bot.load_extension('commands.ai_helper')

@bot.event
async def on_connect():
    await load_cogs()

bot.run(os.getenv('DISCORD_TOKEN'))