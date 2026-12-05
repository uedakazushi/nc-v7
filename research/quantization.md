# V7 の代数的量子化

2026-12-06 / v0.7

正本の証明は `papers/sections/quantization.tex`。固定生成列、最小箙、AS の定義と解消は `papers/sections/as-algebra.tex`（統合時の節名 `sec:as-algebra`）を参照する。このノートは仮定・文献の適用範囲と、明示族に関する追加情報を記す。

全枝を同時に扱う有限結合積切片と Poisson スキームとの共通 étale 近傍は `papers/sections/algebraic-base.tex` を参照する。そこでは11の**代数的**既約成分を持つ局所基底上の AS 族まで構成している。切片の完成環を同定する主張と、Poisson スキームの全域との代数的同型は区別する。

曲面を保つ対の形式量子化・有限代数化、および正規二項式による実際の代数的閉埋め込みは `research/surfaces.md` を入口とする。skew Cox 全非零パラメータでの AS4 と、特殊な正規因子族での noetherian qgr・双対化両側加群・逆 Serre 平方根は `papers/sections/normal-divisor.tex` で直接証明する。

## 1. 現在の到達点

- **原稿内で証明済み：形式 hull。** V7 の polyvector は全て高次コホモロジーが消える。大域形式性と tilting Morita 同値により、有限窓の結合代数変形関手の miniversal hull は、36変数・31個の Jacobi 二次式の原点での完備化である。被約形式基底は11枝を持つ。これは同型類の変形関手と hull の主張であり、通常の変形亜群を内部自己同型を捨てた群作用亜群と同一視しない。
- **原稿内で証明済み：全 Poisson テンソルの局所代数的存在。** 任意の π は、滑らかな点付き代数曲線の局所 DVR 上の有限自由 directed algebra の一次類となる。完成された形式積をそのまま代数化する主張ではない。Artin 近似は任意に指定した有限ジェットを保存する。
- **原稿内で証明済み：全 helix の同時保持。** 有限窓の六冪等元と自由 corner を保つ任意の局所環上の変形は相対的に smooth/proper。相対 Serre の反復の Hom は各々 perfect で、閉ファイバーでの集中性から局所 Nakayama により全て次数0の有限自由加群になる。無限個の開集合の共通部分を Zariski 開とする議論は用いない。
- **原稿内で証明済み：AS4 の存在。** 標準 Serre 延長の一般ファイバーは、重み付き生成子を許す連結 Z 代数として AS 正則、次元4、指数6であり、古典 Hilbert 関数を保つ。左右局所Noether性とgraded coherenceは `noetherian-central-extension.tex` の局所graded補題から従う。各 simple 対の相対 Ext は添字区間内の有限 bar 複体で計算でき、第二型の次数純粋性により全 Betti 形も保持される。
- **原稿内で証明済み＋明示式を厳密計算済み：S_p 全体の大域 Ore AS 族。** div Q=0 の15次元アフィン空間全体上で `[w,xi]=eQi` を課す一つの PBW 族を構成した。全ての点の剰余体ファイバーが AS4・指数6であり、古典第二型の全 Hilbert 関数と Betti 形を保つ。局所基底だけの主張ではない。原点から tQ に沿う一次類は π=Q∧R に一致する。
- **原稿内で証明済み：明示 Cox Z 代数自体の AS 性。** 局所基底上で古典第二型の有限射影分解を syzygy の斉次生成元ごとに持ち上げる。degreewise Nakayama により各射の全射性と最終核の消滅を示し、正次数の微分と双対複体により全残留体ファイバーで AS4 と Betti 形を得る。標準 Serre 延長との同型は使わない。
- **明示構成＋厳密計算済み：L1111^tr の一般元。** 五変数 skew Cox 環の対角型括弧を商トーラスへ降ろす。10パラメータから3パラメータへの写像は全射で、Aut(V7) による移動でこの成分の一般元を得る。

新規性・優先権の包括的確認は未了。一般存在論は既存の形式性、近似、helix の定理を組み合わせたものであり、新しい一般的な変形量子化定理を独立に主張しているわけではない。全11成分の表示を直接一つの PBW 公式にしたものでもない。

## 2. 固定した規約

射影空間からの引戻しを h、P2 への射影からの引戻しを f とし、例外因子は e=h−f、反標準因子は −K=2h+2f。

第二型の窓は

`(O, O(f), O(2f), O(h+f), O(h+2f), O(h+3f))`。

幾何的には D_{3m+r}=m(h+f)+rf、r=0,1,2。古典族は3周期で、Serre から保証される一般変形の周期は6。

前向き行列規約 Λ_ij=Hom(L_i,L_j) と積 fg=g∘f により、Λ=End(T)^op。幾何との同値には左 Λ 加群 Λe_i を用いる。AS 節の行射影は右加群であり、この二つを混同しない。

Hochschild の反対写像は n-cochain f に対して

`f(a1,...,an) -> (-1)^((n-1)(n-2)/2) f(an,...,a1)`。

これは dg Lie 同型であり、二項積を反対積に移す。HKR の n-vector には (−1)^(n−1) を掛ける。Van den Bergh 2007 の被覆圏 u と Lowen–Van den Bergh 2005 の被覆圏 b は添字が反対なので、この写像を比較に挿入する必要がある。幾何的 HKR/Morita 同型 κ_T を先に固定し、必要なら polyvector の次数 r に (−1)^r を掛ける dg Lie 自己同型、または t↦−t で一次類を正規化する。B∞ 構造を反対写像が文字通り保存するとの主張は不要であり、ここでは dg Lie 構造で十分である。

## 3. 文献の入力と正確な参照箇所

### Polyvector の消滅

Osamu Fujino, *Multiplication maps and vanishing theorems for toric varieties*, Math. Z.257(3) (2007),631–641, DOI [10.1007/s00209-007-0140-5](https://doi.org/10.1007/s00209-007-0140-5)。[著者PDF](https://www.math.kyoto-u.ac.jp/~fujino/multiplication.pdf) の **Corollary 1.3** を確認した。

滑らかな X で Λ^p T_X=Ω_X^{3−p}⊗O(−K_X)、−K_X が ample なので p=0,...,3 全てに適用できる。p=0 も Ω³(−K)=O なので別扱いは不要。

### 大域形式性と Hochschild 比較

Michel Van den Bergh, *On global deformation quantization in the algebraic case*, J. Algebra315(1)(2007),326–395, DOI [10.1016/j.jalgebra.2007.02.012](https://doi.org/10.1016/j.jalgebra.2007.02.012), [arXiv:math/0603200](https://arxiv.org/abs/math/0603200), [著者PDF](https://cantate.be/site/algebraic_quantization.pdf)。確認箇所は **Theorem 1.1**, **Theorem 3.1**, **equations (1.3), (1.7), (1.8)**。Theorem 1.1 は sheaves of dg Lie algebras のホモトピー圏で polyvectors と polydifferential operators を比較し、Theorem 3.1 は導来大域切断をアフィン被覆圏の Hochschild 複体と比較する。

Wendy Lowen and Michel Van den Bergh, *Hochschild cohomology of abelian categories and ringed spaces*, Adv. Math.198(1)(2005),172–221, DOI [10.1016/j.aim.2004.11.010](https://doi.org/10.1016/j.aim.2004.11.010), [arXiv:math/0405227](https://arxiv.org/abs/math/0405227), [著者PDF](https://cantate.be/site/hochschild_ab.pdf)。**Proposition 7.2.1**, **Corollary 7.7.3**, **Theorem 6.1** が順に、被覆圏、presheaf module category、coh(X)、Db_dg coh(X) を比較する。§4.4 直前の Convention により、これらの同型は Ho(B∞) におけるもの。X smooth なので Db coh(X)=Perf(X)。被覆圏の opposite 規約は上記のとおり処理する。

Bernhard Keller, *Derived invariance of higher structures on the Hochschild complex*, 2003 manuscript, revised May16,2018, [著者PDF](https://webusers.imj-prg.fr/~bernhard.keller/publ/dih.pdf)。**Theorem in §3.2** と dg category 版 **Theorem in §4.6** を確認した。tilting 同値は Hochschild 複体を B∞ レベルで保存する。単に HH² のベクトル空間同型だけを使って形式量子化を主張しているのではない。

### 代数的近似

Michael F. Artin, *Algebraic approximation of structures over complete local rings*, Publ. Math. IHÉS36(1969),23–58, DOI [10.1007/BF02684596](https://doi.org/10.1007/BF02684596), [原典](https://www.numdam.org/item/PMIHES_1969__36__23_0/)。**Theorem (1.10)**、本文p26を確認した。k[t]_(t) の henselization、有限 polynomial system、形式解、および任意 c に対する mod m^c 近似が今回の適用範囲である。有限個の係数と等式は一つの étale pointed curve に降下する。

### AS 正則性

Shinnosuke Okawa and Kazushi Ueda, *AS-regular algebras from acyclic spherical helices*, [arXiv:2007.07620v1](https://arxiv.org/abs/2007.07620), [PDF](https://arxiv.org/pdf/2007.07620)。**equations (18), (23)–(25)**、**Definition 4 の後の段落**、および dg quotient の **Proposition 2** を確認した。

acyclic exceptional helix から AS-Gorenstein と有限大域次元を得る部分には、spherical collection が別途存在するとの仮定は不要。X の次元は同論文の d+1=3 であり、非零 Ext の次数 d+2 は4。最後の最小射影解消の項を双対化すると、simple の射影次元は4になる。connected Z algebra の AS 定義は AS 節に固定する。

Manuel L. Reyes and Daniel Rogalski, *Graded twisted Calabi–Yau algebras are generalized Artin–Schelter regular*, Nagoya Math. J.245(2022),100–153, DOI [10.1017/nmj.2020.32](https://doi.org/10.1017/nmj.2020.32), [arXiv:1807.10249v2](https://arxiv.org/abs/1807.10249)。**Proposition 3.13(2)** は次数零部分が有限次元で、加群が次数下に有界な場合の graded perfect 性の体拡大からの降下を与える。**Proposition 3.18(2),(3)** は単純加群の射影次元から左右の次数付き・次数なし大域次元を同定し、(3) には半単純商の separability を仮定する。今回の商は F^6 なので仮定を満たす。一次PDFの該当命題を確認した。

## 4. 局所環が必要な理由

有限窓は S=R^6 と狭義三角部分 J に分かれる。J の S 上6重テンソルは零なので、正規化相対 bar resolution は長さ5以下で終わる。各項は有限生成射影両側加群。これにより homological smoothness/properness と相対 Serre 核の perfect 性が得られる。

D=Hom_R(Λ_R,R) とその片側双対 D^∨ の随伴単位・余単位の cone は R-perfect。閉ファイバーでは Serre 同値により零なので、derived Nakayama で零。Serre の逆と基底変換が確立する。

任意の局所環上の有界有限自由複体は、微分の単元を取り除いて最小化できる。剰余体で次数0に集中するなら、最小複体は次数0以外の項を持たない。この補題を全ての helix Hom に個別に適用できるため、無限個の消滅条件を有限個に置き換える必要はない。

これを有限型曲線の全点の主張へ拡張する際には注意が必要である。各 Hom の条件は開であるが、無限交叉が Zariski 開とは限らない。C 上では可算個の悪点を除く very general fibre を選ぶことはできる。S_p の明示 Ore 族については、以下のスケーリング同型により別途15次元基底全体の全ファイバーで AS 性を証明している。

## 5. 明示 Cox 族と残る同定

量子化節の Cox 変数は (x1,x2,x3,e,w)、AS 節では (x0,x1,x2,v,u)。各変数の次数を対応させた単なる改名である。

### S_p

`C[t,x1,x2,x3,e][w;tD]`, `D(xi)=eQi(x)`, `D(e)=0`。

Qi は任意の斉次二次式で、順序基底 x^ν e^s w^r が残る。y_i=e x_i では `[w,yi]=tQi(y)`。w=1 の射影チャートでは `{zi,zj}=zjQi−ziQj`、従って π=Q∧R、α=i_R i_Q Ω。Q を Q−(div Q)R/4 に置き換えれば divergence-free の15次元代表に正規化できる。Q の係数を同時にパラメータにしても Ore 拡大の平坦性は同じである。原稿 Corollary `cor:global-center-as-family` は、この15次元アフィン基底の全剰余体ファイバーが AS4・指数6・同じ Betti 形を持つことを示す。

全ファイバーへの移行は次の通り。任意の点の剰余体 F とその Q に対し、F[t]_(t) 上の族 `[w,xi]=t eQi` に局所 AS 保持補題を適用する。F(t) 上で W=w/t と置けば `[W,xi]=eQi` となるので、一般ファイバーは B_Q⊗F F(t) と同型。六周期を束ねた代数の次数零部分は有限次元の上三角有限窓 Λ_Q で、その半単純商は F^6 であり、graded perfect 性を Reyes–Rogalski Proposition 3.13(2) で降下できる。各 Betti 数は graded Tor の体拡大との可換性、AS-Gorenstein 条件は有限射影分解からの Ext の体拡大との可換性と忠実平坦性で降下する。従って基底の局所化や very general point の選択はこの Ore 族には不要である。原点の可換ファイバーと、各直線 tQ の一次 Poisson 類も同時に指定されている。

### L1111^tr

五変数の任意の交代係数行列 C に対し `zi zj=(1+t cij) zj zi`。全交換係数を可逆にした有限型基底上の skew polynomial algebra。商トーラス座標 `(x2/x1,x3/x1,w/(e x1))` の指数行列 U により、括弧は U C U^t。写像の階数は3、核は7。c23,c25,c35 が右逆を与える。

この skew Cox 族では局所 AS 保持だけでなく、全非零交換係数において直接 AS4 を証明できる。古典的極小射影分解を Cox の細格子次数で斉次に取り、cocycle twist で移す。細次数を忘れる直和は完全であり、有限射影項からの Hom も細次数の直和へ分解できるので、Ext と Betti 数を保つ。通常の qgr 圏が可換の場合と同値になるという主張ではない。

### 無限代数の二種類

Picard 次数から直接作る三周期 PBW Z 代数 B と、その六頂点窓から相対 Serre で作る六周期 AS Z 代数 A は区別する。同じ特殊ファイバーと有限窓を持つだけでは、B≅A は従わない。両方の AS 性は確立している。A には Serre/acyclic helix の定理を適用し、B には原稿 Lemma `lem:cox-as-lifting` の有限分解持ち上げを直接適用する。ただし B≅A の同定は依然別問題である。具体的 Cox 商における双対化・Nakayama 自己同型を調べればこの比較ができる可能性がある。

## 6. 再現計算と次の課題

`python scripts/quantization.py` を実行し、全 assertion の成功を確認した。必要なのは Python3 と SymPy。検査対象は次の有限な恒等式である。

- Cox 次数部分の単項式数と有限窓の次元、−K の31切断。
- 任意の18係数 Q に対する Jacobi 恒等式、π=Q∧R の射影符号。
- Q→Q∧R の階数15と kernel=ℓR、divergence-free 正規化。
- Ore 導分の斉次性に使う Q(ex)=e²Q(x)、混合三文字の Leibniz overlap。
- トーラス quotient bracket の階数3・核次元7・明示右逆。
- skew Cox 関係の10個の三文字 overlap。

この計算は Artin 近似・形式性・相対 Serre・AS 定理の形式証明ではない。それらの証明と原典の適用条件は原稿にある。

## 7. 局所Noether性と中央拡大

`noetherian-central-extension.tex` に、Noether局所R上の次数付き代数Aについて、各A_dが有限flatかつA_kが左右NoetherならAも左右Noetherとなる補題を証明した。gr_m A=gr_m R⊗A_kの有限生成イデアルを持ち上げ、固定内部次数の有限R加群にKrull交叉を使う。完備性は不要である。

6周期helixのmatrix orbit C=⊕Hom(T,S_Λ^-n T[3n])の古典還元は、反標準section ring上の有限central moduleなのでNoether。各次数の有限自由性から、全Jacobi局所基底・11枝のCとZ-algebraが左右局所Noether/graded coherentとなる。無限冪等元の総和環を通常のunital Noether環と呼ぶものではなく、各representable moduleの条件である。単一のglobal Zariski openへの一様延長は主張しない。

8枝ではK²=Serre[-3]、cotwist=Serre_Γ^-1、κK=Kκの一つのchain homotopyを有限Artin方程式へ加える。V=O(h+2s)の有限加群も加えると、B_n=Hom(V,T^nV)、D_n=Hom(Γe4,U^nΓe4)に対して中央exact sequence 0→B(-1)→B→D→0を得る。Vの古典6corner次元は(52,34,20,19,10,4)、計139。LV=Γe4を使い、曲面の構造層を頂点0と取り違えない。

`ordinary-tails.tex` では有限図式を高次数で厳密化して通常のDb(qgr)と導来tails商を同定した。C_Θは導来tensor algebraの次数零模型であり、有限対角分解とNoether性から、全11枝の各体ファイバーでOUのgraded-perfect商を通常のDb(qgr)へ接続できる。Serre=(-1)[3]、heartのhd=3。特異な全基底上の絶対Db=Perfは主張しない。

8枝ではG6⊕Vのorbitの二つのcornerを、古典の固定次数のevaluationとdegreewise Nakayamaで比較する。mixed Homの低次数には高次成分があるが、H0と同居しないため通常のorbitの各次数は自由で基底変換と可換。G6⊕Vをstrongと仮定しない。両側cornerの有限生成性とtorsionへのTor1を確認し、qgr B=qgr C_T、C_T^(2)=C_Θから六周期ASのheartと一致する。R8は正則なので基底全体でDb(qgr B)=PerfΛ_R、体ファイバーのSerre=(-2)[3]・hd=3。

曲面もΓの最後のcornerからDb(qgr D)=PerfΓ_R、Serre=(-1)[2]・hd=2。LT=ULのmateによる切断加群の比較がB作用と両立し、Fは中央商の完全な押し出しの導来関手である。ideal B(-1)の平方がR-linear相対Serre[-3]となる。forward積では左qgrを使い、VdBの通常の右環との比較はD=R_ell^op。B自体をAS正則と呼ばない。

## 8. 点を伴う射影三次元空間への縮約

`categorical-blowdown.tex` は全11局所枝の有限mutationから `<C0,C1,𝒫>` を作る。四項部分圏の端同型代数はrank56、その自身の逆Serreで延ばす4周期helixはAS4・指数4・二項係数型Hilbert関数を持つ。有限操作なので追加のArtin代数化や一般のSOD変形定理は不要。古典で `P_i=O(2f+ih)`、`C_a=j_*O_E(a)` となる。

`Q=Serre_𝒫 J^L(C1[-1])` は全iで `RHom(P_i,Q)=R` の平坦な左点データを与え、各体でcoherentかつvery well-closedな閉点となる。`RHom(C1[-1],P_i)` は反対側の右点加群なので区別する。残差Homは `[R³→R]`、微分とPoisson一次ジェットとの同定は未計算。詳細と原典は [point-blowup.md](point-blowup.md)。

残る核心は、この点と二例外対象のgluingによる標準blow-upの再構成、明示Sklyanin環との同定、および明示環のcanonical twistである。全ASモジュライの同型分類も残る。本文と計算の照合は外部査読や形式証明器による確認とは区別する。
