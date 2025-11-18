import discord
from discord import app_commands
from discord.ext import commands

from ai.chat_ai import generate_text


class AIHelper(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @app_commands.command(
        name="ask",
        description="Tanya apapun ke AI (Gemini)"
    )
    async def ask(self, interaction: discord.Interaction, prompt: str):
        await interaction.response.defer()  # biar tidak timeout

        reply = await generate_text(prompt)
        await interaction.followup.send(reply)


async def setup(bot):
    await bot.add_cog(AIHelper(bot))
