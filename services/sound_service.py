import os
import random
import discord
from i18n.messages import t

class SoundService:
    def __init__(self, sounds_path="sounds"):
        self.sounds_path = sounds_path

    def random_sound(self):
        files = [
            f for f in os.listdir(self.sounds_path)
            if f.lower().endswith(".wav")
        ]
        if not files:
            return None
        return random.choice(files)

    def play(self, voice_client, sound):
        source = discord.FFmpegPCMAudio(
            os.path.join(self.sounds_path, sound)
        )
        if voice_client.is_playing():
            voice_client.stop()
        voice_client.play(source)
