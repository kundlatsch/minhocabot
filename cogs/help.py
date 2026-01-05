from discord.ext import commands
from i18n.messages import t


class Help(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command(name="help", aliases=["h"])
    async def help(self, ctx):
        await ctx.send(t("help"))

async def setup(bot):
    await bot.add_cog(Help(bot))