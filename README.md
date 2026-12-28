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

Linen 发布正式版时，[发布通知](https://github.com/Quentinbest/Linen/actions/workflows/notify-homebrew.yml) 会触发本仓库的 [Update Linen](https://github.com/Quentinbest/homebrew-tap/actions/workflows/update-linen.yml)。草稿和预发布版不会触发通知。

Tap 还设置了每 15 分钟一次的定时检查。GitHub 可能延迟或跳过定时任务。要立即复核最新正式版的两个安装包，请在 **Update Linen** 页面点击 **Run workflow**。

工作流只接受 `vX.Y.Z` 格式的新版本。它会下载两个架构的 DMG，分别计算 SHA256 并与 GitHub 记录的摘要核对。两个文件都通过校验后，工作流才会把版本号和校验值一起提交到 `main`。

如果安装包缺失或校验失败，请检查 [Linen Releases](https://github.com/Quentinbest/Linen/releases) 中的附件和工作流日志。同一版本重新上传的文件需要人工复核。

如果发布通知返回 401 或 403，请检查 Linen 仓库中的 Actions 密钥 `HOMEBREW_TAP_TOKEN` 是否过期。细粒度令牌只需授权 `Quentinbest/homebrew-tap` 的 Actions 读写权限。更新密钥后，在 Linen 的发布通知页面选择 `main` 并点击 **Run workflow** 重新发送通知。
