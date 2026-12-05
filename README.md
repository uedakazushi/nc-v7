# V7 の Poisson 構造と非可換幾何

2026-12-06 / v0.2

**最初に [研究方針](00_research_plan.md) を読む。** 対象は複素三様体 `V7 = Bl_p P3`。現行主原稿は [papers/nc-v7.tex](papers/nc-v7.tex) であり、Poisson 構造の分類と Poisson スキームの局所構造を扱う。

## 現在の到達点

- 被約 Poisson 空間の十一既約成分を分類。アフィン次元は `17,15,15,14,13,13,12,12,12,12,11`。
- 一次ジェット非零の開集合を四成分に完全分類。
- 零一次ジェットを三次式とそれを保存する跡零線形ベクトル場へ帰着し、Jordan 型・全階数跳躍・境界を処理。
- 中心を爆発点に固定した十五次元引き戻し成分は、一般に横断長さ四の平方零構造を持つ。他の十成分には滑らかな点を明示。

原稿に証明を記載し、主要分岐を独立に照合し、有理数体上の有限計算六本を実行した。日本語LuaLaTeXで22ページに組版し、主要ページを点検した。形式証明器による検証、外部査読、包括的な新規性確認は行っていない。

## 構成

| ファイル | 役割 |
| --- | --- |
| `00_research_plan.md` | 研究の入口、目標、状態、次の課題、共通運用 |
| `research/notes.md` | 有効な補足、障害、文献との関係 |
| `papers/nc-v7.tex` | 日本語 LuaLaTeX の主原稿 |
| `papers/sections/` | 主原稿の節。独立原稿ではない |
| `papers/references.bib` | 確認した書誌情報 |
| `scripts/` | 正確な線形代数、標本、階数の証明書 |
| `research/reproduction.md` | 検証範囲、実行方法、依存関係 |
| `build/nc-v7.pdf` | bundle に含める組版済み本文。Git 移行後は追跡しない |

## 再生成

Python 3 と SymPy で `python scripts/verify_all.py` を実行する。組版は LuaTeX-ja を含む TeX Live/MacTeX と latexmk を用い、ルートで `latexmk` を実行する。出力先は `build/`。VS Code では推奨の LaTeX Workshop 拡張と同梱設定を使う。

## 管理段階

ユーザーが作成した [uedakazushi/nc-v7](https://github.com/uedakazushi/nc-v7) のmainで管理する。主原稿と計算ソースを追跡し、PDF・ZIP・キャッシュは追跡しない。Poisson分類とvery strong collectionの比較、対応するAS-regular Z-algebraの代数的変形を同じ研究一式で扱う。Libraryへの定常的二重保存は行わない。
