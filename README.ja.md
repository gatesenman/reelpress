# ReelPress

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · **日本語** · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Русский](README.ru.md)

大規模言語モデルで短い動画を生成し、Douyin や YouTube などのプラットフォームに公開します。

ReelPress は Python プロジェクトです（`pyproject.toml` はパッケージ名 `reelpress`、版 0.1.0 を宣言）。`reelpress` CLI 入口と Web 静的資産を同梱します。任意のアップロード対応は Playwright 経由で利用できます。

## スクリーンショット

![ワークベンチ：テーマ、読み上げ文、画角、音声、最近のタスク](docs/screenshots/01-studio.png)

*ワークベンチ：テーマ、読み上げ文、画角、音声、最近のタスク*

![公開アカウント：YouTube、抖音、快手、小红书、哔哩哔哩](docs/screenshots/02-accounts.png)

*公開アカウント：YouTube、抖音、快手、小红书、哔哩哔哩*

![設定：モデルキー、素材プロバイダー、YouTube API](docs/screenshots/03-settings.png)

*設定：モデルキー、素材プロバイダー、YouTube API*

## 機能

- CLI 入り口 `reelpress` と Web 静的資産。
- Playwright による任意のアップロード対応（`pip install -e ".[upload]"`）。

## 動作環境

Python 3.11 以降、FastAPI、Uvicorn、edge-tts。Playwright は任意です。

## インストール

ソースはリポジトリのルートにあります。

```bash
pip install -e .
reelpress --help
# 任意：pip install -e ".[dev]" または ".[upload]"
```

## 技術スタック

- Python 3.11+
- FastAPI
- Uvicorn
- edge-tts

## 関連ドキュメント

- [ライセンス](LICENSE)

## 貢献

Issue とプルリクエストを歓迎します。詳細は [CONTRIBUTING.md](CONTRIBUTING.md) を参照してください。 [SECURITY.md](SECURITY.md) がある場合は、その手順に従ってセキュリティ問題を非公開で報告し、参加時は [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) を守ってください。

## ライセンス

このプロジェクトは MIT ライセンスです。詳細は [LICENSE](LICENSE) を参照してください。

## 版本检查与更新

- **当前版本**：见本仓库 `package.json` / `VERSION` / 应用关于对话框中的版本号。
- **检查最新版**：打开 [GitHub Releases](https://github.com/gatesenman/reelpress/releases/latest)，或在桌面应用中使用 **帮助 → 检查更新…**（若提供）。
- **在线更新**：桌面安装版可从关于/帮助入口下载最新 Release 安装包并打开安装；库与 CLI 请使用对应包管理器或 `git pull` 后按文档重新安装。
- **命令行检查（可选）**：

```bash
curl -s https://api.github.com/repos/gatesenman/reelpress/releases/latest | python3 -c "import sys,json; d=json.load(sys.stdin); print(d.get('tag_name'), d.get('html_url'))"
```

## 版权说明

Copyright © 2026 gaosichun540（ken · https://x.com/gaosichun540）

