import time
import sys

def nyanyikan_cerita_kita():
    lyrics_and_speed = [
        ("ceeeeeeriiitaa", 0.10),
        ("kita tak jauh berbeda", 0.08),
        ("got beat down by the world", 0.08),
        ("sometimes I wanna fold", 0.08),
        ("namun suratmu kan kuceritakan ke anak-anakku nanti", 0.08),
        ("bahwa aku pernah dicintaiii", 0.08),
        ("with everything you areee", 0.08)
    ]

    delays = [2.0, 1.5, 2.0, 1.5, 1.5, 1.5, 2.0]

    for i in range(len(lyrics_and_speed)):
        lyric, speed = lyrics_and_speed[i]
        time.sleep(delays[i])

        for char in lyric:
            sys.stdout.write(char)
            sys.stdout.flush()
            time.sleep(speed)
        print()

if __name__ == "__main__":
    nyanyikan_cerita_kita()
