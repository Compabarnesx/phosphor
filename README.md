# Phosphor Overture · Echo Nano 3.0.0

[Preview all 15 themes](https://compabarnesx.github.io/phosphor/#profiles) or [build in your browser](https://compabarnesx.github.io/phosphor/#download). Overture gives each profile a matching startup. All 15 have run on a SNOWSKY ECHO NANO with hardware 1.0.0. The release also includes Quick Controls, Pocket Guard, bookmarks and custom 32 × 32 cover art.

Phosphor is a free, independent fan project. FiiO, Snowsky and Echo Nano are trademarks of their owners. This distribution contains a patch and SD assets. You supply the official firmware. Using unofficial firmware can leave your player unable to boot.

## Prepare the microSD

Back up the player and card. Choose **one** of the following.

- **Existing Phosphor card** — copy [STARTUP.BIN](patch/STARTUP.BIN) into the existing NANOART folder. Keep your PICKS.DAT, covers and bookmarks.
- **Fresh card** — extract [the Overture starter](patch/Phosphor-Overture-card.zip) and copy its NANOART folder to the root of the card. The starter includes a blank PICKS.DAT, STARTUP.BIN and two sample covers.

Safely eject and remove the microSD before updating the firmware.

## Build and install

1. Download and unzip [FiiO’s official 3.0.0 firmware](https://www.fiio.com/newsinfo/1154991.html). Keep the original NANOV300.IMG for recovery. Use it even if your Nano already runs Phosphor.
2. Use the browser builder above or run `python patch/apply_patch.py NANOV300.IMG patch/phosphor-3.0.0-overture.patch` from this directory. The Python tool saves a separate `Custom/NANOV300.IMG` and refuses to overwrite existing files.
3. Charge the Nano. With the microSD out, copy the verified custom NANOV300.IMG to the top level of the Nano’s internal storage. Safely eject, unplug and restart the Nano. Let the automatic update finish without interruption.
4. Reinsert the card and open **Music Settings → UI profile**. Press **OK** on a theme and check for **SAVED ON CARD**. Power off and back on with the card inserted. Try Daytrip for a steam train. Turn the wheel to skip straight to Home.

First Light for Iris is built into the firmware. The other 14 introductions use the 427 KiB STARTUP.BIN file. If the file is missing, those themes open straight to Home. Waking the screen does not trigger a startup.

If the player still accepts updates, you can restore the original FiiO image using the same card-out procedure.

| File | SHA-256 |
| --- | --- |
| Stock NANOV300.IMG | `5970e2653fc098c6e85601f1a5701140fe9c23c2e58a2d022af749c86e342780` |
| Overture NANOV300.IMG | `724fd75663d8879efdd89d1e2343765f77ff8d17092badce55e5c5fb6f05f517` |
| STARTUP.BIN | `0f14492407c9fbe7cd03e03983082bc2ebc62c717f960785a6e29efb2e88260f` |
| Overture patch | `0ef1506e35c0efd24a89532acc9e60144fedaef90c1f7e483e9c83cabd755ca8` |
