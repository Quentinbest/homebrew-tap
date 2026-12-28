# Quentinbest Homebrew Tap

这里发布 Quentinbest 开发的 macOS 应用和命令行工具。

## 添加软件源

```sh
brew tap quentinbest/tap
```

## 安装和更新 macOS 应用

首次发布后，将示例中的 `app-name` 替换为 [Casks](Casks) 下对应的文件名，省略 `.rb` 后缀。

```sh
brew install --cask quentinbest/tap/app-name
brew upgrade --cask quentinbest/tap/app-name
```

## 维护软件版本

图形应用的 Cask 放在 [Casks](Casks) 中。命令行工具的 Formula 放在 [Formula](Formula) 中。

发布新版应用时，先上传安装包。用 `shasum -a 256` 计算安装包的校验值，再更新 Cask 的 `version` 和 `sha256`。提交前确认 `url` 指向该版本的安装包。
