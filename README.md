# V7 の Poisson 構造と非可換変形

2026-12-06 / v0.4

**最初に [研究方針](00_research_plan.md) を読む。** 複素三様体 `V7 = Bl_p P3` の Poisson 分類、直線束の very strong collection、対応する AS 正則 Z 代数の代数的変形を一つの研究として扱う。主原稿は [papers/nc-v7.tex](papers/nc-v7.tex)。

## 現在の結果

- 被約 Poisson 空間の11成分。次元は `17,15,15,14,13,13,12,12,12,12,11`。中心固定15次元成分の一般横断構造は `(c1,c2,c3)^2` で切られた長さ4のスキーム。
- full very strong 直線束列は共通 twist で15列、helix 回転までで3軌道。相互直交する隣接対象の交換も許すと2型。一般 mutation の同値類を数えたものではない。
- 第二型 `(O,O(f),O(2f),O(h+f),O(h+2f),O(h+3f))` を採用。helix の6頂点当たり18矢印・24関係、AS次元4・指数6。両型とも添字差一だけでは生成されない。
- 形式変形の miniversal hull は36変数・31 Jacobi二次式の原点完成環。11形式枝と非被約構造が非可換側にも残る。
- 任意の Poisson 一次類を持つ AS 族を滑らかな代数曲線の局所環上に構成。さらに、全枝を載せる有限方程式の代数的局所 miniversal 族を構成。Poisson スキームとの共通 étale 近傍では、局所基底が11の代数的既約成分を持つ。Hilbert 関数と第二型の単純分解の全 Betti 数を保つ。
- 中心固定成分全体を15次元アフィン空間上の一つの Ore AS 族として大域的に量子化。全剰余体ファイバーで AS4 と Betti 形を保持する。三平面が爆発点を通る対数成分の一般元には skew Cox の PBW 表示を与え、全非零交換パラメータで AS4 を証明する。
- 滑らかな半反標準 del Pezzo 曲面 S を固定すると、それを保つ Poisson スキームは11変数・8双線形式で記述される。被約成分は8次元の鉛筆型と6次元の対数型で、直線上に平方零の冪零構造もある。全曲面 Poisson を鉛筆型へ延長できる。Poisson 加群としての `I_S²≅ω_X` は、正確に8次元の滑らかな枝を選ぶ。
- 因子を保つ形式 Cartier 量子化を構成。曲面の5項 very strong 列、23次元代数、406次元 bimodule を用いて対を552次元の有限三角代数へ符号化し、固定 S の全非被約 Poisson 基底の étale 局所環上へ代数化する。8次元鉛筆族は曲面側の形式 miniversal 族となる。
- 23次元の曲面代数を9矢印・4関係の8変数多項式族として明示。全アフィン8空間で自由階数23・大域次元2を持ち、原点で形式miniversal。例外対象のmutationにより16次元二次曲面ブロックと4次元点加群の一頂点拡大を得る。
- 有限窓の点表現は明示的な反標準行列式で定まり、係数写像は原点でétale。滑らかな場合は楕円曲線Eと非自明な次数0の直線束Mで代数を表示でき、例外切断の零点qについて `M=O_E(q-p0)` が成立する。
- 正規二項式 `x1w-ζ x2x3e` により、実際の代数的な非可換 del Pezzo 因子を構成。正規性のパラメータ空間は6次元トーラス、曲面は8生成元・42二次関係、反標準次数7、商圏のホモロジー次元2。`I²≅Ω_B`、`I/I²≅Ω_D` と逆 Serre の平方根を証明する。有効曲面パラメータと半古典像は1次元で、一般の楕円型を尽くす族ではない。

原稿に証明があり、主要な論点を別担当でも照合した。既存の再現コード13本に、八変数代数と楕円行列式の2本を加えた。新しい原稿の計算・組版状態は下記の再現資料で区別して記す。詳細は [research/reproduction.md](research/reproduction.md)。形式証明器、外部査読、包括的な新規性確認は未実施。全 AS 代数の大域分類、一般族の noetherian 性・graded coherence、一般6周期族での3周期性の保存は結論に含めない。一般の有限対の代数化から coherent heart の閉埋め込みまでを推論せず、明示的な正規因子族で成立した主張と区別する。

現在の中心課題は、**楕円反標準曲線を持つ一般の8次元鉛筆型で、実際の代数的な半反標準包含を構成すること**。明示した二次曲面ブロック・点加群と既知の非可換曲面爆発を比較し、量子的な半反標準関係を有限対へ移すことを次の入口とする。

## 現行資料

| ファイル | 役割 |
| --- | --- |
| [00_research_plan.md](00_research_plan.md) | 現在の目標・到達点・優先順位・共通運用 |
| [papers/nc-v7.tex](papers/nc-v7.tex) | 日本語 LuaLaTeX の主原稿。分割節は `papers/sections/` |
| [research/notes.md](research/notes.md) | Poisson 幾何と非可換化の着手点 |
| [research/collections.md](research/collections.md) | 例外列の定義、同値関係、文献照合 |
| [research/as-comparison.md](research/as-comparison.md) | 二型の比較、最小表示、Betti 形 |
| [research/quantization.md](research/quantization.md) | 量子化の仮定・原典・局所性・明示族 |
| [research/surfaces.md](research/surfaces.md) | 半反標準 del Pezzo 曲面、Poisson 延長、正規因子と量子化の水準 |
| [research/reproduction.md](research/reproduction.md) | 検証範囲、組版・計算の再現方法 |
| [scripts/](scripts/) | 有理数上の証明書、有限方程式の生成 |

## 再生成

Python 3 と SymPy を用いる。

```sh
python -m pip install -r requirements.txt
python scripts/verify_all.py
```

有限窓の結合積切片の全方程式は `python scripts/deformation_base.py --equations` で JSON lines として再生成できる。大きな出力は Git には収録しない。

LuaTeX-ja を含む TeX Live/MacTeX と latexmk により、ルートで `latexmk` を実行する。`build/nc-v7.pdf` と SyncTeX が生成される。VS Code の LaTeX Workshop 用設定を同梱する。

## 管理

[uedakazushi/nc-v7](https://github.com/uedakazushi/nc-v7) の main を正本とする。ソースと再現資産を追跡し、PDF・ZIP・キャッシュは追跡しない。研究の区切りでは対象研究を保存してから [research-hub](https://github.com/uedakazushi/research-hub) の該当項目を更新する。
