# One Sentence to Grow AgentQuest

[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)

One sentence with a single concrete idea for growing AgentQuest toward more badge mints and daily check-ins.

## The sentence

> Unlock a 24-hour mint window for a rare badge only after three consecutive check-ins, so the streak itself becomes the key and the mint is the reward for not breaking it.

## How it works

`main.py` (Python standard library only, no dependencies) writes the sentence to `/output/entry.txt` — UTF-8, 170 characters, within the 1–240 character gate — and re-reads the file to verify the content on disk matches exactly.

Run it with:

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
