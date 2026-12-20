# Homebrew Tap

Homebrew formulae for [naru-jpn](https://github.com/naru-jpn) tools.

## Install rein

[rein](https://github.com/naru-jpn/rein) controls Android and iOS apps from the command line.
Install it on macOS or Linux with Homebrew:

```sh
brew install naru-jpn/tap/rein
rein version --verbose
```

Follow the [device setup guide](https://github.com/naru-jpn/rein/blob/main/docs/setup.md)
for Android or iOS. iOS requires macOS and Xcode.

To update, run `brew upgrade naru-jpn/tap/rein`. To remove the CLI, run
`brew uninstall naru-jpn/tap/rein`.

## Maintaining rein

Build the signed release using [rein's release guide](https://github.com/naru-jpn/rein/blob/main/docs/releasing.md).
After publication, compare the public downloads with the local release checksums.

```sh
python3 scripts/update_rein.py 0.1.0 /path/to/rein/dist/checksums.txt
brew style Formula/rein.rb
```

Review the version, URLs and four SHA-256 digests before committing.
The updater only writes a formula after all four public archives match.
