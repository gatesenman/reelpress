# 映流 ReelPress

[English](README.md) · **简体中文** · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Русский](README.ru.md)

用大模型生成短视频，并发布到抖音、YouTube 等平台。

映流 ReelPress 是一个 Python 项目（`pyproject.toml` 声明包名 `reelpress`，版本 0.1.0）。它提供 `reelpress` 命令行入口和 Web 静态资源。可选的上传支持通过 Playwright 提供。

## 界面截图

![工作台：主题、口播文案、画幅、配音与最近任务](docs/screenshots/01-studio.png)

*工作台：主题、口播文案、画幅、配音与最近任务*

![发布账号：YouTube、抖音、快手、小红书、哔哩哔哩](docs/screenshots/02-accounts.png)

*发布账号：YouTube、抖音、快手、小红书、哔哩哔哩*

![设置：模型密钥、素材来源与 YouTube API](docs/screenshots/03-settings.png)

*设置：模型密钥、素材来源与 YouTube API*

## 功能特性

- 提供 `reelpress` 命令行入口和 Web 静态资源。
- 可选通过 Playwright 上传（`pip install -e ".[upload]"`）。

## 运行环境

Python 3.11+、FastAPI、Uvicorn 与 edge-tts。Playwright 为可选依赖。

## 安装

源码在仓库根目录。

```bash
pip install -e .
reelpress --help
# 可选：pip install -e ".[dev]" 或 ".[upload]"
```

## 技术栈

- Python 3.11+
- FastAPI
- Uvicorn
- edge-tts

## 相关文档

- [许可证](LICENSE)

## 贡献

欢迎通过 Issue 和 Pull Request 参与，详见 [CONTRIBUTING.md](CONTRIBUTING.md)。安全问题请按 [SECURITY.md](SECURITY.md) 私下报告。参与时请遵守 [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md)。

## 安全

请通过 [GitHub Security Advisories](https://github.com/gatesenman/reelpress/security/advisories/new) 私下报告安全漏洞，不要在公开 Issue 中报告。详见 [SECURITY.md](SECURITY.md)。

## 许可证

本项目使用 MIT 许可证。详见 [LICENSE](LICENSE) 文件。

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

