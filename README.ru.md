# ReelPress

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · **Русский**

Создавайте короткие видео с помощью больших языковых моделей и публикуйте их на площадках вроде Douyin и YouTube.

ReelPress — проект на Python (`pyproject.toml` объявляет имя пакета `reelpress`, версия 0.1.0). Поставляются точка входа CLI `reelpress` и статические веб-ресурсы. Необязательная поддержка загрузки доступна через Playwright.

## Снимки экрана

![Студия: тема, текст озвучки, соотношение сторон, голос и недавние задачи](docs/screenshots/01-studio.png)

*Студия: тема, текст озвучки, соотношение сторон, голос и недавние задачи*

![Аккаунты публикации: YouTube, Douyin, Kuaishou, Xiaohongshu и Bilibili](docs/screenshots/02-accounts.png)

*Аккаунты публикации: YouTube, Douyin, Kuaishou, Xiaohongshu и Bilibili*

![Настройки: ключи модели, источники материалов и API YouTube](docs/screenshots/03-settings.png)

*Настройки: ключи модели, источники материалов и API YouTube*

## Возможности

- Точка входа CLI `reelpress` и статические веб-ресурсы.
- Необязательная поддержка загрузки через Playwright (`pip install -e ".[upload]"`).

## Требования

Python 3.11+, FastAPI, Uvicorn и edge-tts. Playwright необязателен.

## Установка

Исходный код в корне репозитория.

```bash
pip install -e .
reelpress --help
# Необязательно: pip install -e ".[dev]" или ".[upload]"
```

## Технологии

- Python 3.11+
- FastAPI
- Uvicorn
- edge-tts

## Документация

- [Лицензия](LICENSE)

## Участие

Приветствуются обращения и запросы на слияние. См. [CONTRIBUTING.md](CONTRIBUTING.md). Если есть [SECURITY.md](SECURITY.md), сообщайте о проблемах безопасности конфиденциально по описанной там процедуре и соблюдайте [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).

## Лицензия

Этот проект распространяется по лицензии MIT. Подробности см. в файле [LICENSE](LICENSE).
