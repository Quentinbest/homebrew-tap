cask "grammatical-analysis" do
  version "0.13.0"
  sha256 "37aa8fdee6526598b6c581d702077fb5c41e6ee991adbf17a65b678af2230fef"

  url "https://github.com/Quentinbest/grammatical-analysis/releases/download/v#{version}/Grammatical.Analysis_#{version}_universal.dmg"
  name "Grammatical Analysis"
  desc "English sentence structure and word usage analyser"
  homepage "https://github.com/Quentinbest/grammatical-analysis"

  livecheck do
    url :url
    strategy :github_latest
  end

  depends_on macos: :big_sur

  app "Grammatical Analysis.app"

  zap trash: [
    "~/Library/Application Support/com.grammatical-analysis.app",
    "~/Library/Caches/com.grammatical-analysis.app",
    "~/Library/Logs/com.grammatical-analysis.app",
    "~/Library/Preferences/com.grammatical-analysis.app.plist",
  ]
end
