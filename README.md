# V7 の Poisson 構造と非可換変形

2026-12-06 / v0.8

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

- 楕円型のΓ23をadmissible cubic quadricの一点爆発で実現し、反標準section ringのcoherent sheafからなる五項full very strong列を構成する。正規自己同型の平行移動量を計算し、爆発点がp0であることを証明。曲線上の双対性からSerre `(-1)[2]` を得る。
- 普遍8変数鉛筆上で形式的な `I²≅Ω_A` を証明。有限球面対の `K²≅S_Λ[-3]` を代数化し、第二型helixの3段移動と曲面側の逆Serreを得る。
- 全11局所AS枝について左右局所Noether性・graded coherenceを証明。各体ファイバーで通常のDb(qgr)を有限窓のPerfΛと同定し、ホモロジー次元3とSerre `(-1)[3]` を得る。
- 8枝では中央拡大 `B/gB=D` の通常のqgrを第二型helixのheartと同定。有限球面関手は実際のCartier押し出しに一致する。体ファイバーの次元は3/2、Serreは `(-2)[3]` / `(-1)[2]`、包含は半反標準関係を保つ。Bは9生成元50二次関係、Dは8生成元42二次関係。
- 4次元Sklyaninの点で消える二次式から、9生成元・50個の二次関係のstrongly noetherian domainを構成。中央鉛筆に対する全次数の飽和により、RSSの意味でsmoothな次数7の楕円型曲面を中央Cartier因子として含む。可換V7と滑らかな次数7曲面の対へ平坦特殊化し、半古典極限はR22,pの非零方向である。
- 全11局所枝で、六項列の有限mutationから二例外対象と四項の射影三次元空間型部分圏への半直交分解を構成。四窓は自由階数56・12矢印12二次関係、四周期AS4、Hilbert関数は二項係数型。古典pへ特殊化する平坦な点データを持ち、各体ファイバーではvery well-closedなcoherent閉点となる。
- 明示Sklyanin環は元の非可換P3と同じ分数除法環を持つ。`P=((B+T1B)/B)(1)` はHilbert `1/(1-t)^3` のcyclic右加群で、全中央断面は曲面爆発の例外直線。trait全体で平坦に延び、古典の例外平面の構造層へ特殊化する。生成元の消去右イデアルは一般に二側でない。一般楕円鉛筆では例外平面のPoisson障害により二側閉部分空間としての平坦量子化は不可能。
- 点の軌道を組み込んだ正のZ² Rees模型を明示し、trait上の各cornerの平坦性と左右局所Noether性を証明。水平行はS^(2)、垂直列はB、cofinal対角は古典の4H−E偏極へ特殊化する。同対角とのQGr同値は得るが、cofinalでない垂直Bとの比較は未完。

主要な証明は原稿に収め、別担当でも点検した。17本の正確な計算と組版の確認状態は [research/reproduction.md](research/reproduction.md) に記す。形式証明器、外部査読、包括的な新規性確認は未実施。

現在の中心課題は、**大川–植田の次数7の marked AS surface と、非可換 V7 の半反標準 Cartier 因子との比較**。古典五項列のrolled-up quiver Q7は13矢印で、局所AS3族のBetti型が保たれる。楕円データからOU形式の候補 `(E,F,FM,F/A,F/B)` を得る曲線上の変異計算を記述した。次は標識付きpotential、曲面モジュライへの忘却射、半反標準延長の存在・一意性・境界を調べる。非可換爆発はOrlov型SODの存在を当面の達成基準とし、四項の14641型の精密認識、一周期化、Rees、点jet/gluingは将来課題へ下げる。既存の証明は保持し、明示Sklyanin環との比較も曲面側から進める。局所族と大域モジュライを区別する。今回の新規計算1本は成功、全再組版は未実施。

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
| [research/point-blowup.md](research/point-blowup.md) | 非可換P3への縮約、点とgluing、例外平面加群、二側障害 |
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
