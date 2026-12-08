# 映流 ReelPress

[English](README.md) · [简体中文](README.zh-CN.md) · **繁體中文** · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Русский](README.ru.md)

用大模型生成短影片，並行布到抖音、YouTube 等平臺。

映流 ReelPress 是一個 Python 項目（`pyproject.toml` 聲明包名 `reelpress`，版本 0.1.0）。它提供 `reelpress` 命令行入口和 Web 靜態資源。可選的上傳支持通過 Playwright 提供。

## 介面截圖

![工作臺：主題、口播文案、畫幅、配音與最近任務](docs/screenshots/01-studio.png)

*工作臺：主題、口播文案、畫幅、配音與最近任務*

![發布帳號：YouTube、抖音、快手、小紅書、嗶哩嗶哩](docs/screenshots/02-accounts.png)

*發布帳號：YouTube、抖音、快手、小紅書、嗶哩嗶哩*

![設定：模型密鑰、素材來源與 YouTube API](docs/screenshots/03-settings.png)

*設定：模型密鑰、素材來源與 YouTube API*

## 功能特色

- 提供 `reelpress` 命令行入口和 Web 靜態資源。
- 可選通過 Playwright 上傳（`pip install -e ".[upload]"`）。

## 執行環境

Python 3.11+、FastAPI、Uvicorn 與 edge-tts。Playwright 爲可選依賴。

## 安裝

源碼在倉庫根目錄。

```bash
pip install -e .
reelpress --help
# 可選：pip install -e ".[dev]" 或 ".[upload]"
```

## 技術棧

- Python 3.11+
- FastAPI
- Uvicorn
- edge-tts

## 相關文件

- [許可證](LICENSE)

## 貢獻

歡迎透過 Issue 和 Pull Request 參與，詳見 [CONTRIBUTING.md](CONTRIBUTING.md)。安全問題請按 [SECURITY.md](SECURITY.md) 私下回報。參與時請遵守 [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md)。

## 安全性

請透過 [GitHub Security Advisories](https://github.com/gatesenman/reelpress/security/advisories/new) 私下回報安全漏洞，不要在公開 Issue 中回報。詳見 [SECURITY.md](SECURITY.md)。

## 授權條款

本專案使用 MIT 授權條款。詳見 [LICENSE](LICENSE) 檔案。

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

