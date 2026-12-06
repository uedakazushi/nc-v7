# 研究方針

2026-12-06 / v0.8

## 1. 研究固有の目標と採用する模型

`V7 = Bl_p P3` の Poisson 構造と、直線束の very strong collection に付随する AS 正則 Z 代数の代数的変形を研究する。Poisson 側と非可換側を `uedakazushi/nc-v7` の main で一元管理し、主原稿は `papers/nc-v7.tex` とする。

h を P3 の超平面の引き戻し、f を P2 への射影の超平面とする。採用する列は **第二型 `(O,O(f),O(2f),O(h+f),O(h+2f),O(h+3f))`**。全 Hom 空間は第一型より大きいが、極小矢印・関係式が少なく、単純加群の Betti 形を局所変形で固定できるため、生成元・関係式による分類に適する。

AS 正則性は、添字差一の生成を要求しない、連結・局所有限な正の Z 代数について、次元4・Gorenstein 添字移動6・多項式増大を意味する。一般の変形では逆 Serre による6周期を用いる。固定半反標準曲面の8次元鉛筆枝では、球面関手の twist による3段移動とその平方を代数化できる。

現在は **滑らかな半反標準 del Pezzo 曲面を含む変形** を優先する。`s=h+f` に対する滑らかな `S∈|s|` は次数7の曲面であり、その全 Poisson 構造を二次曲面鉛筆から延長できる。これにより曲面の変形、三様体の成分、正規元、Serre の平方根を同じ問題で比較できる。全十一枝の存在と二型の比較は保持し、一般 AS 代数の全分類とは区別する。具体的な入口は `research/surfaces.md`。

最優先は大川–植田『Marked Artin–Schelter surfaces of del Pezzo types』(arXiv:2508.04986v1) の次数7の marked AS surface と、非可換 V7 の半反標準 Cartier 因子との比較である。既存の11枝・第二型AS・八変数半反標準対・楕円曲面認識を入力とし、固定箙型、標識、曲面の通常のqgr、楕円データ、包含関手を区別して比較する。非可換爆発は可換の場合と平行な Orlov 型SODの存在で当面の達成基準を満たす。四項部分圏の14641型AS正則Z代数としての精密な認識（既存の四周期AS4・Hilbert/Betti形の証明は保持）、一周期化、点のjet/gluing、ideal functor、Rees/Z²模型、標準blow-upとの同定は将来の低優先課題とし、曲面比較・公表の前提にしない。

## 2. 主要到達点と確実性

| 主張 | 状態と証明の所在 |
| --- | --- |
| Poisson スキームの36変数・31二次式、被約空間の11成分 | 原稿に座標・Jordan 型・閉有理形式による証明。成分のアフィン次元は17,15,15,14,13,13,12,12,12,12,11。六本の正確な計算を収録 |
| 中心固定 S_p の一般重複度4 | 完備局所環 `C[[t1,…,t15,c1,c2,c3]]/(c1,c2,c3)^2` を原稿で証明。他の十成分には滑らかな点を明示 |
| full very strong 直線束列の分類 | `exceptional-collections.tex`。共通 tensor のみで15列、回転までで6・6・3の3軌道、隣接相互直交交換も許して2型。一般 mutation による分類ではない |
| 第二型の選択と AS 表示 | `as-algebra.tex`。6頂点当たり18矢印・24関係、全3種類の単純分解。第一型は21・30。AS4は acyclic helix から証明 |
| 形式変形の hull | `quantization.tex`。全 polyvector の高次消滅、形式性、Hochschild 比較から Jacobi 錐の原点完成環と同定。11形式枝と S_p の非被約構造を保持 |
| 全 Poisson 一次類の局所代数的 AS 族 | 同節。Artin 近似で滑らかな点付き曲線の局所環上に構成し、一般ファイバーの AS4・Hilbert 関数・第二型の全 Betti 数を保持 |
| 全枝を載せる有限方程式の代数的局所族 | `algebraic-base.tex`。結合積の8268変数・13698二次式から gauge 接方向1504を除く切片を構成。全残留体ファイバーで AS4 と Betti 形を保持。切片の完成環は Jacobi 錐の完成環。共通 étale 近傍の局所環では11の代数的既約成分を持つ |
| 明示的な二成分の族 | `quantization.tex`。S_p 全体には15次元アフィン空間上の大域 Ore AS 族を構成し、全剰余体ファイバーの AS4 と Betti 形を証明。L1111^tr 一般元には skew Cox 表示を与える。skew Cox の全非零パラメータでの AS4 は `normal-divisor.tex` で細格子 twist により証明。半古典式・PBW・有限窓は正確な計算でも確認 |
| 滑らかな半反標準曲面を保つ Poisson 構造 | `poisson-surfaces.tex`。固定 S で11変数・8双線形式、被約成分は8次元の鉛筆型と6次元の対数型。交叉は5次元。直線上に支えを持つ非零平方零 nilradical も決定。全曲面 Poisson を R22,p から延長でき、楕円零因子の場合は延長が一意。滑らかな因子を持つテンソルは R22,p と L112^tr の合併に入り、非零 S_p には存在しない |
| Poisson 加群としての半反標準条件 | 同節末。`I_S²≅ω_X` が自然な Poisson 加群構造を保つ条件は、スキームとして正確に8次元の滑らかな鉛筆枝を選ぶ。`formal-half-anticanonical.tex` の Spencer 構成で canonical 半古典極限を同定し、普遍鉛筆の自己同型剛性により形式的十分性も証明。全8方向へ特殊化できる |
| 因子を保つ形式量子化と有限対の代数化 | `surface-quantization.tex`。形式的な二側 Cartier ideal と商の閉埋め込みを構成。曲面の五項 very strong 列（端同型代数23次元）と406次元の混合 bimodule で552次元の有限三角代数へ符号化。固定Sの全Jacobiスキームのétale局所基底上へ代数化し、AS4/AS3の対を得る。8次元鉛筆への制限は曲面側の形式miniversal族。全固定Sスキームでは有限perfect関手までの結論であり、8枝については中央環とtailsの比較により実際のcoherent閉埋め込みを別に証明する |
| 曲面の明示的8変数miniversal族 | `gamma-eight.tex`。9矢印・4関係、全A8上自由階数23、大域次元2。Artin基底上の有理gauge正規化と接空間の独立性でminiversal性を証明。16次元二次曲面ブロックと点加群の21次元一頂点拡大に導来同値 |
| 楕円曲線とPic0による表示 | `elliptic-geometry.tex`。有限窓の点表現を反標準行列式で表し、係数写像のétale性とKS写像の符号を計算。滑らかなE上の五直線束でΓを再構成し、M≠OとM=O(q−p0)を証明。無限AS代数の全点加群の分類は主張しない |
| 楕円曲面の実現と五項 very strong 列 | `elliptic-blowup-comparison.tex`。admissible quadruple `(E,AM,B,A)` の一点爆発とΓ23を同定。有限star quiverの消滅で反標準収縮の導来核を消し、qgrのcoherent sheafによる列を得る。正規自己同型は `τ=t_m`、爆発点はp0。Serreは曲線の境界写像から `(-1)[2]`。無限位数の場合の環の追加性質にはRSSの仮定を明記 |
| 球面対と三段移動 | `spherical-algebraization.tex`。全固定S局所族で球面性、8次元枝で `K²=S_Λ[-3]`。有限chain homotopyをArtin系へ加えて代数化し、`T=K^-1` による三段移動を回復。曲面側のcotwistも逆Serreに同定 |
| 全局所AS族のNoether性と通常の三次元tails | `noetherian-central-extension.tex` と `ordinary-tails.tex`。全11枝の左右局所Noether・graded coherenceを証明。各体ファイバーで通常のDb(qgr)をPerfΛと同定し、ホモロジー次元3、六段移動に対するSerre `(-1)[3]` を得る。特異な全基底の絶対Db=Perfは主張しない |
| 八変数の実際の半反標準対 | 同二節。中央拡大 `B/gB=D` のqgrを第二型helixのheartと同定し、有限球面関手を完全なCartier押し出しへ一致させる。各体ファイバーの次元は3/2、Serreは `(-2)[3]` / `(-1)[2]`。正則局所基底全体ではR-linear相対Serre。Bは9生成元50二次関係、Dは8生成元42二次関係。通常のB自体のAS正則性は主張しない |
| 明示Sklyanin–V7平坦族 | `central-pencil-saturation.tex`。点で消える二次式からB⊂S^(2)を構成。`S^(2)/B=⊕_{n≥1}k[Ω0,Ω1](-n)^n` により全中央商をRSSの一点爆発環と同定。9生成元50二次関係、Hilbert `(1+5t+t²)/(1-t)^4`、strongly noetherian。DVR族は可換V7と滑らかなdp7の対へ平坦特殊化し、半古典極限はR22,p。一般商はRSSの意味でsmoothな次数7の楕円型曲面。抽象Bとの同定、明示側の厳密なhd=3/2とSerre同定は残る |
| 非可換P3と点への圏論的縮約 | `categorical-blowdown.tex`。全11局所枝で有限mutationにより `<C0,C1,𝒫>` を構成。四窓はrank56・12矢印12二次関係、4周期AS4、binomial HilbertとKoszul形。左点対象 `Q=S_𝒫 J^L(C1[-1])` は古典Opへ特殊化し、各体ファイバーでcoherentかつvery well-closed。一般のSOD変形定理や一周期化は仮定しない。残差のR³→Rと点のjet/gluingの同定は未完 |
| 明示環の双有理性・例外平面・二側障害 | `point-blowup.tex`。`dim B1=9>dim T2/B2=4` により分数環を同定。全中央quadricのblow-upの逆像の交叉がB。`T/M_l=⊕_{n>l}Z(-n)^(n-l)` を証明し、cyclic右加群PのHilbert、全例外直線断面、trait平坦性と古典OEへの特殊化を得る。生成元の右イデアルは二側でない。一般楕円鉛筆の例外平面の二側量子化は一次Poisson障害で排除 |
| 軌道を保持する正のZ² Rees模型 | 同節。corner `T_(m−i) B(τ^m p)_(n−j)` を明示し、二方向生成とtrait上の各cornerの自由性を証明。cornerごとのKrull交叉から左右局所Noether性を得て、cofinal対角とのQGr同値を証明。対角の可換偏極は4H−E。垂直Bはcofinalでなく、直接の制限は非torsion representableを殺すため、既存Bのtailsとの比較は別途必要 |
| 実際の非可換 del Pezzo 因子と逆 Serre の平方根 | `normal-divisor.tex`。正規二項式の6次元パラメータトーラス上で平坦商と `qgr D→qgr A_II` の Cartier 閉埋め込みを構成。5個の量子平面 chart と双対性から曲面圏のホモロジー次元2、反標準 ampleness、次数7を証明。8生成元・42二次関係。有効曲面パラメータは1個で、半古典像も1次元。`I²≅Ω_B`、`I/I²≅Ω_D` と逆 Serre 平方根は正規化自己同型を含む双加群同型として成立 |
| OU次数7型との比較 | 古典五項helixのQ7を13矢印と計算し、相対bar複体と次数支持の分離で固定Betti型を保つことを本文に記述。曲線上の変異からOUの二次数3・二次数1のデータへの候補変換を明示。族としての標識付きpotential比較・大域的忘却射は未完。今回の新規有限計算1本は実行、全原稿再組版・包括的証明監査は未実施 |
| 検証の範囲 | 主要な証明を別担当でも点検。再現コードは17本。実行・組版の確認済み状態は `research/reproduction.md`。形式証明器、外部査読、包括的な優先権確認は未実施 |

詳細な仮定・原典・計算範囲は `research/reproduction.md` と主題別ノートを参照する。Poisson テンソルの成分、標識付き変形の hull、全 AS 代数の大域モジュライは同じ対象ではない。

## 3. 次の課題と具体的な着手順序

1. **次数7の marked AS surface の比較を最優先。** OU2025 Definition 1.1, 3.1, 5.2, Proposition 5.1, Theorem 6.4 の区別に従う。曲面の五項列の古典 rolled-up quiver Q7 は13矢印で、反対向き矢がないため局所AS3族の固定Betti型が保たれる（本文の命題・`scripts/dp7_ou_type.py`）。8枝で中央商の通常qgrと五周期helixのtails同値を得ているので、AS surface と del Pezzo 型の認識を既存結果から接続する。次は標識付きpotentialの具体的復元、曲面の楕円表示の左右・shift・自己同型規約の精密照合、比較の成立する開領域と境界を決める。
2. **OUの楕円avatarと半反標準包含のモジュライ。** 五線束 `(O,A,B,F,H=ABM)` から、二つの互いに素な例外曲線を縮約する古典的変異に対応する曲線上のcone計算で、OU形式の候補 `L0=F, L1=FM, M1=F/A, M2=F/B` を得る。逆式は明示的。標識・曲線制限・potentialを含む族としての一致と、半反標準対からOUのモジュライへの忘却射の支配性・ファイバー・境界を調べる。8変数hullの同型から大域的な同型や一意延長を結論しない。曲面の滑らかな楕円型から始め、トーリック族・特異楕円境界も検討する。
3. **明示Sklyanin環との比較は曲面側から。** 明示中央商とΓ23の五項列・OUの標識をまず同定し、半反標準包含の情報を比較する。ambient全体のhd=3、canonical双加群のcentral shear、抽象中央環との同定は曲面比較に必要な範囲で進め、点の三次元blow-upの認識を前提としない。RSSのsmoothnessだけでhd=2やuntwistを結論しない。
4. **Poisson・全AS枝の研究は保持。** 非被約方向、成分交叉、小さい表示、大域AS同型分類は上記に次ぐ課題。現行のPoisson分類・全局所AS枝・明示Ore/toric族を削らない。
5. **将来の課題（低優先）。** 四項部分圏の14641型の精密認識・一周期化、残差R³→Rのjet計算、点のideal functor、非cofinalな垂直BとRees模型のQGr比較、標準blow-up同定。Orlov型SODの存在で当面の爆発研究は一区切り。詳細は `research/point-blowup.md` に保持。
6. **公表前監査は並行。** 122頁に蓄積された結果をPoisson分類、半反標準対とOU比較、補助的blow-upに論理的に分けて推敲する。公表単位は数学的まとまりと証明依存に基づき再検討し、未解決のblow-up問題の解決を待たない。OU既知の曲面モジュライ・曲面爆発自体を本研究の新規性とせず、V7内への代数的半反標準包含、延長・復元およびPoissonの具体的分類を中心に先行性を監査する。

## 4. 既知結果と本研究の関係

- P3 の葉層分類 CLN/LPT と点爆発の基礎を背景とするが、V7 の被覆の完全性は直接のジェット・Jordan 解析で証明する。2026年の例外型境界論文を入力にはしない。
- Liu–Yang–Yu の full exceptional line-bundle collection 分類は既知。ここでは very strong 消滅の有限部分と正確な同値関係、AS 代数の比較を取り出す。
- Fujino の toric Bott 消滅、Van den Bergh の大域形式性、Lowen–Van den Bergh と Keller の Hochschild 比較、Artin の近似、Okawa–Ueda の helix/AS と Reyes–Rogalski の大域次元判定を使う。適用箇所は主原稿と `research/quantization.md` に明記する。
- Kashiwara–Schapiraのcanonical DQ双加群、Anno–Logvinenkoの球面kernel、Van den Berghのcubic quadricと曲面爆発、Belmans–Raedscheldersの例外列mutation、Smith–StaffordのSklyanin原式、Rogalski–Sierra–Staffordの一点爆発環を入力とする。具体的な定理番号と適用範囲はIntroductionと`research/surfaces.md`に置く。
- 縮約の古典型にはOrlov Theorem4.3、点のideal functorにはRogalski(2019) Theorem6.6を用いる。局所非可換分解自体は有限mutationで証明する。Presotto(2017)の一般Z²-diagonal比較の証明を有限自由Λ-cornerへ拡張して用いる。既知のAS3曲面間の具体的blow-upを今回のAS4へ直接移したとはしない。
- Okawa–Ueda, *Marked Artin–Schelter surfaces of del Pezzo types*, [arXiv:2508.04986v1](https://arxiv.org/abs/2508.04986v1), Definition 1.1, 3.1, Proposition 5.1, Definition 5.2, Theorem 6.4 を曲面比較の一次資料とする。一般の曲面のAS型・楕円モジュライの双有理記述は既知。半反標準包含・延長・三様体側のデータはこれだけから従わない。
- 新しい一般量子化定理を主張するのではなく、これらの入力を V7 の11成分・非被約構造・指定生成列・代数表示へ具体化する。同じ具体的結論の新規性は未確定。他研究の未公表結果に依存しない。
- 曲面を保つ形式量子化には Calaque–Halbout の Lie algebroid 形式性と actual quantization の十分条件を用いる。正規な toric 商には Rigal–Zadunaisky の半群 twist、Yekutieli–Zhang と de Naeghel–Van den Bergh の射影的双対性を用いる。非可換 del Pezzo 曲面の存在そのものや Sklyanin の二次曲面鉛筆は既知であり、本研究では固定 V7 の成分・対の変形・半反標準包含との関係を扱う。

## 5. 管理段階と再開先

公開 repo [uedakazushi/nc-v7](https://github.com/uedakazushi/nc-v7) の main が正本。入口は本方針、本文は `papers/nc-v7.tex`、計算の入口は `scripts/verify_all.py`。Library 段階の bundle や会話の読取りは再開の前提にしない。PDF・ZIP・キャッシュは Git で追跡しない。旧 Library bundle は保持し、定常的な二重保存はしない。

GitHub 反映と research-hub 更新は別々に確認する。認証付きのローカル git push が利用できない実行環境では、GitHub 接続の tree/commit/ref API により、最新 main を親にした通常の fast-forward commit を保存できる。予期した head を照合して並行変更を保持し、force push は使わない。

## 6. 共通の研究原則・保存許可

以下は研究固有の数学的計画と区別した共通運用である。

1. **入口と管理段階。** research-hubを全体の入口とし、詳細の正本は対象研究の現行資料に置く。Library段階では区切りごとにbundleを保存し、GitHub移行後はmainを正本とする。移行だけを理由に既存Library資料を削除しない。
2. **目標。** 数学的重要性、新規性、理解、応用、正確性、実現可能性を総合し、価値が高くなるよう方針を更新する。重要な変更の理由と、元の目標の解決・未解決部分を現在形で記す。
3. **確実性。** 証明済み、仮定付き、未完成、予想、計算観察を分け、仮定・依存・証明箇所・残る穴を明記する。誤りがあれば依存する原稿・要約・方針・hubも修正する。
4. **先行研究。** 一次資料の適用範囲と本研究の差をIntroductionで具体的に説明する。書誌情報や未確認内容を推測しない。外部PDF・検索結果を大量収録せず、必要な識別子・参照箇所を残す。
5. **論文。** 日本語LuaLaTeXで、必要な証明を備えた現行本文を `papers/nc-v7.tex` に置く。成果を論理順に統合し、版ごとの追記や重複原稿を蓄積しない。独立論文は必要なら別ファイルにし、その役割を明記する。
6. **ノート。** 作業日誌でなく、有効な着想、補題、反例、障害、計算、文献比較を整理する。再取得困難な有用情報を保持し、原稿の証明全文は重複させない。
7. **再開と軽量化。** 会話や旧bundleを前提とせず、現在の方針・ノート・原稿・最小限の再現資産で再開できるようにする。旧版・ログ・キャッシュ・入れ子ZIPは含めず、価値ある数学と必要な証明書は削らない。
8. **保存と再現。** 区切りの保存は承諾不要。主要文書に日付・版を付ける。GitHub段階では15〜30分を目安に通常コミット・main pushを行い、並行変更を保持する。force pushとActions追加・起動は禁止。PDFは原則Git追跡せず、Libraryの定常的二重保存はしない。push失敗時は緊急保存を行う。Library bundleには組版済みPDFを含める。
9. **組版。** research-hubのテンプレートとLuaLaTeX・latexmk・VS Code設定を参照し、改名・移動時は参照と出力先を整合させる。保存前に必要な計算・組版・参照・ZIP整合性を確認し、生成・点検・計算・組版・GitHub反映・Library保存を別々に報告する。
10. **hub。** 対象研究を先に保存し、その事実に基づき到達点、確実性、核心、次の一手、依存、再開先、実際の確認日をhubへ反映する。最新内容と他研究を保持し、詳細todoを重複させない。対象保存とhub更新の成否は別々に確認する。
