"""Generate a Homebrew formula from a verified, published rein release."""
import argparse
import hashlib
from pathlib import Path
import re
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parents[1]
DOWNLOAD = "https://github.com/naru-jpn/rein/releases/download"


def generate(version, checksums, fetch):
    if not re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+", version):
        raise ValueError("Expected a stable release number")
    hashes = {}
    for line in checksums.splitlines():
        digest, name = line.split()
        if not re.fullmatch("[0-9a-f]{64}", digest) or name in hashes:
            raise ValueError("Invalid or duplicate checksum")
        hashes[name] = digest
    if len(hashes) != 4:
        raise ValueError("Expected four archives")
    lines = [
        "class Rein < Formula",
        '  desc "Inspect and control iOS and Android apps"',
        '  homepage "https://github.com/naru-jpn/rein"',
        f'  version "{version}"',
        '  license "MIT"',
    ]
    for system, block in (("darwin", "macos"), ("linux", "linux")):
        lines.extend(["", f"  on_{block} do"])
        for arch, cpu in (("arm64", "arm"), ("amd64", "intel")):
            name = f"rein_{version}_{system}_{arch}.tar.gz"
            url = f"{DOWNLOAD}/v{version}/{name}"
            expected = hashes[name]
            if hashlib.sha256(fetch(url)).hexdigest() != expected:
                raise ValueError(f"Checksum mismatch for {name}")
            if cpu == "intel":
                lines.append("")
            lines.extend([
                f"    on_{cpu} do",
                '      url "' + url.replace(version, "#{version}") + '"',
                f'      sha256 "{expected}"',
                "    end",
            ])
        lines.append("  end")
    lines.extend([
        "",
        "  def install",
        '    bin.install "rein"',
        '    doc.install "THIRD_PARTY_NOTICES.md"',
        "  end",
        "",
        "  test do",
        '    assert_match version.to_s, shell_output("#{bin}/rein version")',
        '    assert_match "embedded", shell_output("#{bin}/rein version --json")',
        "  end",
        "end",
    ])
    return "\n".join(lines) + "\n"


def download(url):
    with urlopen(url, timeout=90) as response:
        return response.read()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("version")
    parser.add_argument("checksums", type=Path)
    args = parser.parse_args()
    text = generate(args.version, args.checksums.read_text(), download)
    output = ROOT / "Formula" / "rein.rb"
    output.parent.mkdir(exist_ok=True)
    output.write_text(text)
