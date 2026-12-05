# 非可換 V7 の del Pezzo 曲面

2026-12-06 / v0.3

## 研究の焦点

`s=h+f=2h-E` と置くと `-K_X=2s`、`s^3=7` である。滑らかな `S∈|s|` は、爆発点を通る滑らかな二次曲面の一点爆発であり、随伴公式から `-K_S=s|S` の次数7 del Pezzo 曲面になる。Cox 方程式は `g=wℓ(x)+e q(x)`、P3 上では `G=wℓ(y)+q(y)` である。

曲面を保つ問題を優先する理由は、非可換三様体の抽象的存在だけでなく、曲面の変形・正規元・Serre 関手の平方根を同じ具体例で比較できるためである。一般の AS 代数の noetherian 性や全同型分類とは別の問題として管理する。

## 固定した曲面上の全 Poisson 構造を延長する

固定 `g∈H0(X,O(s))` に対し、`j_g(a)=g da-a dg` は `Ω¹_X(2s)≅Λ²T_X` の大域切断である。局所自明化の選択に依存せず、任意の `a` について可積分である。核は `Cg`。随伴の符号を合わせると、S への制限は `a|S` となる。

`H¹(X,O)=0` と `0→O→O(s)→O_S(-K_S)→0` により、

`H0(X,O(s))/Cg ≅ H0(S,-K_S)`

は8次元の同型である。従って S 上の任意の Poisson 構造を、二次曲面鉛筆 `R22,p` から延長できる。この8次元線形部分は相互に Schouten 可換である。S を保つ全 Poisson 空間そのものとは区別する。

## 固定した曲面を保つ空間の二成分

`p=[1:0:0:0]`、`G=wℓ(y)+q(y)` とする。S に接する liftable な双ベクトル場は一意に

`α=G dF-F dG+G ω`,

`F∈H0(I_p(2))/CG`（8次元）、`ω∈Λ²⟨dy1,dy2,dy3⟩` に対応する一次一形式（3次元）として表せる。接する双ベクトル場の空間は11次元で、S への制限の核は3次元である。

`ω≠0` を `c(L dM-M dL)` と書く。`L,M,N` を独立な三つの線形座標にすると、Jacobi 条件は `G_w F_N-G_N F_w=0` に帰着する。G の滑らかさを使えば、G の倍数を引いた後の F は `Sym²⟨L,M⟩` に属する。従って被約空間は、8次元の鉛筆成分と、非零 ω 上の階数3の核束の閉包である6次元成分からなる。後者の一般元は `L112^tr` である。

この記述は、滑らかな半反標準 Poisson 因子を持つテンソルが `R22,p∪L112^tr` に含まれることを与える。各成分の全点にそのような滑らかな因子があるという逆向きの主張ではない。他の成分との交点に属するテンソルも排除しない。

## Ore 族の障害

中心固定成分 `S_p` の非零テンソルは、射影 `q:X→P²` の縦方向を一般点で含む。一方、滑らかな半反標準 S は q の一般ファイバーと一点で交わり、q|S は双有理である。そのため S の一般点で縦方向を含めず、非零テンソルの Poisson 因子にはならない。

明示 Ore Cox 環でも、`[w,x_i]=e Q_i` に対して `g=wℓ+e q` が正規元なら `[g,x_i]=eℓ Q_i` が `(g)` に属する必要がある。w の次数を比較すると非零 ℓ に対して全 Q_i が零になる。この障害は、例外 P² や不変直線から得る別の曲面まで排除するものではない。

## 量子化の水準

1. **形式的な閉埋め込み。** 滑らかな Poisson 因子 S に対して `T_X(-log S)` の Lie algebroid 形式性を用いる。Calaque–Halbout の Theorem 3.5 と Proposition 3.15、`H²(X,O)=0` により actual sheaf quantization を得る。演算と貼合せが I_S を保つため、二側イデアルと商の形式量子化を同時に持つ。一般にはそのイデアルの二乗と量子的双対化両側加群の同一視まで含まない。
2. **有限データの代数化。** X の既採用6項列と S の5項列を使い、二つの端同型代数と pushforward を表す有限両側加群を同時に変形する。Artin 近似の対象は有限個の結合律である。代数化後の perfect 圏間の関手と、coherent heart の閉埋め込みを同一視しない。
3. **明示的な代数的閉埋め込み。** skew Cox 環の正規な二項式 `x1w-c x2x3e` を用いる。正規性条件、全ファイバーの平坦性、半群環の noetherian 性と qgr 幾何を直接確認する。この族は一般の楕円型鉛筆の明示量子化とは別である。

これらの証明・仮定を公表原稿の曲面の節にまとめる。計算は証明の代用ではなく、明示式・次元・Hilbert 関数の独立確認とする。

## 一次文献との比較

- Calaque–Halbout, *Weak quantization of Poisson structures*, J. Geom. Phys. 61 (2011), 1401–1414, DOI 10.1016/j.geomphys.2011.03.004, arXiv:0707.1978v3, Theorem 3.5 / Proposition 3.15。Lie algebroid の形式性と actual quantization の存在を入力とする。
- Rigal–Zadunaisky, *Twisted semigroup algebras*, arXiv:1406.2985v2, Theorems 2.1.9, 3.2.7, 3.2.9。細かい格子次数の cocycle twist と、通常の N 次数への変更を区別する。
- Yekutieli–Zhang, *Serre duality for noncommutative projective schemes*, Proc. AMS 125 (1997), 697–707。balanced dualizing complex からの射影的双対性を使う。
- Smith–Van den Bergh, *Noncommutative quadric surfaces*, J. Noncommut. Geom. 7 (2013), 817–856, DOI 10.4171/JNCG/136。4次元 Sklyanin 代数内の中心二次曲面鉛筆が既知である。本稿の V7 への一点爆発や曲面の同時変形がこの結果だけで従うとはしない。
- Rogalski–Sierra–Stafford, *Ring-theoretic blowing down II*, J. Noncommut. Geom. 17 (2023), 1045–1097, DOI 10.4171/JNCG/510。非可換二次曲面と非可換平面の爆発・収縮による比較が既知である。明示楕円型を構成するときの比較対象とし、未確認の同一視に使わない。

曲面の一般形式量子化や toric twist の理論自体を新結果とはしない。固定 V7 の成分分類、全曲面 Poisson の延長、明示 AS 族内の正規因子と結びつけた具体的主張の新規性は未確定である。
