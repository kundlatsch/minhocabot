import discord
from i18n.messages import t

async def ensure_voice(ctx):
    if ctx.author.voice is None:
        await ctx.send(t("join_voice"))
        return None

    if not ctx.voice_client:
        return await ctx.author.voice.channel.connect()

    return ctx.voice_client
