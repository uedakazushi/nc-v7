# 再現方法と検証範囲

2026-12-06 / v0.8

## 数学的な範囲

原稿は複素数体上の固定三様体 `Bl_p P3` の Poisson スキーム、直線束の very strong collection、および指定した第二型 AS 正則 Z 代数の変形を扱う。十一成分の被覆は一次ジェットによる場合分け、Jordan 型、極因子の分類による証明であり、計算機で一般のイデアルの既約分解を求めたものではない。

次の有限計算は有理数体と有理関数体上の正確な演算で行う（追加の `dp7_ou_type.py` は整数単項式支持で古典Q7を確認）。浮動小数点近似、乱数、数値的な階数判定は用いない。

| コード | 検証する内容 | 適用範囲の注意 |
| --- | --- | --- |
| `cubic_kernels.py` | A=0 の各三次曲線標準形について発散零接ベクトル場の核と基底 | 滑らかな曲線は代表一例。滑らかな全三次曲線への主張は本文の正則列の議論を使う |
| `verify_semisimple.py` | 半単純型の多項式極大小行列式、全候補値の階数、特殊標準形 | 三角形族の全パラメータ分類は本文の係数ブロックの証明を使う |
| `verify_jordan.py` | 非半単純型の極大小行列式と階数跳躍、例外型の核基底、符号、二次曲面鉛筆の式 | パラメータの正規化、核束の既約性、閉包への帰属は本文の証明を使う |
| `s_center_scheme.py` | 明示的な平面一形式の可積分性、線形化の階数3・9・15、六二次式の行列式512 | エタール座標および完備局所環の同定は本文の幾何学的議論を使う |
| `family_dimensions.py` | 四つの対数族のパラメータ写像の微分階数14・12・12・12 | 族の既約性とパラメータ数の上界と併せ、像の次元を保証する |
| `tangent.py` | 十一族の標本の持ち上げ条件、Jacobi 条件、36変数での接空間次元 | 族の像の次元と被覆を別途証明した上で、十族の成分性と一般被約性を示す |
| `exceptional_collections.py` | 許容差13点から15列を全列挙し、回転3軌道・直交交換後2型を確認 | 全 twist の高次消滅と fullness は本文の射影束・半直交分解の証明を使う |
| `helix_algebra.py` | 両型の矢印・関係数・Betti 表と Hilbert 逆行列を計算。無限末尾は各剰余で記号的に確認 | AS-Gorenstein 性を入力とする計算であり、AS 性そのものは本文で証明 |
| `quantization.py` | 任意二次QのJacobi・射影符号・階数15、torus写像の階数3、PBW overlap、Cox切断数 | 形式性・Artin近似・Serre同値の証明はコードの対象外 |
| `deformation_base.py` | 8268積変数・13698結合律の生成、古典解、相対微分の有理数上の階数1504と線形切片 | 十一枝の既約分解や Gröbner 基底は計算していない。hull/étale比較は本文の証明 |
| `poisson_surfaces.py` | 固定滑らかな半反標準Sに接する11変数、8個のJacobi式、非零v上の3次元核束、ε=bmの非零性・平方零・annihilator、S_p障害 | 成分の既約性・被覆・nilradicalの全体像・Poisson半反標準加群条件は本文の証明と併せる |
| `surface_pair.py` | 曲面5項列の23次元代数、全反標準twistの消滅に使うアフィン不等式、406次元混合Hom、552次元三角代数、次数7 Hilbert多項式、ambient tails比較のmixed Hom例外4件と境界次数、縮約の六項Euler行列と四窓rank56・strong性・残差Extの3/1 | 有限個のtwistだけを試さず全mの不等式を確認。mutationのfullness、相対持上げ、形式性・貼合せ・Artin代数化・AS定理は本文で証明 |
| `normal_divisor.py` | 正規性の飽和整数格子と6トーラス、有効q、半古典像の階数1、canonical characterの平方、全次数Hilbert恒等式、5量子平面chart、8生成元42関係のGröbner証明書、108次元窓 | Čechによる有限ホモロジー次元、Serre双対性、qgr閉埋め込みは本文で証明。108次元の制限窓をtiltingとは主張しない |
| `gamma_miniversal.py` | 全28道、23標準道、114結合積、Hochschild微分の階数36・16、8方向の独立性、有理gauge正規化、点加群 | miniversal性・全ファイバーの大域次元・mutationの証明は本文と併せる |
| `elliptic_determinant.py` | 行列式の8係数、原点Jacobian、古典adjugate、一次括弧の符号、次数4のEuler標数 | moduliのスキーム同定、Pic0と切断代数による再構成は本文の証明 |
| `half_anticanonical.py` | 鉛筆の判別式−16384、放物作用rank12、canonical差の行列 | 自己同型剛性・Spencer貼合せ・平方同型・Artin代数化は本文で証明 |
| `sklyanin_trait.py` | Sklyanin条件、中央式とpoint curveのscaled変換、étale点、特殊pencil判別式、Hilbert級数と9/31/50、六括弧・Casimir・一次ジェット | 中央性・regularityは原典を入力。全次数飽和・平坦性・sigmaの無限位数は本文の証明 |

階数を与える具体的な小行列・標本はコードに保持している。全パラメータについての主張を、有限個の数値代入だけから推論していない。形式証明器による検証および外部査読は行っていない。

## 計算

Python 3.12.16 / SymPy 1.14.0 で確認した。標準的な Python 3 と SymPy があれば動作する。任意の仮想環境に依存を入れ、ルートから実行する。

```sh
python -m pip install -r requirements.txt
python scripts/verify_all.py
```

各コードを単独で実行すると、核基底、階数、小行列式などを確認できる。`verify_all.py` はいずれかの検証が失敗すると非零の終了コードで停止する。実行結果の大量ログは Git で追跡しない。有限切片の全方程式は `python scripts/deformation_base.py --equations` により JSON lines として再生成できる。通常実行では次元・階数・古典解の検証だけを表示する。

## 組版

LuaLaTeX、LuaTeX-ja、日本語フォント、BibTeX、latexmk を含む TeX Live または MacTeX を使う。ルートから次を実行する。

```sh
latexmk
```

主原稿 `papers/nc-v7.tex` を読み、`build/nc-v7.pdf` と同じ場所に SyncTeX を生成する。VS Code の LaTeX Workshop 設定もこの出力先に合わせてある。`papers/sections/` は分割した節であり、単独では組版しない。

この実行環境では TeX の検索データベースと LuaTeX 関連パッケージが不完全だったため、作業領域内で検索パスを補正し、LuaTeX-ja 20250208.0、luaotfload 3.29、HaranoAji フォントなどを補って組版した。これは不完全な環境への対処であり、通常の完全な TeX Live では不要である。外部パッケージ自体は再現資産として重複収録しない。

## 現行の検証状態

v0.8は優先順位変更とOU比較の短い命題・曲線上の変異計算の統合。OU2025の原文Definition 1.1, 5.2, Proposition 5.1, Theorem 6.4を確認。追加 `scripts/dp7_ou_type.py` を整数演算で実行し、13矢印と反対向き矢の不存在を確認。有限範囲の上限・相対bar複体からの型保持は本文の論証を用いる。旧17本は変更せず今回再実行していない。今回の全稿LuaLaTeX組版、追加証明の独立査読、OU標識付きpotentialの全比較は未実施。以下の122頁・17本はv0.7の検証記録であり、v0.8での再検証とは区別する。


2026-12-06。17本を`verify_all.py`から通し実行し、全assertionと終了コード0を確認した後、v0.7で変更した`surface_pair.py`を再実行して成功した。他の16本は変更していない。現行v0.7の本文をLuaLaTeX・BibTeX・latexmkで122頁に組版し、代表9頁（1、92、95、112、114、116、118、119、122頁：表紙、mutation、閉点、例外平面、trait、正のRees模型、二側障害、文献）を画像で確認した。未解決参照・文献、重複ラベル、overfull box、LuaLaTeX/BibTeXの警告はない。218個のラベルと205個の参照、112個の文献引用キーの出現（108引用命令）およびMarkdownのローカルリンクも照合した。

明示Γのgauge最小性、楕円moduli、反標準収縮のboundedness、normal translation、局所Noether補題、中央pencil飽和、explicit trait、曲線からのSerre双対性を別担当でも点検した。通常の導来tails局所化、R-linear OUの適用、有限対角分解、低次数Hom、cornerのTor条件、Cartier関手の作用互換も独立に点検した。コードによる有限証明書、本文の数学的証明、形式証明器および外部査読は区別する。

点爆発の部分では、有限mutationと四窓の相対持上げ、左点対象と右点加群の区別、very well-closed点への原典の適用、分数環の同定、全`M_l`の中央飽和、例外平面加群とtrait上の平坦性を別担当でも点検した。正のZ²模型の積・cornerの平坦性、Krull交叉による局所Noether性、Presottoの対角比較の有限自由DVR上への適用も独立に確認した。二側例外因子の不可能性は本文のPoisson局所座標計算と平坦性の議論による。これらは数学的証明の点検であり、形式証明器による認証ではない。

## 数学的に未実施の検証

全ASモジュライの分類、全成分交叉のprimary decomposition、形式証明器、包括的な新規性確認は未実施。全11局所枝のNoether/coherenceと体ファイバーのhd=3、8枝の実際の半反標準包含・通常のheartの同定・Serre平方根は本文で証明済み。一般局所族を単一のglobal Zariski開集合へ一様に延長したとはしない。一般の形式層全体の代数化、明示Sklyanin環と有限球面対の環の同定、明示側のhd=3/2・canonical双加群の比較は残る。RSSのsmoothnessは有限hdを意味し、商のhd=2を単独で保証するものとして使わない。トーリック正規二項式族ではqgr性質を直接証明している。

圏論的縮約の残差`R³→R`と点の一次jetの同定、点のideal functorからの標準的blow-upの再構成、四周期AS Z代数の通常の一頂点次数付き代数への周期化は未完。明示Pの導来例外性、正のZ²模型のQGrと非cofinalな垂直BのQGrの同値も未証明である。対角同値を垂直列へ適用したり、Hilbert関数だけでこれらを補ったりしない。

## 保存時の確認事項

原稿の組版、参照・文献の解決、代表ページの目視、上記計算、文書間の参照を確認する。GitHub の main にソースと再現資産を保存し、remote readback で確認してから research-hub を更新する。組版の中間生成物、キャッシュ、外部文献 PDF、生成 PDF と ZIP は追跡しない。
