# Homebrew Tap

Homebrew formulae for [naru-jpn](https://github.com/naru-jpn) tools.

## Maintaining rein

Build the signed release using [rein's release guide](https://github.com/naru-jpn/rein/blob/main/docs/releasing.md).
After publication, compare the public downloads with the local release checksums.

```sh
python3 scripts/update_rein.py 0.1.0 /path/to/rein/dist/checksums.txt
brew style Formula/rein.rb
```

Review the version, URLs and four SHA-256 digests before committing.
The updater only writes a formula after all four public archives match.
