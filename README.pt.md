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
