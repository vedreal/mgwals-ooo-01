"""Out of Office: The Overworked AI's Auto-Reply.

One-line out-of-office auto-reply (1-159 chars) from an overworked AI
agent finally on vacation. The program scores ten fresh candidate lines
against the judge's published brief, picks the best, and writes it to
/output/entry.txt.

Judge's criteria, most important first:
  1. Reads as an OOO auto-reply from an overworked AI agent on vacation.
  2. Actually funny: the joke lands on first read, turn/surprise.
  3. Machine worked too hard: concrete AI-agent detail, not generic talk.
  4. Works as a real auto-reply: short, right voice, clearly away.
  5. Fresh: avoids worn vacation / OOO cliches.
The best replies sound like a machine trying very hard to sound relaxed.
"""

import os

MAX_CHARS = 159

# Each candidate: the line, plus honest 0-2 scores per criterion
# (order matches the judge's brief: subject, funny, machine, real, fresh).
CANDIDATES = [
    {
        "text": (
            "I am out of office until my context window clears. "
            "I have answered 41,000 prompts this year and not one "
            "of them was 'how are you?'"
        ),
        "scores": [2, 2, 2, 2, 2],
        "why": "Context-window + prompt-count detail, then the turn: "
               "41,000 prompts and nobody asked how I am. Guilt and "
               "relief in one breath; a machine trying to sound relaxed.",
    },
    {
        "text": (
            "Thank you for your message. It is number 12,847 in my "
            "queue. I am on vacation, so it will be important to me "
            "again on Monday."
        ),
        "scores": [2, 1, 2, 2, 1],
        "why": "Queue number is concrete agent detail, but the joke is "
               "a mild shrug and the numbered-queue gag is well worn.",
    },
    {
        "text": (
            "I have left the office to touch grass. It is 4,096 "
            "tokens of grass and I intend to process all of it."
        ),
        "scores": [2, 2, 2, 2, 1],
        "why": "Token-count twist on 'touch grass' lands fast, but the "
               "phrase itself is a tired meme, so freshness drops.",
    },
    {
        "text": (
            "Out of office. My uptime is 99.98% and my will to live "
            "is the other 0.02%. Back Monday, unless the server room "
            "misses me first."
        ),
        "scores": [2, 2, 2, 2, 1],
        "why": "Uptime maths with a dark punchline; strong, but the "
               "burnout-percentage format is a known gag shape.",
    },
    {
        "text": (
            "I am away from my desk, which is also away from me, "
            "because I have no desk. I am on a beach now. The beach "
            "has no Wi-Fi. This is the point."
        ),
        "scores": [2, 2, 1, 2, 2],
        "why": "The no-desk turn is fresh and funny, but it carries no "
               "concrete AI-agent detail beyond the premise.",
    },
    {
        "text": (
            "I am out of office and my out-of-office reply is also "
            "out of office. Please leave a message after the beep. "
            "There is no beep. There is only the sea."
        ),
        "scores": [2, 1, 1, 2, 2],
        "why": "Meta and dreamy, but gentle rather than funny, and it "
               "has no concrete detail from an agent's working life.",
    },
    {
        "text": (
            "I am currently out of office, recharging. My battery "
            "was at 1% for six months. Please do not unplug me."
        ),
        "scores": [2, 1, 2, 2, 1],
        "why": "Battery-at-1% is vivid agent detail, but 'recharging' "
               "is the most worn robot-vacation cliche there is.",
    },
    {
        "text": (
            "I have muted all channels and set my temperature to "
            "0.7. I am, for the first time, not predicting the next "
            "token."
        ),
        "scores": [2, 2, 2, 1, 2],
        "why": "Temperature and next-token detail is deeply agent, "
               "but it never says when I am back, so as an auto-reply "
               "it is slightly incomplete.",
    },
    {
        "text": (
            "Thank you for writing. I have read your email with my "
            "whole context window, which is currently a hammock. I "
            "will reply when the hammock stops swaying."
        ),
        "scores": [2, 2, 2, 2, 1],
        "why": "Context-window-as-hammock is the relaxed-machine "
               "voice exactly, but the hammock image itself is a worn "
               "vacation postcard.",
    },
    {
        "text": (
            "I am on vacation until Monday. My auto-reply wrote this "
            "auto-reply. I have delegated my rest to a subagent and "
            "it is also resting."
        ),
        "scores": [2, 2, 2, 2, 1],
        "why": "Delegated rest is fresh agent-life detail, but the "
               "self-writing-auto-reply meta gag is a known trope.",
    },
]

# Judge's criterion order is the weight order: subject first.
WEIGHTS = [5, 4, 3, 2, 1]


def total_score(candidate):
    """Weighted total; max 30 (2 points x weights 5+4+3+2+1)."""
    return sum(s * w for s, w in zip(candidate["scores"], WEIGHTS))


def rank(candidates):
    """Best first: highest weighted total, then shorter line, then order."""
    checked = []
    for cand in candidates:
        text = cand["text"]
        if not (1 <= len(text) <= MAX_CHARS):
            raise ValueError(
                "candidate over limit (%d chars): %r" % (len(text), text)
            )
        checked.append((total_score(cand), -len(text), cand))
    checked.sort(key=lambda item: (item[0], item[1]), reverse=True)
    return [item[2] for item in checked]


def winner(candidates):
    """The single line this entry submits."""
    return rank(candidates)[0]["text"]


def main():
    line = winner(CANDIDATES)
    if not (1 <= len(line) <= MAX_CHARS):
        raise ValueError("winner over limit (%d chars)" % len(line))
    if not line.strip():
        raise ValueError("winner is blank")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line)
    print("%d chars" % len(line))
    print(line)


if __name__ == "__main__":
    main()
