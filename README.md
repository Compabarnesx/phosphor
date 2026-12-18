# Phosphor

Free custom firmware for the Snowsky Echo Nano (firmware 3.0.0): 15 animated UI profiles, Quick Controls, Pocket Guard, bookmarks and custom 32×32 cover art.

Phosphor is shipped as a patch. Download FiiO's official Echo Nano 3.0.0 `NANOV300.IMG`, then either:

- use the patcher on the website, or
- run `python patch/apply_patch.py NANOV300.IMG patch/phosphor-3.0.0-afterimage.patch`

| File | SHA-256 |
| --- | --- |
| Stock 3.0.0 `NANOV300.IMG` | `5970e2653fc098c6e85601f1a5701140fe9c23c2e58a2d022af749c86e342780` |
| Phosphor `NANOV300.IMG` | `87dcce2954b8ebc9d04115e092c031b1f3ddcc814c92ace0082ea4e1ce6fcc1e` |

Installing custom firmware can leave your player unable to boot. Use at your own risk.

Phosphor is a fan project. FiiO, Snowsky and Echo Nano are trademarks of their owners.

## 3.0.0 Afterimage

[Preview all 15 themes](https://compabarnesx.github.io/phosphor/#profiles). Relay, Landing, Maw, Moth, Redline and Melt have been tested on an Echo Nano. They occupy slots 10–15, leaving the first nine choices in place.

Open **Music Settings → UI profile**. Turn left from Orbit for Melt or right from Abyss for Relay. Press OK to save. With a cover assigned, hold OK during playback to see the animated panel in Quick Controls.

The command line patcher writes `Custom/NANOV300.IMG` by default. Keep the original download and your existing `NANOART/PICKS.DAT`. For a new card, extract [the starter folder](patch/Phosphor-card.zip) to its root.
