from discord.ext import commands
from shared.voice import ensure_voice
from services.music_service import MusicService
from i18n.messages import t

class Music(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        self.music = MusicService(bot)

    @commands.command(aliases=["p"])
    async def play(self, ctx, *, query: str):
        voice = await ensure_voice(ctx)
        if not voice:
            return

        song = self.music.search(query)
        self.music.get_queue(ctx.guild.id).append(song)

        await ctx.send(t("added_queue", title=song["title"]))

        if not voice.is_playing():
            await self.music.play_next(ctx)

    @commands.command(aliases=["s"])
    async def skip(self, ctx):
        if ctx.voice_client:
            ctx.voice_client.stop()
            await ctx.send(t("skipped"))

    @commands.command(aliases=["pa"])
    async def pause(self, ctx):
        if ctx.voice_client:
            ctx.voice_client.pause()
            await ctx.send(t("paused"))

    @commands.command(aliases=["r"])
    async def resume(self, ctx):
        if ctx.voice_client:
            ctx.voice_client.resume()
            await ctx.send(t("resumed"))

    @commands.command(aliases=["l"])
    async def loop(self, ctx):
        gid = ctx.guild.id
        self.music.loops[gid] = not self.music.is_looping(gid)
        await ctx.send(
            t("loop_on") if self.music.loops[gid] else t("loop_off")
        )

    @commands.command(aliases=["q"])
    async def queue(self, ctx):
        q = self.music.get_queue(ctx.guild.id)
        if not q:
            await ctx.send(t("queue_empty"))
            return

        msg = "\n".join(
            f"{i+1}. {s['title']}" for i, s in enumerate(q)
        )
        await ctx.send(f"{t('queue_title')}\n{msg}")

async def setup(bot):
    await bot.add_cog(Music(bot))