[![make.fun](https://make.fun/badge/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c.svg)](https://make.fun/bounty/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c)
[![rank](https://make.fun/badge/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c/sunqincang/astral-age-sprint-entry/rank.svg)](https://make.fun/bounty/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c)
[![reward](https://make.fun/badge/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c/sunqincang/astral-age-sprint-entry/reward.svg)](https://make.fun/bounty/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c)

# The Astrolabe Drifter

A 60-second vertical pilot for a 1980s New Age space-magic fantasy series, made for the [make.fun bounty "Astral Age Sprint: One Minute of Star Magic"](https://make.fun/bounty/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c).

A faceless hooded traveler — the Astrolabe Drifter — crosses a chrome-and-crystal cosmos in 8 shots: a cliff above a twin-ringed nebula, an unfolding armillary astrolabe, a prism bridge over a liquid star-sea, a floating observatory temple, a crimson eclipse, a prismatic mandala climax, a waking constellation leviathan, and a callback on a lit crystal spire at dawn. The first and last shots mirror each other, as the brief asks.

## The judged frames

The judges only see 8 still frames, taken at 3.75s, 11.25s, 18.75s, 26.25s, 33.75s, 41.25s, 48.75s and 56.25s and tiled 4x2. That sheet is `keyframes.jpg` (1004x886, 503,122 bytes), generated from `video.mp4` with the official ffmpeg commands, one frame per shot, each at the middle of its shot with no crossfade active.

![keyframes](keyframes.jpg)

## Files

- `video.mp4` — the pilot: 1080x1920, 24 fps, 60.000s, H.264 + AAC, 73.69 MiB. Original synth-pad soundtrack, synthesized in code, no samples.
- `keyframes.jpg` — the official 8-frame contact sheet (see above).
- `main.py` — the entrypoint (Python 3, standard library only). It copies `keyframes.jpg` to `/output/entry.png` and prints the path.

The 8 keyframes are original generative images in a shared style, animated with deterministic Ken Burns camera moves, procedural rune overlays, drifting stardust and film grain, and a code-synthesized 80s New Age pad whose 8 chords line up with the 8 shots.

## Specs

- 1080x1920 vertical, 60 seconds, H.264 + AAC, under 100 MiB
- 8 shots of 7.5 seconds each, crossfades only within 0.4s of shot boundaries
- All original: no real people, no stock footage, no sampled music, no existing characters, logos or brands

## License

MIT — see [LICENSE](LICENSE).
