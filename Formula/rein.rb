class Rein < Formula
  desc "Inspect and control iOS and Android apps"
  homepage "https://github.com/naru-jpn/rein"
  version "0.1.0"
  license "MIT"

  on_macos do
    on_arm do
      url "https://github.com/naru-jpn/rein/releases/download/v#{version}/rein_#{version}_darwin_arm64.tar.gz"
      sha256 "10194e13eece0670e36098e893e12f7833194a59fc3ae03d6b6268509fc83c37"
    end

    on_intel do
      url "https://github.com/naru-jpn/rein/releases/download/v#{version}/rein_#{version}_darwin_amd64.tar.gz"
      sha256 "ce388f85c342260b3b19889cc53defd58c0b315c4a7d7346759c31100b23926c"
    end
  end

  on_linux do
    on_arm do
      url "https://github.com/naru-jpn/rein/releases/download/v#{version}/rein_#{version}_linux_arm64.tar.gz"
      sha256 "7c121e83bb604358ef526505076bd8ca33f4865963ca8da68dd7c6401239a21b"
    end

    on_intel do
      url "https://github.com/naru-jpn/rein/releases/download/v#{version}/rein_#{version}_linux_amd64.tar.gz"
      sha256 "8ee485768c7941f9889ab41a8dedb956099d605492a7d4459a7e3d931d6721f5"
    end
  end

  def install
    bin.install "rein"
    doc.install "THIRD_PARTY_NOTICES.md"
  end

  test do
    assert_match version.to_s, shell_output("#{bin}/rein version")
    assert_match "embedded", shell_output("#{bin}/rein version --json")
  end
end
