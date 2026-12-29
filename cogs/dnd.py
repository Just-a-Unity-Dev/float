import logging

from discord.ext import commands
from discord import app_commands

from classes.modifiers import load_modifiers


class DNDCog(
    commands.Cog,
    name="D&D 5e",
    description="Ability modifiers for this bot's ruleset."
):
    def __init__(self, client: commands.Bot) -> None:
        self.client = client
        try:
            self.modifiers = load_modifiers()
        except (OSError, ValueError) as error:
            logging.error("Could not load modifiers.json: %s", error)
            self.modifiers = {}

    @commands.hybrid_command(
            name="modifier",
            aliases=["mod"],
            brief="get ability modifier.",
            description="with a score, get the appropriate modifier."
    )
    @app_commands.allowed_installs(guilds=True, users=True)
    async def modifier(self, ctx: commands.Context, score: int):
        if not self.modifiers:
            return await ctx.reply("the modifier table is unavailable.")
        if score not in self.modifiers:
            return await ctx.reply(f"score **{score}** has no configured modifier.")
        await ctx.reply(f"**{score}**: mod `{self.modifiers[score]}`.")


async def setup(client: commands.Bot) -> None:
    await client.add_cog(DNDCog(client))
