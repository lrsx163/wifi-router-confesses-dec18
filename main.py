"""One-line router confession entry.

Candidates considered:
1. NETGEAR_5G naming grudge - specific, but the setup takes too long.
2. Neighbor's baby monitor flirting on channel 6 - absurd, motive is thin.
3. Quitting at 11:47 over "one more episode" - good timing, familiar joke.
4. Refusing a sequel after fourteen 4K jump scares - strong, slightly long.
5. Dying at wedding vows beside microwaved fish - vivid, too many props.
6. Smart-fridge pact against 2 a.m. conspiracy videos - surprising, off-device.
7. Blinking SOS since March to be held - sweet, less deadpan.
8. Killing Wi-Fi at the good part to own one plot twist - short, deadpan,
   and the grudge could only come from surviving years of movie nights.
"""

import os

ENTRY = (
    "I kill the Wi-Fi right at the good part every night because after "
    "six years of your movie nights, I deserved one plot twist of my own."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
