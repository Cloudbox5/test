# じゃんけんゲーム

Python で動くコマンドラインのじゃんけんゲームです。コンピューターとの勝負を楽しめる4つのモードがあります。

## 動作環境

- Python 3.15
- 開発用パッケージ: pytest / ruff / mypy

## セットアップ

Windows (PowerShell):

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements-dev.txt
```

macOS / Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-dev.txt
```

## 実行

```powershell
python gamekaizou.py
```

モード:

| 番号 | モード | 内容 |
| --- | --- | --- |
| 1 | 勝利数3回で終了 | あなたが3勝するまで繰り返す |
| 2 | Nを入力するまで繰り返す | 毎回続けるか確認する |
| 3 | 1回だけプレイ | 1回勝負して終了 |
| 4 | 3勝先取 | あなたかコンピューターが3勝するまで繰り返す |

コンピューターの手を表示するかは開始時に選べます（全モードに適用されます）。手の入力中に `n` を入力すると、いつでもゲームを終了できます。

## テストと静的解析

```powershell
python -m pytest
python -m ruff check .
python -m ruff format --check .
python -m mypy
```

## ファイル構成

| ファイル | 役割 |
| --- | --- |
| `game.py` | じゃんけんのルール（手・勝敗判定・ランダム選択） |
| `gamekaizou.py` | CLI（モード選択・入力・表示） |
| `tests/` | pytest のテスト |

## ライセンス

[LICENSE](LICENSE) を参照してください。
