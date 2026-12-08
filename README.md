# VC2 Modded updates
Files here are downloaded by the in-game launcher.

- `files/`: game data for everyone. `test/`: overrides used only while launcher Test mode is on.
- `native/<build>/`: code update for one installed APK build, made with `tools/make_pack.py` in vc2-modded
  (`patches.bin` = byte edits to libil2cpp/libunity applied at game start, `libvc2.so` = new helper library).
- Edit, then run `python3 make_manifest.py <version> "<notes>"` (signs `manifest.json` into `manifest.sig` with the
  APK signing key, never committed) and push to main. The launcher installs native files only from a signed manifest.
