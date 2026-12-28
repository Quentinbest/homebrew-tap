# Quentinbest Homebrew Tap

## 安装 Linen

[Linen](https://github.com/Quentinbest/Linen) 是一款 EPUB 阅读器，支持运行 macOS 13 或更高版本的 Apple Silicon 和 Intel Mac。

```sh
brew tap quentinbest/tap
brew install --cask quentinbest/tap/linen
```

如果 Homebrew 提示需要信任此 Cask，请先检查 [linen.rb](Casks/linen.rb)，再运行 `brew trust --cask quentinbest/tap/linen` 并重试安装。

Linen 内置自动更新。要通过 Homebrew 升级，请运行：

```sh
brew update
brew upgrade --cask --greedy quentinbest/tap/linen
```

## 同步 Linen 正式版

[Update Linen](https://github.com/Quentinbest/homebrew-tap/actions/workflows/update-linen.yml) 每 15 分钟检查一次 GitHub 上的最新正式版。发布后也可以在该页面点击 **Run workflow** 立即检查并复核当前版本的安装包。

工作流只接受 `vX.Y.Z` 格式的新版本。它会下载两个架构的 DMG，分别计算 SHA256 并与 GitHub 记录的摘要核对。两个文件都通过校验后，工作流才会把版本号和校验值一起提交到 `main`。

如果安装包缺失或校验失败，请检查 [Linen Releases](https://github.com/Quentinbest/Linen/releases) 中的附件和工作流日志。同一版本重新上传的文件需要人工复核。
