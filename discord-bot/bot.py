from pypresence import Presence
import time

# Discord Bot Bilgileri
CLIENT_ID = "1530178531714142268"

# Rich Presence Başlat
presence = Presence(CLIENT_ID)
presence.connect()

while True:
    presence.update(
        state="Learning to Code 💻",
        details="Aspiring Developer",
        large_image="python"
    )
    time.sleep(15)