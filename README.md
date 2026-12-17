# Phosphor

Free custom firmware for the Snowsky Echo Nano (firmware 3.0.0): nine animated UI profiles, Quick Controls, Pocket Guard, bookmarks and custom 32×32 cover art.

Phosphor is shipped as a patch. Download FiiO's official Echo Nano 3.0.0 `NANOV300.IMG`, then either:

- use the patcher on the website, or
- run `python patch/apply_patch.py NANOV300.IMG patch/phosphor-3.0.0-motion.patch`

| File | SHA-256 |
| --- | --- |
| Stock 3.0.0 `NANOV300.IMG` | `5970e2653fc098c6e85601f1a5701140fe9c23c2e58a2d022af749c86e342780` |
| Phosphor `NANOV300.IMG` | `48b10255abf02292308809c2313bf073f8f78740ba7ce0e2f566c497a50e68ed` |

Installing custom firmware can leave your player unable to boot. Use at your own risk.

Phosphor is a fan project. FiiO, Snowsky and Echo Nano are trademarks of their owners.

## 3.0.0 Motion

[Preview all nine themes](https://compabarnesx.github.io/phosphor/#profiles). Orbit, Encore, Palms, Belfry and Pounce have been tested on an Echo Nano. They replace the first five themes. Foundry, Iris, Daytrip and Abyss keep their slots.

The command line patcher writes `Custom/NANOV300.IMG` by default. Keep the original download and your existing `NANOART/PICKS.DAT`. For a new card, extract [the starter folder](patch/Phosphor-card.zip) to its root.
