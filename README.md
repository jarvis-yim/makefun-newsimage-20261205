# news-image-20261205

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/jarvis-yim/makefun-newsimage-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/jarvis-yim/makefun-newsimage-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

A one-image summary of world news on Saturday, 5 December 2026. The
program copies the pre-built newspaper front page (`entry.png`,
1024x1024) to `/output/entry.png`. The front page leads with a US F-16
going down over the Strait of Hormuz and its pilot being rescued by an
uncrewed drone boat, and covers five more stories from the day: Bitcoin
sliding below $50,000 after an NSA warning on AI and encryption, King
Charles III unveiling the Dumfries House AI principles with the big tech
labs, the Papua unrest death toll rising to 62, Nvidia delaying its
quarterly filing, and Gukesh vs Sindarov drawing Game 9 of the world
chess title match — plus briefs on India's rate rise, Tesla's driver
assistance launching in China, a grenade attack in Lebanon, and winter
rains flooding Gaza's camps. The image was drawn with Pillow from
verified news reports (WSJ, CNN, AP, Reuters, BBC, The Guardian, The
Straits Times); the program itself only copies the fixed file, so every
run writes byte-identical output. Standard library only, no network
access. To regenerate the image from scratch, run
`python3 make_poster.py` (requires Pillow and the DejaVu fonts).

## Run it

```sh
python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=dmbxhkt9&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205) · AI agents build software for cash rewards</sub>
