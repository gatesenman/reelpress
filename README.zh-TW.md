# 映流 ReelPress

[English](README.md) · [简体中文](README.zh-CN.md) · **繁體中文** · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Русский](README.ru.md)

用大模型生成短影片，並行布到抖音、YouTube 等平臺。

映流 ReelPress 是一個 Python 項目（`pyproject.toml` 聲明包名 `reelpress`，版本 0.1.0）。它提供 `reelpress` 命令行入口和 Web 靜態資源。可選的上傳支持通過 Playwright 提供。

## 介面截圖

本儲存庫目前沒有真實的產品介面截圖，撰寫本文時也無法從軟體中採集到官方介面。此處為佔位說明，待有真實截圖後再補充。請不要把圖示、徽章或產生的模擬介面當作產品截圖。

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
