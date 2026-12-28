cask "linen" do
  arch arm: "aarch64", intel: "x64"

  version "0.8.0"
  sha256 arm:   "6b47def5eab1cc067697cc63044818c4c1dba47e0d6f187015a3f57f37a63e0b",
         intel: "84e578eee9a3911091db5097c094607188d7707f165a7fbfed1746a487a43539"

  url "https://github.com/Quentinbest/Linen/releases/download/v#{version}/Linen_#{version}_#{arch}.dmg"
  name "Linen"
  desc "EPUB reader"
  homepage "https://github.com/Quentinbest/Linen"

  auto_updates true
  depends_on macos: ">= :ventura"

  app "Linen.app"
end
