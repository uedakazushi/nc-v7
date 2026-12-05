# V7 の直線束例外列

2026-12-06 / v0.2

## 確定した結果と適用範囲

`papers/sections/exceptional-collections.tex` が証明の正本。
`h=H`, `f=H-E`, `-K=2h+2f` とする。very strong は充満例外列に対して
`Ext^k(L_i,L_j tensor omega^(-m))=0`（全 i,j、m>=0、k!=0）を要求する。
これは周期6の geometric helix の foundation であることに同値。
この三様体の直線束の場合には、全ての回転が strong であるという cyclic strong 条件とも同値。

分類は以下の同値関係を区別する。

| 許す操作 | 個数 |
| --- | ---: |
| 同一直線束の tensor | 正規化した順序付き列15個 |
| さらに helix 回転 | 3軌道（大きさ6,6,3） |
| さらに直交する隣接対象の交換 | 2型（大きさ12,3） |

代表元は

- I: `(0,f,2f,h,h+f,h+2f)`。
- II: `(0,f,2f,h+f,h+2f,h+3f)`。

「二型」は一般の mutation、任意のベクトル束、任意の導来圏の対象についての分類ではない。
回転だけで二型になるわけでもない。

## 証明と再現

射影束のコホモロジーから、前の項から後の項への許容差を次の13個に限定する。

`{(-1,2),(0,1),(0,2),(2,0),(2,1),(3,0)} union {(1,b):-2<=b<=4}`。

任意の二項差がこの集合に属する長さ6の正規化列を全列挙する。
反標準束の2乗以上の追加条件は、対応する座標が a>=1,b>=0 となるため自動的。
両代表元の充満性は射影束の半直交分解と P2 の Beilinson 列から直接従う。
回転・直交交換で全15列の充満性が従う。

```bash
python scripts/exceptional_collections.py
python scripts/exceptional_collections.py --table
```

依存は Python 3 標準ライブラリのみ。コードはコホモロジー、13個の差、15行の全列挙証明書、回転軌道、直交交換を整数演算で確認する。
2026-12-06 に実行して一致を確認済み。数学的証明と有限全列挙を併用しており、形式証明器での検証ではない。

## 非可換モデルを選ぶ際の事実

II は3項進むと `h+f` を tensor する。隣接 Hom 次元は `(3,3,1)` の反復。
I の隣接 Hom 次元は `(3,3,0,3,3,4)` で、一つの隣接対が完全直交する。
この意味で II は添字と生成元の整理に向く。
ただしこの情報だけで AS 正則性、次数1生成、関係式の個数、最小射影分解は判定しない。
実際の代数構成・比較の節で証明する。

## 確認した一次資料

1. Wanmin Liu, Song Yang, Xun Yu, *Classification of full exceptional collections of line bundles on three blow-ups of P3*, J. Korean Math. Soc. 56(2) (2019), 387–419. DOI: 10.4134/JKMS.j180204; arXiv:1810.06367. PDF本文の Proposition4.3、Theorems4.4/4.6 を確認。一般の例外列を9パターンに分類し、長さ6の充満性を証明している。本稿の15列は、最初の3パラメータ族を a=1..3,0..2,-1..1 に制限し、固定6列を残したものと一致する。
   https://arxiv.org/abs/1810.06367
2. Tom Bridgeland, David Stern, *Helices on del Pezzo surfaces and tilting Calabi–Yau algebras*, Adv. Math. 224(4) (2010), 1672–1716. DOI: 10.1016/j.aim.2010.01.018; arXiv:0909.1732. Definition3.1、Remark3.2、geometric と strong の区別を確認。V7の型は(6,4)。表題は曲面だが、この定義は一般の飽和三角圏およびFano多様体に対して述べられている。
   https://arxiv.org/abs/0909.1732
3. Anya Nordskova, Michel Van den Bergh, *NCCRs of cones over del Pezzo surfaces*, arXiv:2604.11319v3 (2026), Definition4.23。very strong の消滅条件を確認。曲面固有の傾き判定やNCCR分類定理を三様体へ適用していない。
   https://arxiv.org/abs/2604.11319
4. Klaus Altmann, Frederik Witt, *The structure of exceptional sequences on toric varieties of Picard rank two*, Algebraic Combinatorics 7(4) (2024), 1039–1074, DOI: 10.5802/alco.371。既知の一般的な分類の文脈として確認。本稿の証明には不要。
   https://alco.centre-mersenne.org/articles/10.5802/alco.371/

15列・3回転軌道・2型という数値が同じ形式で先行文献に明記されているかは未確認。
既知の直線束分類からの有限な抽出であり、新規の一般的例外列分類としては扱わない。
