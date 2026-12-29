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

## 安装 Grammatical Analysis

[Grammatical Analysis](https://github.com/Quentinbest/grammatical-analysis) 用于分析英语句型和词义。通用安装包支持 macOS 11 或更高版本的 Apple Silicon 和 Intel Mac。

```sh
brew tap quentinbest/tap
brew install --cask quentinbest/tap/grammatical-analysis
```

如果 Homebrew 提示需要信任此 Cask，请先检查 [grammatical-analysis.rb](Casks/grammatical-analysis.rb)，再运行 `brew trust --cask quentinbest/tap/grammatical-analysis` 并重试安装。

通过 Homebrew 升级：

```sh
brew update
brew upgrade --cask quentinbest/tap/grammatical-analysis
```

如果升级后无法划词，请在「系统设置 → 隐私与安全性 → 辅助功能」重新勾选 Grammatical Analysis。

## 同步正式版

每个应用发布正式版时，应用仓库会通知 Tap 检查最新版本。草稿和预发布版不会触发通知。

| 应用 | 发布通知 | Tap 更新任务 | 安装包 |
| --- | --- | --- | --- |
| Linen | [发送通知](https://github.com/Quentinbest/Linen/actions/workflows/notify-homebrew.yml) | [Update Linen](https://github.com/Quentinbest/homebrew-tap/actions/workflows/update-linen.yml) | Apple Silicon 和 Intel 各一份 |
| Grammatical Analysis | [发送通知](https://github.com/Quentinbest/grammatical-analysis/actions/workflows/notify-homebrew.yml) | [Update Grammatical Analysis](https://github.com/Quentinbest/homebrew-tap/actions/workflows/update-grammatical-analysis.yml) | 通用 DMG |

Tap 还为每个应用设置了每 15 分钟一次的定时检查。GitHub 可能延迟或跳过定时任务。要立即复核安装包，请打开对应的 Tap 更新任务，点击 **Run workflow**。

工作流只接受 `vX.Y.Z` 格式的新版本。它会下载所需的 DMG，计算 SHA256 并与 GitHub 记录的摘要核对。所有文件通过校验后，工作流才会把版本号和校验值一起提交到 `main`。

如果安装包缺失或校验失败，请检查对应应用的发布附件和工作流日志。同一版本重新上传的文件需要人工复核。

如果发布通知返回 401 或 403，请检查对应应用仓库的 Actions 密钥 `HOMEBREW_TAP_TOKEN` 是否过期。细粒度令牌只需授权 `Quentinbest/homebrew-tap` 的 Actions 读写权限。更新密钥后，在该应用的发布通知页面选择 `main` 并点击 **Run workflow** 重新发送通知。
