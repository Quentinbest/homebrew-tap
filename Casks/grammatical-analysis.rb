cask "grammatical-analysis" do
  version "0.12.1"
  sha256 "393e8662a76f2dd7b361ff3819968ebeb10abf597b8517cf20cca8e255c829cb"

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
