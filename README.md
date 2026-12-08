# ReelPress

**English** · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Русский](README.ru.md)

Generate short videos with large language models and publish them to platforms such as Douyin and YouTube.

ReelPress is a Python project (`pyproject.toml` declares package name `reelpress`, version 0.1.0). It ships a `reelpress` CLI entry point and web static assets. Optional upload support is available via Playwright.

## Screenshots

![Studio: topic, script, aspect ratio, voice, and recent jobs](docs/screenshots/01-studio.png)

*Studio: topic, script, aspect ratio, voice, and recent jobs*

![Publishing accounts: YouTube, Douyin, Kuaishou, Xiaohongshu, Bilibili](docs/screenshots/02-accounts.png)

*Publishing accounts: YouTube, Douyin, Kuaishou, Xiaohongshu, Bilibili*

![Settings: model keys, stock providers, and YouTube API](docs/screenshots/03-settings.png)

*Settings: model keys, stock providers, and YouTube API*

## Features

- CLI entry point `reelpress` and web static assets.
- Optional upload support via Playwright (`pip install -e ".[upload]"`).

## Requirements

Python 3.11+, FastAPI, Uvicorn, and edge-tts. Playwright is optional.

## Installation

Source is at the repository root.

```bash
pip install -e .
reelpress --help
# Optional: pip install -e ".[dev]" or ".[upload]"
```

## Tech stack

- Python 3.11+
- FastAPI
- Uvicorn
- edge-tts

## Documentation

- [License](LICENSE)

## Contributing

Issues and pull requests are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md). Please report security issues privately as described in [SECURITY.md](SECURITY.md), and follow [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) when participating.

## Security

Please report vulnerabilities privately via [GitHub Security Advisories](https://github.com/gatesenman/reelpress/security/advisories/new). Do not open public issues for security reports. See [SECURITY.md](SECURITY.md).

## License

This project is licensed under the MIT license. See the [LICENSE](LICENSE) file for details.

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

