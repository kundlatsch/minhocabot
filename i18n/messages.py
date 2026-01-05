from config.settings import LANG, PREFIX

MESSAGES = {
    "pt": {
        "bot_ready": "🤖 Conectado como {user}",
        "join_voice": "❌ Entre em um canal de voz primeiro.",
        "playing": "🎶 Tocando: **{title}**",
        "added_queue": "➕ Adicionado à fila: **{title}**",
        "skipped": "⏭️ Música pulada",
        "paused": "⏸️ Pausado",
        "resumed": "▶️ Retomado",
        "loop_on": "🔁 Ligado",
        "loop_off": "➡️ Desligado",
        "queue_empty": "📭 Fila vazia",
        "queue_title": "📜 **Fila:**",
        "left": "👋 Saí do canal",
        "no_sounds": "❌ Nenhum arquivo .wav encontrado na pasta sounds.",
        "said": "🗣️ **MinhocaBot disse:** `{sound}`",
        "help": (
            f"🤖 **MinhocaBot – Comandos**\n\n"
            f"🎶 **Música**\n"
            f"`{PREFIX}play <url ou nome>` (`{PREFIX}p`) → Toca música ou busca no YouTube\n"
            f"`{PREFIX}skip` (`{PREFIX}s`) → Pula a música atual\n"
            f"`{PREFIX}pause` (`{PREFIX}pa`) → Pausa a música\n"
            f"`{PREFIX}resume` (`{PREFIX}r`) → Retoma a música\n"
            f"`{PREFIX}loop` (`{PREFIX}l`) → Liga/desliga loop da música atual\n"
            f"`{PREFIX}queue` (`{PREFIX}q`) → Mostra a fila\n"
            f"`{PREFIX}leave` → Sai do canal de voz\n\n"
            f"🗣️ **Sons**\n"
            f"`{PREFIX}say` → Toca um som de minhoca aleatório\n\n"
            f"💡 **Dica**\n"
            f"Você pode usar **nome da música** sem URL:\n"
            f"`{PREFIX}p bohemian rhapsody`\n"
        )
    },
    "en": {
        "bot_ready": "🤖 Logged in as {user}",
        "join_voice": "❌ You must be in a voice channel first.",
        "playing": "🎶 Now playing: **{title}**",
        "added_queue": "➕ Added to queue: **{title}**",
        "skipped": "⏭️ Track skipped",
        "paused": "⏸️ Paused",
        "resumed": "▶️ Resumed",
        "loop_on": "🔁 Enabled",
        "loop_off": "➡️ Disabled",
        "queue_empty": "📭 Queue is empty",
        "queue_title": "📜 **Queue:**",
        "left": "👋 Left the channel",
        "no_sounds": "❌ No .wav files found in sounds folder.",
        "said": "🗣️ **MinhocaBot said:** `{sound}`",
        "help": (
            f"🤖 **MinhocaBot – Commands**\n\n"
            f"🎶 **Music**\n"
            f"`{PREFIX}play <url or name>` (`{PREFIX}p`) → Play music or search on YouTube\n"
            f"`{PREFIX}skip` (`{PREFIX}s`) → Skip current track\n"
            f"`{PREFIX}pause` (`{PREFIX}pa`) → Pause playback\n"
            f"`{PREFIX}resume` (`{PREFIX}r`) → Resume playback\n"
            f"`{PREFIX}loop` (`{PREFIX}l`) → Toggle loop\n"
            f"`{PREFIX}queue` (`{PREFIX}q`) → Show queue\n"
            f"`{PREFIX}leave` → Leave voice channel\n\n"
            f"🗣️ **Sounds**\n"
            f"`{PREFIX}say` → Play a random sound from Worms Armageddon\n\n"
            f"💡 **Tip**\n"
            f"You can use **song names** without URL:\n"
            f"`{PREFIX}p bohemian rhapsody`\n"
        )
    }
}

def t(key, **kwargs):
    return MESSAGES.get(LANG, MESSAGES["pt"]).get(key, key).format(**kwargs)
