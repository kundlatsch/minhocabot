from discord.ext import commands
from shared.voice import ensure_voice
from services.sound_service import SoundService
from i18n.messages import t

class Sounds(commands.Cog):
    def __init__(self, bot):
        self.sounds = SoundService()

    @commands.command()
    async def say(self, ctx):
        voice = await ensure_voice(ctx)
        if not voice:
            return

        sound = self.sounds.random_sound()
        if not sound:
            await ctx.send(t("no_sounds"))
            return

        self.sounds.play(voice, sound)
        await ctx.send(t("said", sound=sound))

async def setup(bot):
    await bot.add_cog(Sounds(bot))