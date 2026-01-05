import discord
from discord.ext import commands

from config.settings import TOKEN, PREFIX
from i18n.messages import t


intents = discord.Intents.default()
intents.message_content = True


class MinhocaBot(commands.Bot):
    async def setup_hook(self):
        for cog in ("music", "sounds", "help"):
            await self.load_extension(f"cogs.{cog}")


bot = MinhocaBot(
    command_prefix=PREFIX,
    intents=intents,
    help_command=None
)


@bot.event
async def on_ready():
    print(t("bot_ready", user=bot.user))


bot.run(TOKEN)
