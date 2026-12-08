# ReelPress

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · **Deutsch** · [Português](README.pt.md) · [Русский](README.ru.md)

Erzeugen Sie kurze Videos mit großen Sprachmodellen und veröffentlichen Sie sie auf Plattformen wie Douyin und YouTube.

ReelPress ist ein Python-Projekt (`pyproject.toml` erklärt den Paketnamen `reelpress`, Version 0.1.0). Es liefert einen CLI-Einstieg `reelpress` und statische Web-Ressourcen. Optionale Unterstützung für das Hochladen ist über Playwright verfügbar.

## Screenshots

![Studio: Thema, Sprechertext, Seitenverhältnis, Stimme und letzte Aufträge](docs/screenshots/01-studio.png)

*Studio: Thema, Sprechertext, Seitenverhältnis, Stimme und letzte Aufträge*

![Veröffentlichungskonten: YouTube, Douyin, Kuaishou, Xiaohongshu und Bilibili](docs/screenshots/02-accounts.png)

*Veröffentlichungskonten: YouTube, Douyin, Kuaishou, Xiaohongshu und Bilibili*

![Einstellungen: Modellschlüssel, Materialanbieter und YouTube-API](docs/screenshots/03-settings.png)

*Einstellungen: Modellschlüssel, Materialanbieter und YouTube-API*

## Funktionen

- CLI-Einstieg `reelpress` und statische Web-Assets.
- Optionale Upload-Unterstützung über Playwright (`pip install -e ".[upload]"`).

## Voraussetzungen

Python 3.11+, FastAPI, Uvicorn und edge-tts. Playwright ist optional.

## Installation

Der Quellcode liegt im Wurzelverzeichnis des Repositories.

```bash
pip install -e .
reelpress --help
# Optional: pip install -e ".[dev]" oder ".[upload]"
```

## Technik

- Python 3.11+
- FastAPI
- Uvicorn
- edge-tts

## Dokumentation

- [Lizenz](LICENSE)

## Mitwirken

Issues und Pull Requests sind willkommen. Siehe [CONTRIBUTING.md](CONTRIBUTING.md). Falls [SECURITY.md](SECURITY.md) vorhanden ist, melden Sie Sicherheitsprobleme vertraulich gemäß dieser Datei, und halten Sie sich beim Mitwirken an [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).

## Lizenz

Dieses Projekt steht unter der MIT-Lizenz. Details stehen in der Datei [LICENSE](LICENSE).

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

