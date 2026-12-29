cask "grammatical-analysis" do
  version "0.12.0"
  sha256 "fe902fdbae4d2c90226fa0926c9ae3abc8c59595a883955b7a4ee45dcbf17e84"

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
