# ReelPress

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · **Português** · [Русский](README.ru.md)

Gere vídeos curtos com grandes modelos de linguagem e publique-os em plataformas como o Douyin e o YouTube.

O ReelPress é um projeto Python (`pyproject.toml` declara o nome de pacote `reelpress`, versão 0.1.0). Inclui um ponto de entrada CLI `reelpress` e recursos web estáticos. O suporte opcional de carregamento está disponível através do Playwright.

## Capturas de ecrã

![Estúdio: tema, texto narrado, proporção, voz e tarefas recentes](docs/screenshots/01-studio.png)

*Estúdio: tema, texto narrado, proporção, voz e tarefas recentes*

![Contas de publicação: YouTube, Douyin, Kuaishou, Xiaohongshu e Bilibili](docs/screenshots/02-accounts.png)

*Contas de publicação: YouTube, Douyin, Kuaishou, Xiaohongshu e Bilibili*

![Definições: chaves do modelo, fornecedores de material e API do YouTube](docs/screenshots/03-settings.png)

*Definições: chaves do modelo, fornecedores de material e API do YouTube*

## Funcionalidades

- Ponto de entrada da CLI `reelpress` e ativos estáticos Web.
- Suporte opcional de envio via Playwright (`pip install -e ".[upload]"`).

## Requisitos

Python 3.11+, FastAPI, Uvicorn e edge-tts. O Playwright é opcional.

## Instalação

O código está na raiz do repositório.

```bash
pip install -e .
reelpress --help
# Opcional: pip install -e ".[dev]" ou ".[upload]"
```

## Stack tecnológica

- Python 3.11+
- FastAPI
- Uvicorn
- edge-tts

## Documentação

- [Licença](LICENSE)

## Contribuir

Issues e pull requests são bem-vindos. Consulte [CONTRIBUTING.md](CONTRIBUTING.md). Se existir [SECURITY.md](SECURITY.md), reporte problemas de segurança em privado conforme esse ficheiro, e siga [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) ao participar.

## Licença

Este projeto é licenciado sob a licença MIT. Consulte o ficheiro [LICENSE](LICENSE) para mais pormenores.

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

