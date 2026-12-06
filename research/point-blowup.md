# 非可換P3への縮約と点爆発の再構成

2026-12-06 / v0.8

研究の入口は [研究方針](../00_research_plan.md)。証明の正本は主原稿の [categorical-blowdown.tex](../papers/sections/categorical-blowdown.tex) と [point-blowup.tex](../papers/sections/point-blowup.tex)。このノートは未同定の構造と次の具体的な計算を整理する。

**優先順位：将来の課題。** Orlov型SODが古典と平行に存在することを当面の達成基準とする。四項部分圏の14641型の精密認識、一周期化、点のjet/gluing、Reesの比較を半反標準曲面研究・公表の前提にしない。本ノートの数学的成果と着手点は保持する。

## 1. 現在の結論の範囲

| 対象 | 証明したこと | 残る比較 |
| --- | --- | --- |
| 全11局所AS枝 | 有限mutationによる `<C0,C1,𝒫>`、4周期AS4型の非可換P3、古典pへ特殊化する点Q | 通常1周期AS代数の存在、点のjet/Extからのgluing再構成、標準blow-upの同定 |
| 八変数半反標準対 | 上の縮約と、既存の実際のdp7 Cartier包含・hd=3/2・Serre平方根が同時に存在 | 曲面の一点爆発とambient縮約の関手レベルでの両立 |
| 明示Sklyanin環B | S^(2)と同じ分数環、全中央quadric上のRSS一点爆発、平坦な例外平面右加群P | 抽象Bとの同型、Pの導来例外性、blow-down関手、明示側のhd=3/2とuntwisted canonical |
| 一般楕円鉛筆 | 古典の例外平面がPoisson因子でないこと、二側閉部分空間としての平坦量子化の不存在 | 一側加群・圏論的blow-upは排除されず、上で実際に構成されている |

可換の `X=Bl_p P3` では `s=2H−E_exc=h+f`、切断環は `⊕ H0(I_p^n(2n))`。半反標準曲面は二次曲面の狭義変換であり、dp7になる。非可換の構成でもこの二次式の消滅表示が出発点となる。

## 2. 有限mutationで得る縮約と点

第二型を第一型へ二回左mutationし、直交する2fとhを交換し、先頭三項をambientの逆Serreで回転する。古典の列は

`(2f,h+f,h+2f,2h+2f,2h+3f,3h+2f)`。

両端のE差のconeと最後のSerre回転から

`(C0,C1,P0,P1,P2,P3)=(j_*O_E,j_*O_E(1),O(2f),O(h+2f),O(2h+2f),O(3h+2f))`

を得る。全操作は有限perfect複体の評価・余評価・coneであり、局所環を変更する必要がない。非可換側でO(2f)によるtensor自己同値は仮定しない。特異な基底全体ではPerfの分解であり、絶対Db=Perfではない。

四項の代数はrank56、12矢印12二次関係。部分圏自身の `Θ_bd=Serre_𝒫^(-1)[3]` で4周期へ延ばすと、全Hom階数は `binom(j−i+3,3)`、体ファイバーはAS4・指数4、単純分解は1,4,6,4,1型。ambientのSerreを単に制限しているわけではない。

包含Jの左随伴を使い、`Q=Serre_𝒫 J^L(C1[-1])` と置く。古典の左随伴は `Rπ_*(-⊗O(-2f+2E))` で、`J^L(C1[-1])=O_p[-3]`、従ってQ=O_p。全iで `RHom(Pi,Q)=R` が次数0に集中する。forward積ではこれが左点加群、`Hom(C1[-1],Pi)` は右点加群である。

各体ファイバーではQは通常tailsのcoherent単純対象で、End=K。有限56次元代数との導来比較からHom/Ext1が有限なので、Ind(qgr)内の点はtinyでvery well-closedとなる。従って点のイデアルとのtensorに相当する右完全関手が存在する。相対基底全体に渡るこの関手の族は未構成。

## 3. 第二の例外対象に残る情報

`RHom(C0,C1)=[R³→R]`（次数0,1）であり、微分の三係数は基底の極大イデアルに入る。古典では微分は0。さらに全iで `RHom(C0,Pi)=R³[-1]`、`RHom(C1,Pi)=R[-1]` だが、前者を点の三コピーと同一視していない。

この低優先課題を再開するときの最初の有限計算は、この三係数の一次項と許容Poissonジェット `π1=radial∧v` の関係である。「微分はvでの評価」という式は現在未証明。ある体ファイバーで微分のrankが1なら残差二対象は2-Kronecker圏、従ってDb(P1)になるが、一般楕円枝でrank1になることもまだ証明していない。

点Qだけでambientを復元できるか、それともjetや追加のgluingを記録すべきかが核心となる。点のExt1/2/3が古典の3/3/1を保つとは仮定しない。

## 4. 明示環の例外平面と中央断面

`T=S^(2)`、`Z=k[Ω0,Ω1]`、`τ=σ²`、`B=k〈I(p)_2〉`。σは無限位数の平行移動。双有理性は `dim B1=9>dim(T2/B2)=4` から得る。任意のa∈T1について非零b∈B1をab∈B2となるように選べるので、`a=(ab)b^(-1)`。BとTはNoether整域であり、斉次商環および次数0の除法環が一致する。

`M_l=T_{≤l}B` とすると、`T/M_l=⊕_{n>l}Z(-n)^(n-l)`。先に曲線商の像と各中央商のRSS Hilbert関数を計算し、それから自由性と飽和を得るため、飽和の循環仮定はない。任意の中央イデアルaについて `M_l∩aT=aM_l`。Bは全中央quadricの一点爆発の逆像の交叉にも一致する。

`P=(M1/B)(1)` はcyclic右B加群、Hilbert `1/(1-t)^3`、Z加群として `⊕_{n≥0}Z(-n)`。各 `P/ΩP` はRSSの例外直線、`P/Z_+P` はτpの右点加群である。`P=B/J` と書いたとき、Jは**cyclic生成元の消去右イデアル**であり二側ではない。加群全体のannihilator（常に二側）と混同しない。

既存のSklyanin trait上でM_lの特殊像は `H0(I_p^{max(n-l,0)}(2n))`。余次元が一般ファイバーと同じ二項係数になるので、M_lとその余核は次数ごとに自由で、任意基底変換と可換する。従ってPも平坦。特殊P_mは点のm次先頭jetであり、古典Bの作用と合わせてqgr P=O_Eとなる。

この意味の「例外平面」は一側加群であり、閉部分空間としてのncP2や、自己Extが消える導来例外対象をまだ意味しない。PとP(1)は古典C0,C1を持つため、抽象的縮約との比較に使う候補である。

## 5. 通常Reesの障害と適切な次の構成

右点イデアルI(p)の通常冪は使えない。Sの中央対で割ると、B2の像は `H0(L4(-p-σ^-2p))`（次元14）。しかし `(I(p)^2)_4` は `I1 I3` の像 `H0(L4(-p-σ^-1p))` も含み、和は次元15となる。また `S I(p)⊄I(p)` なので、次数0をSとする通常のRees乗法は閉じない。

曲線商における正しい消滅因子は `p+τ^-1p+…+τ^{-(n-1)}p`。そのshift軌道を使い、正のZ²代数を

`C_(i,j),(m,n)=T_(m−i) B(τ^m p)_(n−j)` （i≤m, j≤n）

で明示した。点空間の交換 `B(q)_b T_c=T_c B(τ^c q)_b` から積と二方向生成を証明する。水平行はT、垂直i=0はB。trait上の全cornerは有限自由、特殊化は `H0(I_p^b(2a+2b))`、二偏極は2Hと2H−Eである。

各representableのt進付随次数は、19生成の可換二重次数Rees環に対応する古典representableの中央多項式拡大となる。部分加群の有限leading generatorsを持ち上げ、各有限Λ-cornerでKrull交叉を使えば、有限周期性を仮定せず左右局所Noether性を証明できる。従ってtraitとその特殊・一般ファイバーでQGrを定義でき、Presottoのrestriction/inductionの証明によりcofinalなΔ(n)=(n,n)とのQGr同値を得る。対角の可換偏極は4H−E。任意の複素Sklyaninパラメータ全体に一様なNoether性を主張していない。

ただし垂直Bはproduct orderでcofinalでない。通常の垂直制限は非torsion representable e_(1,0)Cを零にするので、これを同値に使うことはできない。既存のqgr Bとの比較にはsaturationまたはample対象を使う別の関手が必要である。B⊂Tという包含だけでもblow-down方向のcoherent押し出し関手は得られない。可換の場合、この包含が直接与えるのは逆向きの有理写像P3⇢Bl_p P3である。

一般楕円鉛筆の例外平面の障害も具体的である。`π1=radial∧c`、爆発chart `(x,y,z)=(t,tu,tv)` では、E上で `{t,u}=c_y−u c_x`、`{t,v}=c_z−v c_x`。従ってEがPoisson因子であることとc=0は同値。滑らかな(2,2)基底曲線上の点ではc≠0である。平坦な二側イデアルと平坦商があれば特殊イデアルがPoissonになるため矛盾する。一側の平坦Pの存在とは矛盾しない。

## 6. 一次文献と適用範囲

- Orlov, *Projective bundles, monoidal transformations, and derived categories of coherent sheaves*, Izv. Math.41(1)(1993),133–141, Theorem4.3, [原文](https://homepage.mi-ras.ru/~orlov/papers/1992_Izv_Math.pdf)。古典点爆発のSOD。非可換への延長は本稿の有限mutationによる。
- Rogalski, *Well-closed subschemes of noncommutative schemes*, TAC34(14)(2019),375–404, Theorem6.6(1), [原文](https://tac.mta.ca/tac/volumes/34/14/34-14.pdf)。局所Noether Grothendieck圏のtiny simple、End有限、Ext1有限が仮定。一般高次元blow-upの完成定理ではなく、ideal functorを得る段階。
- Rogalski–Sierra–Stafford, *Noncommutative blowups of elliptic algebras*, ART18(2)(2015),491–529, [arXiv:1308.2216v2](https://arxiv.org/abs/1308.2216)。Prop5.2(1)、Thm5.3(6)でM_lの中央断面のHilbert関数、Prop7.13(1),(2)、Remark7.14で例外直線を確認。μ=8、deg(p)=1で次数1生成の仮定を満たす。
- Van den Bergh, *Blowing up non-commutative smooth surfaces*, Mem.AMS154(734)(2001), [arXiv:math/9809116](https://arxiv.org/abs/math/9809116)。§5.1は可換Cohen–Macaulay曲線がCartier因子として入る局所曲面型の設定。4D Sklyaninの楕円曲線は余次元2なので直接適用しない。
- Presotto, *Z²-algebras as noncommutative blow-ups*, [arXiv:1701.00413v2](https://arxiv.org/abs/1701.00413v2) (2017), Thm3.5、§§4–7。一般diagonal同値では局所Noether性と二方向生成を仮定し、一般定理の証明は有限自由Λ-cornerでも有効で、本稿の正のZ²模型とcofinal対角へ適用する。一方、具体的blow-upの例はAS3の曲面間変換であり、垂直Bとの同定を供給する定理ではない。刊行情報は未確認のためarXivで引用。
- Belmans–Presotto, *Construction of noncommutative surfaces with exceptional collections of length4*, [arXiv:1705.06943v2](https://arxiv.org/abs/1705.06943v2), Theorem30。smooth commutative base上のlocally free order、有限global dimension、中心がramificationを避け、中心への制限がmatrix algebraという仮定でOrlov公式を与える。無限位数Sklyaninにはこのorder仮定を確認しておらず、入力にしない。

主命題の証明は本文に統合し、別担当でも点検した。`surface_pair.py`は六項Euler行列、四窓のstrong性、rank56、残差Extの3/1を正確に計算する。gluingの一次係数、一般の標準blow-up同定、形式証明器、包括的な優先権確認は未実施。
