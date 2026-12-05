# AS 正則 Z 代数の二型比較

2026-12-06 / v0.3。証明の正本は `papers/sections/as-algebra.tex`。
計算は `scripts/helix_algebra.py` で正確に再現する。

## 決定

非可換変形と AS 正則 Z 代数の局所分類には型 II を採用する。

- 型 I: `(0,f,2f,h,h+f,h+2f)`。
- 型 II: `(0,f,2f,h+f,h+2f,h+3f)`。
- 両者とも6項ごとに `2h+2f=-K` を足す。
- 型 II の可換モデルには3項ごとに `h+f` を足す追加構造がある。一般の非可換変形でこの反標準自己同値の平方根の存在は仮定しない。

| 比較 | 型 I | 型 II |
|---|---:|---:|
| 有限6項の全endomorphism空間 | 78 | 123 |
| 有限6頂点quiverの極小矢印 | 17 | 15 |
| 有限6頂点quiverの極小関係式 | 15 | 12 |
| helixの6頂点当たりの極小矢印 | 21 | 18 |
| helixの6頂点当たりの極小関係式 | 30 | 24 |
| 極小生成元の最大添字差 | 3 | 2 |
| 各順序対の単純Extの次数 | 重複あり | 高々1次数 |

型 I の小さな全Hom空間は実際の利点である。一方、型 II は矢印・関係式が少なく、分解形の変形安定性を直接示せるため、生成元と関係式を使う分類を優先する場合に適する。

## ASという用語の範囲

`A_ij=Hom(L_i,L_j)`、前から後への合成、`P_i=A_{i,-}` を用いる。
通常の写像合成を積とするEnd(T)に対し有限cornerはその反対代数になる。
量子化節では左加群によるtilting同値を使い、Poisson/Hochschild同一視の符号を一度固定する。

両型とも添字差1の成分だけでは生成されない。型 I の隣接Homには0があり、型 II でも `H0(h)` のuは `H0(f)H0(h-f)` に入らない。
従って通常の「次数1生成・二次関係」の4次元AS正則代数の分類とは別である。
ここでのAS正則性は連結な正の局所有限Z代数、有限大域次元4、多項式増大、および
`Ext^r(S_i,P_j)=k` iff `(r,j)=(4,i+6)` を用いる。

これはtiltingのみからの推測ではない。Full verystrongによりacyclicなhelixを得て、smooth/properな有限directed圏とperfectな逆Serre bimoduleにOkawa–Uedaの構成を適用する。

一次資料:

- Shinnosuke Okawa and Kazushi Ueda, *AS-regular algebras from acyclic spherical helices*, arXiv:2007.07620v1 (2020), equations (23)–(25), and the paragraph after Definition 4. https://arxiv.org/html/2007.07620v1
- Olivier De Deken and Wendy Lowen, *Abelian and derived deformations in the presence of Z-generating geometric helices*, J. Noncommut. Geom. 5 (2011), 477–505, DOI 10.4171/JNCG/83, arXiv:1001.4265. Threadとhelixの変形の比較に関係する。適用は仮定の照合を伴う。

## 型 II の具体的入力

Cox環は `k[x0,x1,x2,u,v]`、次数は `deg x_a=f`, `deg u=h`, `deg v=h-f`。

各頂点の最小矢印:

- `i mod 3=0`: `i→i+1` にx0,x1,x2。
- `i mod 3=1`: `i→i+1` にx0,x1,x2、`i→i+2` にu。
- `i mod 3=2`: `i→i+1` にv、`i→i+2` にu。

最小関係式（語を左から右へ辿る）:

- 始点0型、終点i+2: `x_a x_b=x_b x_a`、3本。
- 始点1型、終点i+3: `x_a u=u x_a`、3本。
- 始点1型、終点i+3: `x_a v x_b=x_b v x_a`、3本。
- 始点2型、終点i+4: `u x_a v=v x_a u`、3本。

特に添字差3の6関係の中に、経路長2と経路長3が混在する。非可換変形ではこれらが同じ関係空間内で混ざることを許す。経路長による二次代数という制約は課さない。

単純分解のBetti項（P_iから右へ第一、第二、第三、第四項）:

| i mod 3 | 第一項 | 第二項 | 第三項 | 第四項 |
|---|---|---|---|---|
| 0 | 3P_(i+1) | 3P_(i+2) | P_(i+4)+P_(i+5) | P_(i+6) |
| 1 | 3P_(i+1)+P_(i+2) | 6P_(i+3) | P_(i+4)+3P_(i+5) | P_(i+6) |
| 2 | P_(i+1)+P_(i+2) | 3P_(i+4) | 3P_(i+5) | P_(i+6) |

各順序対のExtは高々一次数である。相対単純対象のExt複体がperfectかつ基底変換と両立する局所変形では、derived Nakayamaにより同じ次数・同じ階数が保たれる。量子化節では各添字区間の有限な相対bar複体でこの仮定を確認した。従って本稿の有限自由cornerを持つ局所族に適用できる。

型 I では `i=1 mod 6` の `P_(i+3)` が第一項に1本、第二項に3本現れる。従って同じ論証では変形中の相殺を排除できない。実際の相殺例を構成したという主張ではない。

## 証明と計算の分担

- 全次数での生成性: 原稿のCox単項式から最初の矢印を取り除く帰納法。
- AS条件と長さ4: acyclic helixの一般構成。
- 第三・第四項: AS-Gorenstein双対性による極小分解の双対化。
- 第二項: Hilbert行列の逆。有限の初期部分と、各剰余での三次多項式恒等式により全次数を確認。
- 表示した関係式の極小独立性: 同じCox単項式を与える経路を、同じ始めまたは終わりの矢印を持つ短い関係で同一視したグラフの連結成分数。
- コード: 上記の初期部分の計算、無限末尾の記号的恒等式、両型のBetti数、型 II の各順序対の純粋性を実行確認済み。
- 形式証明器による検証は未実施。

## 次の研究

型 II の有限threadの変形を逆Serreで延長する局所代数的AS族は構成済み。次は各枝の小さい関係式表示と幾何を求める。全局所11枝の左右局所Noether性とgraded coherence、および各体ファイバーの通常のtailsのhd=3は証明済み。8次元鉛筆枝では3段移動・Serre平方根・実際の半反標準包含も得た。全AS正則Z代数の大域分類、量子化同士の同型判定、全体での3周期性を保つ部分族の分類は別の課題として扱う。
