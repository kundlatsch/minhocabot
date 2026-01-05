import discord
import yt_dlp
import asyncio
from config.settings import YDL_OPTIONS, FFMPEG_OPTIONS
from i18n.messages import t

class MusicService:
    def __init__(self, bot):
        self.bot = bot
        self.queues = {}
        self.loops = {}
        self.now_playing = {}

    def get_queue(self, guild_id):
        return self.queues.setdefault(guild_id, [])

    def is_looping(self, guild_id):
        return self.loops.setdefault(guild_id, False)

    async def play_next(self, ctx):
        guild_id = ctx.guild.id
        voice = ctx.voice_client

        if not voice:
            return

        if self.is_looping(guild_id) and guild_id in self.now_playing:
            song = self.now_playing[guild_id]
        else:
            queue = self.get_queue(guild_id)
            if not queue:
                self.now_playing.pop(guild_id, None)
                return
            song = queue.pop(0)
            self.now_playing[guild_id] = song

        source = discord.FFmpegPCMAudio(song["url"], **FFMPEG_OPTIONS)

        def after(error):
            if error:
                print(error)
            asyncio.run_coroutine_threadsafe(
                self.play_next(ctx), self.bot.loop
            )

        voice.play(source, after=after)
        await ctx.send(t("playing", title=song["title"]))

    def search(self, query):
        search = query if query.startswith("http") else f"ytsearch:{query}"
        with yt_dlp.YoutubeDL(YDL_OPTIONS) as ydl:
            info = ydl.extract_info(search, download=False)
            info = info["entries"][0] if "entries" in info else info
        return {"title": info["title"], "url": info["url"]}
