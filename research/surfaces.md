# 非可換 V7 の del Pezzo 曲面

2026-12-06 / v0.8

## 研究の焦点

`s=h+f=2h-E` と置くと `-K_X=2s`、`s^3=7` である。滑らかな `S∈|s|` は、爆発点を通る滑らかな二次曲面の一点爆発であり、随伴公式から `-K_S=s|S` の次数7 del Pezzo 曲面になる。Cox 方程式は `g=wℓ(x)+e q(x)`、P3 上では `G=wℓ(y)+q(y)` である。

曲面を保つ問題を優先する理由は、非可換三様体の抽象的存在だけでなく、曲面の変形・正規元・Serre 関手の平方根を同じ具体例で比較できるためである。全局所AS族のNoether/coherenceは証明できたが、全ASモジュライの同型分類とは別の問題として管理する。

## 最優先：OUの次数7型との比較

一次資料は Okawa–Ueda, *Marked Artin–Schelter surfaces of del Pezzo types*, [arXiv:2508.04986v1](https://arxiv.org/pdf/2508.04986v1)。Definition 1.1 はAS3のqgrによるAS surfaceと、古典rolled-up quiverの型を持つdel Pezzo typeを区別する。Definition 5.2 の型は単なるHilbert関数ではなく単純加群の分解 (5.4) で定まる。Theorem 6.4 は標識付きpotentialモジュライと楕円データの双有理比較であり、次数7は n=2（次数3の二線束と次数1の二線束）。曲面そのものの既知分類と、V7の内部での半反標準包含・延長は別問題。

古典五項列 G=(O,a,b,a+b-e,a+b) のrolled-up quiver Q7の矢は（添字0,...,4）0→1,0→2 各2、1→3,1→4,2→3,2→4,3→4,3→0 各1、4→0 が3、計13本。周期を跨ぐ後二組を含む。反対向き矢がなく、CY3単純分解で次数1と2の同一添字対の支持は交わらない。各corner有限自由な局所変形では固定始終点の正規化bar複体を最小化すればBetti数を全ファイバーで保持する。既存8枝の通常のqgr同値と合わせて、この局所族の曲面はOUの固定Q7型のAS surfaceと認識できる（前向き積とOUの右加群規約はoppositeで揃える）。これは全potentialの大域分類ではない。計算は `scripts/dp7_ou_type.py`、証明は `surface-quantization.tex`。

滑らかなE上の五線束を (O,A,B,F,H)（H=ABM）とする。古典SはP1×P1の一点爆発で、a-e,b-eを同時収縮するとP2になる。F=a+b-eはその直線類。曲線上でA,BからFへの非零射のconeはそれぞれ点p1,p2のskyscraperで、O_E(p1)=F/A, O_E(p2)=F/B。p1≠p2。点での左twistはHをH(p1+p2)=F²Mに移す。この曲線上のcone計算からOU形式のデータ L0=F, L1=FM, M1=F/A, M2=F/B を得る（逆はF=L0, M=L1/L0, A=L0/M1, B=L0/M2）。OUの標識・mutationのshift・左右・potentialを含む族の一致を次に精査する。ここでは曲線上の明示式であり、全marked AS surfaceの大域同型やambientの一意復元は主張しない。

最重要の次の問題は、8変数半反標準対からOUの次数7のモジュライへの忘却射を作り、局所の全方向という既存結果を、一般点・境界での延長の存在・一意性・ファイバー記述へ強めること。明示Sklyanin中央商との比較もまず曲面の標識から行う。三次元blow-upの精密認識は後続課題。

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
2. **有限データの代数化。** X の既採用6項列と S の5項列 `G=(O,O(a),O(b),O(a+b-e),O(a+b))` を使う。`U=G⊗O(-2K_S)` とすれば端同型代数の次元は123と23、混合 `M=Hom(T,i_*U)` の次元は406で、552次元の三角代数に符号化できる。固定 S の全 Jacobi スキーム（冪零構造を含む）の pointed étale 局所基底上で有限対を代数化する。AS4/AS3と古典Hilbert関数を全剰余体で保つ。8次元鉛筆に制限した曲面側は形式miniversal。Artin 近似の対象は有限個の結合律であり、選んだ形式層の全次数を代数化したとは主張しない。全固定Sスキーム上ではperfect関手までの結論である。8枝では後述の中央環・tailsの比較を加えてcoherent heartの閉埋め込みを証明する。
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

`cone(G3→G4)` は例外対象であり、mutation後の列はfull strong。その代数は16次元二次曲面ブロックQと4次元点加群Mqによる21次元一頂点拡大。点加群の矢印係数を明示した。このQは `(E,AM,B,A)` のadmissible cubic quadricで実現でき、正規自己同型が `τ=t_m` であるため幾何的爆発中心は `τ^-1q=p0` となる。

## 実際の楕円型曲面とvery strong列

`elliptic-blowup-comparison.tex` の認識で使うquadrupleは **(E,AM,B,A)** であり、(E,A,B,AM)へ無断で順序を変えない。AとBは次数2で相異なり、H=ABM、F=AB(-p0)、HF^-1=O(q)。9矢印の関係から、頂点2を通る四つの積は行列式1、頂点1を通る積は−(1+α)。よってrank≥2の近傍を1+α≠0へ縮めれば必要なadmissibilityは自動的に成立する。

quadricのsquare collectionの制限は(H^-1,AH^-1,BH^-1,O)。点爆発αの例外対象C=O_Lに対して0→K→α*O→C→0を使い、(P0,P1,P2,P4,C)の21次元one-point extensionと、(P0,P1,P2,K,P4)の23次元Γをcoherent sheafで実現する。

正規シフトの量を求めるには、M=Oを含むPic0の連結族でdegree4のnormal kernelとdegree5のkernelを比較する。τ*L_i=L_{i+4}=L_i M^-2は2-torsionの曖昧さを残すが、古典点でτ=idであることと連結性がそれを除く。従ってτ=t_m、爆発点p0を得る。

反標準収縮δのkernelは有限star quiverの補題で消す。RΓ(Q)=0ならQは3頂点のhereditary blockに属する。Eへの制限が一点の半単純層k(p)の直和であれば、二項複体のrankはc=a+b、cokernel長は2c、しかし必要生成元は高々cなのでc=0。**一点支持だけでは不十分**で、長さ2の厚い点が反例となる。bounded kernelを消した後、cd Rδ*≤1のspectral sequenceとcoherent cohomologyを使ってLδ*の幅[-1,0]を証明し、循環を避ける。

五対象G_iはδ-acyclicでactual qgrのcoherent sheafに移る。Homの曲線への制限が全て同型であるため、0→G_j(-1)→G_j→i_*L_j→0のboundaryから
`Ext²(G_i,G_j(-1))=H¹(E,L_i^-1 L_j)=D Hom(G_j,G_i)`、他のExtは零。
両変数自然性と楕円曲線の積によりDΓの**双加群**同型になり、Serre=(-1)[2]を得る。degree≥7n−4>0の消滅からvery strong性、t-exactな次数シフトからheartのhomological dimension 2も従う。単なるfinite algebraのgldimからheartの次元を推論していない。

滑らかなPoisson方向λ=tλ1+…、λ1≠0では、s_λ/tの滑らかな曲線族上でMは特殊点でO、一般点で非自明になる。有限étale群Pic0[N]のsectionの一致集合が開閉であることから、一般点のMは非torsionである。これはZariski開条件ではない。

## 形式半反標準同型と有限球面対

`formal-half-anticanonical.tex` ではcanonical方向のDQ双加群をSpencer分解で直接構成する。最高次形式θに対し左作用aθ=θR_a、右作用θa=θL_aとし、標準表示変更φでθφ^-1として貼る。半古典差はLie微分L_Xaθ。inverse dualizing Ext^d(A,A^e)と向きを混同しない。

固定Sの一般鉛筆Πのglobal Poisson centralizerは零である。唯一の一次元零点成分が非退化な楕円曲線Eであり、Aut(E,O_E(1))は有限だからである。明示例G=wx+yz、F=wy+x²+z²ではpencil determinant λ⁴−4、判別式−16384、放物作用のrank12をコードで確認する。普遍8変数に恒等を法とする形式自己同型の最初の項を取れば、多項式係数のPoisson vector fieldが一般点で零になり消える。H¹(O_X)=0で左自明化したI^-2⊗Ωの右作用はこの自己同型なので、自明となる。

従って固定SのPoisson方向が量子的半反標準Cartier対を持つ必要十分条件は8次元鉛筆枝に属すること。特殊な一変数量子化を任意に選んだ場合の一意性までは主張しない。一般自己同型が残る場合、I^-2⊗Ωの右作用σが障害であり、H¹(O)=0だけではσを消せない。

有限ambient Λでは恒等を法とする自己同型を**内部**自己同型まで消す。logσの導分、HH/Gerstenhaber比較、同じcentralizer消滅で証明する。これによりinverse twist Kの平方をDΛ[-3]へ同定し、そのchain equivalenceを有限Artin方程式へ加えて代数化する。T=K^-1は3段移動、T²=Serre^-1[3]。曲面側cotwistも同様にSerre^-1である。

局所Noether性と中央section ring拡大の詳細は `quantization.md` と `noetherian-central-extension.tex`。κK=Kκの一つのhomotopyを保持し、V=O(h+2s)からB/gB=Dを作る。選んだ無限形式層全体、cyclic trace、無限個のhigher coherenceをArtinで代数化したとはしない。

## 通常のcoherent包含と三次元heart

`ordinary-tails.tex` が有限球面対を通常のqgrへ接続する。導来tails局所化を高次数の有限図式の持上げで直接証明し、orbitの有限対角分解によりOUのgraded-perfect商を通常のDb(qgr)へ移す。全11枝では各体ファイバーでhd=3、Serre=(-1)[3]。正則な8変数局所基底ではDb(qgr B)=PerfΛ_Rも基底全体で成立する。

G6⊕Vの通常のorbitの二つのcornerにtails Moritaを使う。低次数の高次Homは (n,i,q,dim)=(0,0,3,4),(0,1,3,1),(0,5,1,1),(1,2,1,1) のみで、H0と同居しない。この有限証明書はsurface_pair.pyにある。古典の評価写像の核へSerre消滅を適用し、固定次数の積を全大次数で全射にする。各次数の余核にNakayamaを使うので無限個の開条件を仮定しない。cornerの有限生成性によりtorsionへのTor1も有界となり、帰納関手はSerre商へ降りる。

BのheartはC_T、さらにC_T^(2)=C_Θを介して六周期ASと同じである。曲面側DもΓの五対象orbitの最後のcornerと比較する。LT=ULのmateと随伴から、有限球面関手FがB→Dの完全な押し出しの導来関手に一致する。体ファイバーのSerreはambient (-2)[3]、surface (-1)[2]、hdは3/2。中央ideal B(-1)の平方はR-linear相対Serre[-3]となる。導来押し出しの完全忠実性は主張しない。

forward積では左qgrを使う。通常の右加群で定義するVdBの楕円環との比較はD=R_ell^op。反標準曲線の正次数コホモロジー消滅を用い、各次数の中央完全列を比較してR_ellのsaturationも直接示す。無限位数条件をこの比較に用いない。通常の切断環Bは9生成元50二次関係、Dは8生成元42二次関係だが、B自体のAS正則性を意味しない。

## Sklyanin鉛筆による三次元環

`central-pencil-saturation.tex` は次の直接構成を与える。Sを4次元Sklyanin、T=S^(2)、Z=k[Ω0,Ω1]とし、W⊂T1をH0(E,N(-p))の逆像（dim9）とする。B=k〈W〉。

全次数で **T/B=⊕_{n≥1}Z(-n)^n**。証明はN=T/BのN/Z_+Nの次数n次元nを先に計算し、各中央方向ΩではRSS一点爆発のHilbert関数からdim(N/ΩN)_n=binom(n+1,2)を使う。free cover F→Nのkernelが無限個のΩFに含まれるため零。最初からB/Z_+Bの単射を仮定していない。従ってB∩ΩT=ΩB、B/ΩB=(T/ΩT)(p)、B/Z_+B=THCR(E,N(-p),τ)。

Bはstrongly noetherian domain、Hilbert (1+5t+t²)/(1-t)^4、9生成元・50二次関係。15個の中央性の関係と35個の曲線二次関係のliftで足り、Z-flat性で高次関係を消す。滑らかな中央quadric方向の商はRSSの意味でsmoothな次数7の楕円型曲面で、qgrへの実際の中央Cartier包含を得る。ここでsmoothは有限hdを意味し、Γとの認識を経ずにhd=2とSerre=(-1)[2]を結論しない。特異な4方向もdomainとRSS Hyp2.2を満たし、Hilbert計算は適用可能。

可換特殊化にはΛ=k[t]_(t)、c=−(a+b)/(1+abt⁴)、ab(a+b)≠0を用い、巡回(i,j,k)について
`[z,xi]=t ai{xj,xk}, [xj,xk]=t{z,xi}`
を課す。一般点はx0=tzで通常のSklyanin、特殊点は可換多項式環。中央式U,Vとpoint curve P0,P1は**別の式**であり、本文に全係数を載せる。各次数のgeneric rankとclosed dimensionが一致して自由、σ0=idとgeneric非自明性から一般点のσは無限位数。点のsectionはétaleに取れる。生成環Bの特殊像のHilbert数を比較すると、Bは可換V7の2H−E切断環へ平坦特殊化する。半古典括弧は −1/2 det(dQ0,dQ1,df,dg)、Q0=Σxi²、Q1=z²+(a+b)x2²+bx3²。P3の一形式Q1dQ0−Q0dQ1の一次ジェットはradial∧constant型なので点爆発へliftし、R22,pの非零方向である。一般の定数r,sを選んだ中央商(rU+sV)も次数別平坦で、特殊ファイバーは古典dp7、genericはRSSのsmoothな次数7楕円型曲面となる。

明示Sklyanin環と構成済みの半反標準対との同定は、曲面側のOU比較に必要な範囲から進める。ambient全体の比較は次段階とする。有限球面対の中央環と第二型AS窓のtails比較、体ファイバーのhd=3/2と半反標準性は解決済み。明示環への移送には、商の五項列との認識と双加群Ω_Bのcentral shearを調べる必要がある。中央商やa-invariantだけではuntwistを結論しない。一般のpoint idealの通常冪を使うnaive Reesでは、VdB §1.1のyx−xy−y=0、I^n=(x^n,y)の例のように例外曲線を失い得る。この障害を無視せず、上の中央pencilの全次数飽和を使う。

## 非可換P3への点爆発

Orlov型SODの存在を当面の達成基準とし、14641型の精密認識、Rees、点jet/gluingを低優先の将来課題とする。非可換P3への点爆発という解釈は [point-blowup.md](point-blowup.md) を正本ノートとする。全11局所枝にrank56の四項部分圏とcoherentな点を持つ圏論的縮約を構成し、明示Sklyanin環には同じ分数除法環と、古典の例外平面の構造層へ平坦特殊化する右加群を得た。その全中央断面はRSSの例外直線である。一方、一般楕円鉛筆の古典例外平面はPoisson因子でなく、二側閉部分空間としての量子化は不可能。曲面の半反標準Cartier包含とは異なる種類の例外対象であり、標準blow-upとの比較は点と第二の例外対象のgluingに残る。

## 一次文献との比較

- Calaque–Halbout, *Weak quantization of Poisson structures*, J. Geom. Phys. 61 (2011), 1401–1414, DOI 10.1016/j.geomphys.2011.03.004, [arXiv:0707.1978v3](https://arxiv.org/abs/0707.1978v3), Theorems 3.3, 3.5 / Proposition 3.15。Lie algebroid の形式性と actual quantization の存在を入力とする。完備局所基底への拡張は有限次元核の小拡大ごとの同じ議論による。
- Rigal–Zadunaisky, *Twisted semigroup algebras*, arXiv:1406.2985v2, Theorems 2.1.9, 3.2.7, 3.2.9。細かい格子次数の cocycle twist と、通常の N 次数への変更を区別する。
- Yekutieli–Zhang, *Serre duality for noncommutative projective schemes*, Proc. AMS 125 (1997), 697–707。balanced dualizing complex からの射影的双対性を使う。
- de Naeghel–Van den Bergh, *Ideal classes of three-dimensional Sklyanin algebras*, J. Algebra 276(2) (2004), 515–551, DOI 10.1016/j.jalgebra.2003.09.023, [arXiv:math/0503729](https://arxiv.org/abs/math/0503729), Appendix A, Theorem A.4 / Corollary A.5。有限ホモロジー次元を先に証明した上で、二対象の Serre 双対性へ進む。
- Dolgushev, *The Van den Bergh duality and the modular symmetry of a Poisson variety*, Selecta Math. 14 (2009), 199–228, DOI 10.1007/s00029-008-0062-z, [arXiv:math/0612288v3](https://arxiv.org/abs/math/0612288v3), Proposition 2 / Theorem 2。smooth affine・canonical 自明の仮定を持つ。同論文の Ext^d(A,A^e) は inverse dualizing bimodule であり、canonical bimodule には逆を取る。
- Smith–Van den Bergh, *Noncommutative quadric surfaces*, J. Noncommut. Geom. 7 (2013), 817–856, DOI 10.4171/JNCG/136。4次元 Sklyanin 代数内の中心二次曲面鉛筆が既知である。本稿の V7 への一点爆発や曲面の同時変形がこの結果だけで従うとはしない。
- Rogalski–Sierra–Stafford, *Ring-theoretic blowing down II*, J. Noncommut. Geom. 17 (2023), 1045–1097, DOI 10.4171/JNCG/510。非可換二次曲面と非可換平面の爆発・収縮による比較が既知である。刊行版Lemma7.8（arXivでは7.9）でSklyanin quadricの任意点の一点爆発のsmoothnessを確認。Prop2.12のg-torsionfree双対性は参考になるが、本稿のSerre同型は有限tilting窓と曲線のboundaryから直接証明する。
- Van den Bergh, *Blowing up non-commutative smooth surfaces*, Mem. AMS 154(734) (2001), DOI 10.1090/memo/0734, [arXiv:math/9809116](https://arxiv.org/abs/math/9809116)。非可換 del Pezzo の曲面爆発の基礎。§1.1 の naive Rees algebra の障害、§5.1、§6、Propositions 8.3.1–8.3.3、Theorem 8.4.1、Propositions 9.1.8 / 9.2.3と式(9.11)を使用する。三様体の一点爆発への直接適用はしない。
- Rains, *The noncommutative geometry of elliptic difference equations*, [arXiv:1607.08876v4](https://arxiv.org/abs/1607.08876v4) (2019)。滑らかな反標準曲線を持つ有理曲面の1パラメータ非可換変形が既知である。今回の有限対や非可換 V7 内の包含との同一視は未証明。
- Pym, *Constructions and classifications of projective Poisson varieties*, [arXiv:1701.08852](https://arxiv.org/abs/1701.08852), §3.2.2 / Example 3.8。二次曲面鉛筆と楕円 (2,2) 基底曲線による Poisson 構成の文献上の位置づけ。

- Van den Bergh, *Noncommutative quadrics*, IMRN 2011(17), 3983–4026, DOI 10.1093/imrn/rnq234, [arXiv:0807.3753](https://arxiv.org/abs/0807.3753), §5.4、Theorems5.5.6–5.5.7、Corollaries5.5.8–5.5.9。admissible quadruple、normal elliptic divisor、noether性を入力とする。
- Belmans–Raedschelders, *Derived categories of noncommutative quadrics and Hilbert squares*, IMRN2020(19), 6042–6069, DOI10.1093/imrn/rny192, [arXiv:1605.02795](https://arxiv.org/abs/1605.02795), Proposition3.12。cubicのlinear collectionをsquareへmutationする箇所。
- Rogalski–Sierra–Stafford, *Noncommutative blowups of elliptic algebras*, Algebr. Represent. Theory18(2)(2015),491–529, DOI10.1007/s10468-014-9506-7, [arXiv:1308.2216](https://arxiv.org/abs/1308.2216), Hyp2.2、Prop2.4/5.2、Thm5.3。infinite translationを仮定するがquadric smoothnessは仮定しない。中央pencilの全方向に対するHilbert計算の入力。
- Smith–Stafford, *Regularity of the four dimensional Sklyanin algebra*, Compositio Math.83(3)(1992),259–289, [原文](https://www.numdam.org/item/CM_1992__83_3_259_0/), Thm0.3、Prop2.4(p267)、Thm3.4(iv)(p274)、Cor3.9(p276)。scaled traitの中央式とpoint curveを別々に原典照合した。
- Kashiwara–Schapira, *Deformation quantization modules*, Astérisque345(2012), [arXiv:1003.3304](https://arxiv.org/abs/1003.3304), §2.5、Lemmas2.5.3–2.5.4。多変数の代数的Spencer構成は本文で直接展開。2026-08-21の著者errataはThm1.6.6の補完であり、ここで使う補題に訂正はない。
- Orlov, *Derived categories of coherent sheaves and triangulated categories of singularities*, in *Algebra, Arithmetic, and Geometry*, vol. II, Progress in Mathematics270 (2009),503–531, DOI10.1007/978-0-8176-4747-6_16, [arXiv:math/0503632](https://arxiv.org/abs/math/0503632), §2.1式(3)直後。通常のtailsのHom表示を比較し、一般次数零部分と導来局所化は本文で直接証明する。
- Anno–Logvinenko, *Spherical DG-functors*, JEMS19(9)(2017),2577–2656, DOI10.4171/JEMS/724, [arXiv:1309.5035](https://arxiv.org/abs/1309.5035), Definitions5.1–5.2、Proposition5.3。twist/cotwistの向きと随伴比較を使用する。

曲面の一般形式量子化や toric twist の理論自体を新結果とはしない。固定 V7 の成分分類、全曲面 Poisson の延長、明示 AS 族内の正規因子と結びつけた具体的主張の新規性は未確定である。
