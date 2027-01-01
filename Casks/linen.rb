cask "linen" do
  arch arm: "aarch64", intel: "x64"

  version "0.9.0"
  sha256 arm:   "64e5357d19c0d6ea78e68dae0183d76e6b582c072f763318447b50d1cf91b2d7",
         intel: "0cce2458eda86b628a445ebcce58f0827f8a0ab96a4bb2e9244c1faa50c6f0db"

  url "https://github.com/Quentinbest/Linen/releases/download/v#{version}/Linen_#{version}_#{arch}.dmg"
  name "Linen"
  desc "EPUB reader"
  homepage "https://github.com/Quentinbest/Linen"

  auto_updates true
  depends_on macos: :ventura

  app "Linen.app"
end
