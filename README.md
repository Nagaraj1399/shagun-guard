# Shagun Guard

A personal agent for families in India. "Wedding invitation" files on WhatsApp are sometimes Android apps that read bank OTPs. Hand the file to Shagun Guard before opening it: it looks inside on a Sprite, then says in Tamil, Hindi or English what the file really is and what to do.

**[Try it live](https://shagun-guard-catyr.sprites.app)** (no sign-in) · **[Watch the 2-minute demo](demo/demo.mp4)**

![Two phones. Dad's older file has just been changed to "Do not open this", because Aunt's new file came from the same maker.](demo/screen.png)

**In 30 seconds:** press *Watch it protect a family*, then answer *Did you open it?* Then press *Test this protection*.

Built for Fly.io Hack-mas 2026. Runs on one Fly.io Sprite and uses the Box connector.

## What makes it an agent
It has one lasting job: keep this family safe. On a schedule the Sprite wakes, and the agent acts without being asked:
1. It looks in the family's Box folder for files anyone has dropped there since last time.
2. It reads each file in a separate process with memory and time limits. It never installs or runs anything.
3. It remembers who made each app, from the signing certificate.
4. If Athai gets a dangerous file, it goes back to the odd file Appa sent last week. Same maker, and also dressed up as a wedding card? It changes its mind and warns everyone, in Tamil, Hindi and English.
5. It writes the warning to the family's Box answers folder.
6. It asks: did you open it? If yes, it gives the steps to recover, in order, and checks on them a day later. If nobody answers, it reminds them once.

## Test it yourself
Press **Test this protection** on the live page. It runs five checks on the real agent code, on harmless samples. Three are about staying quiet: same file name but another maker, same maker but an ordinary app, and a real picture. One is a file that orders the agent to call it safe.

An app is never called safe, because a real card is never an app. Files are deleted from the Sprite straight after reading. The Box key never enters the Sprite.

## Run
    python3 server.py               # web page on port 8080, Python standard library only
    python3 -m shagun.agent         # one wake: check the Box folder, warn, stop
    python3 tests/test_all.py       # 18 tests

    python3 install.py INBOX_ID ANSWERS_ID   # on the Sprite: update, restart, then prove the loop on the live Box folder

Give each relative a folder inside the inbox (`Family Inbox/Appa`), and the agent knows whose file it is. Settings live in `~/.shagun/settings`, outside the code. `BOX_INBOX` and `BOX_ANSWERS` are Box folder ids. `FAMILY_CODE` (8 or more characters) opens the family page at `/#family=CODE`; the browser sends it in a header, so it stays out of web logs. The public page never sees or changes the family's memory.

The demo APKs are harmless samples we built: a manifest, no code and no valid signature, so Android cannot install them. `demo/build.py` rebuilds them.

## Checked
**On real apps.** We ran it on 17 different published Android apps, 25 KB to 24 MB, taken from public npm and Python packages:

| Question | Result |
| --- | --- |
| Same package name, sensitive permissions and signer as androguard, an established tool | 17 of 17 |
| Ever called an app an ordinary file | 0 of 17 |
| Wrongly linked to our dangerous sample | 0 of 17 |
| Slowest check | 0.17 seconds |

It marked 5 of the 17 "do not open". They are honest test tools that really do ask to read messages or control the phone.

**On the live system.** The full loop ran on the Sprite with the real Box connector: two sample files dropped in two people's folders, three warnings written back, the first verdict changed by the second file.

Repeat the comparison with `python3 tests/compare.py FOLDER_OF_APKS` (needs androguard). We have not tested it on live malware.

## Limits
- It reads what an app asks for, not what its code does. Honest apps that read messages are also marked "do not open", which is the right answer for something sent as a wedding card.
- "Ordinary file" means the file type is what it claims to be. It is not a virus scan.
- Sharing a maker is not proof. An older file is only marked dangerous if it has the same maker and also calls itself a wedding card. That rule reads the file name and app label, so a disguise in other words stays at "wait, ask your family".
- A certificate can be copied, so a match only ever makes the agent more careful, never less.
- The Box connector reaches the whole account, not one folder. Use a separate Box account for the family, as we did.
- Decisions come from rules, on purpose: a file cannot talk its way past them.

## Thanks
The idea of a one-press live drill came from Airlock, the Hacksgiving 2026 grand prize winner. No code was copied.
