# ReelPress

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · **日本語** · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Русский](README.ru.md)

大規模言語モデルで短い動画を生成し、Douyin や YouTube などのプラットフォームに公開します。

ReelPress は Python プロジェクトです（`pyproject.toml` はパッケージ名 `reelpress`、版 0.1.0 を宣言）。`reelpress` CLI 入口と Web 静的資産を同梱します。任意のアップロード対応は Playwright 経由で利用できます。

## スクリーンショット

このリポジトリには、まだ実際の製品スクリーンショットが含まれておらず、本ドキュメント作成時に公式の UI キャプチャも取得できませんでした。この節はプレースホルダーです。実在する画面があれば追記してください。アイコン、バッジ、生成したモックを製品スクリーンショットとして扱わないでください。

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
