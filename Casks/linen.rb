cask "linen" do
  arch arm: "aarch64", intel: "x64"

  version "0.8.1"
  sha256 arm:   "9a42e4d97f9a8eba95286b863e4dea1dc8cf7769e02d16b6ea98da0d9c0a5a22",
         intel: "c1d55f145108b298450e0e7c2799b9a03c5085805d75c9fe23c0dbbe7f34168a"

  url "https://github.com/Quentinbest/Linen/releases/download/v#{version}/Linen_#{version}_#{arch}.dmg"
  name "Linen"
  desc "EPUB reader"
  homepage "https://github.com/Quentinbest/Linen"

  auto_updates true
  depends_on macos: :ventura

  app "Linen.app"
end
