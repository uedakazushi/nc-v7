# 非可換 V7 の del Pezzo 曲面

2026-12-06 / v0.4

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

正規化 `G=wx+yz`、`F=w(my+nz)+(x,y,z)M(x,y,z)^t`、対称行列 `M=(r_ij)`、`v=(a,b,c)` では、正確な Jacobi イデアルは

`J=(Mv, am, an, cm, bn, bm+cn)`。

nilradical は `ε=bm=-cn` が生成し、`ε²=0`。その annihilator は `r0` 以外の十変数が生成するイデアルである。従って被約成分の交叉に加えて、`F=r0 x²` の直線上に平方零の埋め込み構造がある。これは全 V7 の中心固定成分の一般重複度4とは別の現象である。

固定した曲面 Poisson の延長は、`(m,n)≠(0,0)` なら一意、`m=n=0` なら `ker M`。滑らかな楕円零因子を持つ場合は前者であり、一意に鉛筆型へ延長する。曲面も動かす incidence の二成分は次元16と14で、一般の R22,p の因子は鉛筆、一般の L112^tr の因子は一つである。

## Poisson 半反標準条件が選ぶ枝

古典的な直線束同型 `I_S²≅ω_X` を自然な Poisson 加群同型として要求する条件も計算できる。`div(η)=-2S` の有理体積形式について、これは Hamiltonian vector field による η の不変性、従って `d(ι_πη)=0` と同値である。

`ι_πη = d(F/G)+ω/G` なので、その外微分の dw 成分は `-ℓ dw∧ω/G²`。滑らかさから ℓ は非零であり、閉性は `ω=0` と同値になる。ω に関する線形写像が単射なので、この結論は任意の係数代数上で成立する。従って条件を満たす部分**スキーム**は正確に被約で滑らかな8次元の鉛筆枝である。6次元枝の追加方向と、ε による平方零層はこの条件で消える。

これは一般の量子化で `I²=Ω` が得られるという十分性定理ではない。量子 canonical bimodule の半古典極限が標準 Poisson 加群と同定される場合の必要条件である。Dolgushev の affine・canonical 自明の場合の結果と、今回の大域的な主張を分ける。下記のトーリック族では `I²=Ω` を独立に直接証明した。

## Ore 族の障害

中心固定成分 `S_p` の非零テンソルは、射影 `q:X→P²` の縦方向を一般点で含む。一方、滑らかな半反標準 S は q の一般ファイバーと一点で交わり、q|S は双有理である。そのため S の一般点で縦方向を含めず、非零テンソルの Poisson 因子にはならない。

明示 Ore Cox 環でも、`[w,x_i]=e Q_i` に対して `g=wℓ+e q` が正規元なら `[g,x_i]=eℓ Q_i` が `(g)` に属する必要がある。w の次数を比較すると非零 ℓ に対して全 Q_i が零になる。この障害は、例外 P² や不変直線から得る別の曲面まで排除するものではない。

## 量子化の水準

1. **形式的な閉埋め込み。** 滑らかな Poisson 因子 S に対して `T_X(-log S)` の Lie algebroid 形式性を用いる。Calaque–Halbout の Theorem 3.5 と Proposition 3.15、`H²(X,O)=0` により actual sheaf quantization を得る。演算と貼合せが I_S を保つため、二側イデアルと商の形式量子化を同時に持つ。一般にはそのイデアルの二乗と量子的双対化両側加群の同一視まで含まない。
2. **有限データの代数化。** X の既採用6項列と S の5項列 `G=(O,O(a),O(b),O(a+b-e),O(a+b))` を使う。`U=G⊗O(-2K_S)` とすれば端同型代数の次元は123と23、混合 `M=Hom(T,i_*U)` の次元は406で、552次元の三角代数に符号化できる。固定 S の全 Jacobi スキーム（冪零構造を含む）の pointed étale 局所基底上で有限対を代数化する。AS4/AS3と古典Hilbert関数を全剰余体で保つ。8次元鉛筆に制限した曲面側は形式miniversal。Artin 近似の対象は有限個の結合律であり、選んだ形式層の全次数を代数化したとは主張しない。代数化後の perfect 圏間の関手と、coherent heart の閉埋め込みを同一視しない。
3. **明示的な代数的閉埋め込み。** skew Cox 環の正規な二項式 `x1w-ζ x2x3e` を用いる。以下の全非零パラメータで平坦性・noetherian 性・実際の qgr 閉埋め込み・ホモロジー次元2・反標準の ampleness・半反標準双加群同型を証明する。この族は一般の楕円型鉛筆の明示量子化とは別である。

これらの証明・仮定を公表原稿の曲面の節にまとめる。計算は証明の代用ではなく、明示式・次元・Hilbert 関数の独立確認とする。

`T|S` は tilting ではない。`Ext²_S(L3|S,L0|S)=H²(S,K_S)=C` が反例であり、六項有限窓の単純な商を曲面のtilting代数として扱わない。通常の閉埋め込みの pushforward は導来圏では一般に完全忠実でない点にも注意する。

## 正規二項式による実際の非可換 del Pezzo 因子

完全な証明は `papers/sections/normal-divisor.tex`。変数順 `(x1,x2,x3,e,w)`、交換関係 `zi zj=qij zj zi` とする。`gζ=x1w-ζ x2x3e`（ζ≠0）が正規となる必要十分条件は、指数差 `d=(1,-1,-1,-1,1)` が交換 bicharacter χ の根基に入ることである。パラメータは連結な6次元トーラスで、

```
q15=q12 q13 q14,       q25=q12 q23 q24,
q35=q13 q34/q23,       q45=q14/(q24 q34).
```

全Picard次数で商は自由で、`x1` と `w` が同時に現れない順序単項式が基底。`B=⊕ C_ns`、`D=B/(gζ)` は noetherian な twisted 半群環であり、`qgr D→qgr B≃qgr A_II` は正規 Cartier 閉埋め込みとなる。細格子の twist により型IIの極小解消を移せるため、skew Cox の A_II は、今回の正規条件を課さない一般の全非零 qij でも AS4・指数6である。

曲面には通常の Zhang twist を除いて `qeff=q12 q23/q13` が残る。最も簡単な代表は

```
x2 x3 = q x3 x2,
x2 w  = q w x2,
x3 w  = q^(-1) w x3,
```

で、他の変数対は可換、`g=x1w-x2x3e`。q=2 は明示的な非可換例である。次数零の分数斜体が `C_q(a,b)` なので q≠1 の例は可換曲面の通常の Zhang twist ではない。細格子 twist の同値を通常の qgr の可換性と混同しない。

`a=x2/x1,b=x3/x1,t=ex1²` と置くと、D は `C_q[a±,b±][t]` 内で8個の一次元生成元 `t·{1,a,b,a²,ab,b²,a²b,ab²}` により生成される。28個の交換式と14個の toric 二項式を合わせた42個が極小二次関係である。Hilbert 級数は

`H_B=(1+5t+t²)/(1-t)^4`, `H_D=(1+5t+t²)/(1-t)^3`。

五頂点の正規切断による各 affine chart が量子平面である。Ore 局所化と有限 Čech 複体からまず有限ホモロジー次元を示し、その後 Serre 双対性により qgr D のホモロジー次元が正確に2となる。三様体側にも六つの量子 affine 3-space chart があり、qgr B はホモロジー次元3。正規元商であることだけから滑らかさを推論していない。

内部半群生成元は ambient では `u=(1,1,1,1,1)`、曲面では `m1=(1,0,0,0,1)` の像。`2m1-u=d` と χ(-,d)=1 から、正規化自己同型は `νg²=νu`。従って `I=gB` に対し、次数付き双加群として

`I⊗_B I≅Ω_B`, `I/I²≅Ω_D`

を得る。これにより `(-⊗I^(-1))²≅S_B^(-1)[3]` が成立する。平方根には正規化自己同型が含まれ、単なる添字3移動と同一視しない。

6個の Cox 表現パラメータの半古典像は、商トーラス `(a,b,c=w/(ex1))` 上で**階数1**。Casimir は `c/(ab)` であり、この族は R22,p と toric 対数型の交叉に属する。従って一般の楕円反標準曲線を持つ8次元族を構成したとは言わない。

曲面側の6頂点の切断窓は108次元、15矢印・15関係だが、tilting ではない。対の代数化に使った23次元の5頂点代数とは役割が異なる。

## 八変数代数と楕円幾何

`gamma-eight.tex` には23次元Γの8変数多項式族を収めた。9矢印・4関係であり、全A8で自由かつ大域次元2。原点の形式完備化はminiversal。15関係係数の変形から3+4次元のgauge方向を明示的に消し、単なるパラメータ数え上げを使わず証明した。`gamma_miniversal.py` は28道から23標準道、全114結合積、相対Hochschild微分の階数36・16と8方向の独立性を確認する。

`elliptic-geometry.tex` では、最初の4頂点の点表現moduliが固定Sであり、第5頂点を加える条件が3行3列の行列式であることを示す。行列式の係数写像 `A8→H0(S,−K)` は原点でétale。その一次項と局所括弧はoppositeの符号を除き一致する。原点のmoduliはS全体、一般点では反標準楕円曲線E。基底原点の爆発後、共通例外因子を除くと普遍反標準曲線の平坦族になる。`(2,2)`方程式のpでの重複度がmの場合、S上の因子には狭義変換のほか `(m−1)e` が現れる。

滑らかなEでは `0→O³→O(a)⊕O(b)⊕O(a+b−e)→j_*L4→0` から次数4のL4を得る。Γは五直線束 `(O,a,b,a+b−e,L4)` の順方向切断代数である。`M=L4⊗O(−a−b)|E` は非自明なPic0の元。`p0=E∩e`、矢印tの零点をqとすると `M=O_E(q−p0)`。miniversal性とこの幾何表示は証明済みだが、全パラメータの大域同型類分類とは異なる。

`cone(G3→G4)` は例外対象であり、mutation後の列はfull strong。その代数は16次元二次曲面ブロックQと4次元点加群Mqによる21次元一頂点拡大。点加群の矢印係数を明示した。次はこのQをadmissible cubic quadricで実現し、qと幾何的爆発中心の関係を確認する。

核心は曲面爆発を非可換三様体の内部へ埋めることであり、既知の曲面爆発の存在では未解決のままである。ambient の候補には点の自己同型軌道と Cartier bimodule の捩りを組み込んだ Rees/Cox 表示を使い、二次式の狭義変換の normality、平坦商、noetherian 性、双対化 bimodule を同時に追跡する。通常の ideal powers をそのまま使う naive Rees algebra は信用しない。Van den Bergh の §1.1 では `yx-xy-y=0` の点 ideal について冪が `(x^n,y)` となり、期待する例外曲線を失う例がある。

中央正則二次式による商であることも smoothness の十分条件ではない。Smith–Van den Bergh の Sklyanin quadric pencil には4つの特異メンバーがある。現在のトーリック族では chart から独立に滑らかさを証明済みであり、楕円型でも対応する判定を別途用意する。量子的半反標準性は次数の一致ではなく、例外因子の捩りを含めて正規化自己同型と canonical bimodule を比較する。

## 一次文献との比較

- Calaque–Halbout, *Weak quantization of Poisson structures*, J. Geom. Phys. 61 (2011), 1401–1414, DOI 10.1016/j.geomphys.2011.03.004, [arXiv:0707.1978v3](https://arxiv.org/abs/0707.1978v3), Theorems 3.3, 3.5 / Proposition 3.15。Lie algebroid の形式性と actual quantization の存在を入力とする。完備局所基底への拡張は有限次元核の小拡大ごとの同じ議論による。
- Rigal–Zadunaisky, *Twisted semigroup algebras*, arXiv:1406.2985v2, Theorems 2.1.9, 3.2.7, 3.2.9。細かい格子次数の cocycle twist と、通常の N 次数への変更を区別する。
- Yekutieli–Zhang, *Serre duality for noncommutative projective schemes*, Proc. AMS 125 (1997), 697–707。balanced dualizing complex からの射影的双対性を使う。
- de Naeghel–Van den Bergh, *Ideal classes of three-dimensional Sklyanin algebras*, J. Algebra 276(2) (2004), 515–551, DOI 10.1016/j.jalgebra.2003.09.023, [arXiv:math/0503729](https://arxiv.org/abs/math/0503729), Appendix A, Theorem A.4 / Corollary A.5。有限ホモロジー次元を先に証明した上で、二対象の Serre 双対性へ進む。
- Dolgushev, *The Van den Bergh duality and the modular symmetry of a Poisson variety*, Selecta Math. 14 (2009), 199–228, DOI 10.1007/s00029-008-0062-z, [arXiv:math/0612288v3](https://arxiv.org/abs/math/0612288v3), Proposition 2 / Theorem 2。smooth affine・canonical 自明の仮定を持つ。同論文の Ext^d(A,A^e) は inverse dualizing bimodule であり、canonical bimodule には逆を取る。
- Smith–Van den Bergh, *Noncommutative quadric surfaces*, J. Noncommut. Geom. 7 (2013), 817–856, DOI 10.4171/JNCG/136。4次元 Sklyanin 代数内の中心二次曲面鉛筆が既知である。本稿の V7 への一点爆発や曲面の同時変形がこの結果だけで従うとはしない。
- Rogalski–Sierra–Stafford, *Ring-theoretic blowing down II*, J. Noncommut. Geom. 17 (2023), 1045–1097, DOI 10.4171/JNCG/510。非可換二次曲面と非可換平面の爆発・収縮による比較が既知である。明示楕円型を構成するときの比較対象とし、未確認の同一視に使わない。
- Van den Bergh, *Blowing up non-commutative smooth surfaces*, Mem. AMS 154(734) (2001), DOI 10.1090/memo/0734, [arXiv:math/9809116](https://arxiv.org/abs/math/9809116)。非可換 del Pezzo の曲面爆発の基礎。§1.1 の naive Rees algebra の障害、§5.1、§6、Theorem 8.4.1 / Corollary 8.4.3 を比較対象とする。三様体の一点爆発への直接適用はしない。
- Rains, *The noncommutative geometry of elliptic difference equations*, [arXiv:1607.08876v4](https://arxiv.org/abs/1607.08876v4) (2019)。滑らかな反標準曲線を持つ有理曲面の1パラメータ非可換変形が既知である。今回の有限対や非可換 V7 内の包含との同一視は未証明。
- Pym, *Constructions and classifications of projective Poisson varieties*, [arXiv:1701.08852](https://arxiv.org/abs/1701.08852), §3.2.2 / Example 3.8。二次曲面鉛筆と楕円 (2,2) 基底曲線による Poisson 構成の文献上の位置づけ。

曲面の一般形式量子化や toric twist の理論自体を新結果とはしない。固定 V7 の成分分類、全曲面 Poisson の延長、明示 AS 族内の正規因子と結びつけた具体的主張の新規性は未確定である。
