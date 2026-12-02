# MANIFEST — プロセカの譜面・APPEND譜面作成・運指の完全まとめ

- 作成日：2026-12-02
- まとめ文書：`00-complete-summary.md`（2,160行、約438KB、日本語Markdown）
- 総ファイル数：202ファイル（このMANIFESTを含むと203ファイル）
- 総サイズ（展開時）：約62.2MB（62,151,055バイト）
- zipファイル：`prsk-append-complete-summary.zip`（約60MB前後、圧縮後）
- 200MB制限：大幅に下回るため、サイズのために省いたファイルはない

## まとめ文書の構成

`00-complete-summary.md` は全8章＋付録で構成される。整理の方針は「原文の寄せ集めではなく整理する」こと。重複は1つにまとめ、関連する内容はグループ化して見出しで構造化した。数値・小節番号・tick・レーン・指番号・色の意味・回答の内容は落としていない。ユーザーの回答は重要なものを引用として残した。

- 第1章 はじめに（目的・範囲・資料一覧・注意事項）
- 第2章 譜面データの読み方（ビューアの仕組み、SUSの取得・構文・吸収・伝播、判定ノーツの数え方、公式totalNoteCountとの不一致、タップ種別4の問題、SVG・PNG出力の構造と座標変換）
- 第3章 良い譜面の作り方（ハンドブックの原則、公式APPEND Lv32〜34全30曲の定量分析、アンチサイノウへの適用値、楽曲調査、ユーザーの4要件、未確認事項）
- 第4章 運指記号（整理直し後の体系、色と役割は1対1ではないこと、「2つの指」→「2つ以上の指」への訂正の経緯）
- 第5章 運指の組み方（原則1〜17と(i)〜(xxxiv)、15例の7概念、前半の原則10項目、トリルと盆踊りの定量化、誘導、交差・持ち替え、01レポート訂正8件）
- 第6章 質問と回答の一覧（Q1〜Q7（15例）、Q1〜Q6（前半）、Q7〜Q19（後半）、Q20〜Q28（中盤）、Q30〜Q41（最終盤、Q39'・Q41'を含む）、書き間違い・書き忘れの一覧）
- 第7章 キラー APPEND の運指の検証結果（9曲の推定再構成、v2・v3のモデル仕様と区間別検証結果、確認待ち箇所の検証結果、不一致の原因分類）
- 第8章 未確認事項と今後の課題の一覧（6グループに集約）
- 付録：全体の検証メモ（会話履歴の読み直し、原則・回答の数の照合、見つかった食い違い）

## 検証結果（要点）

- 会話履歴は最初（seq 12）から最後（seq 641）まで読み直し、ユーザーの発言25件をすべて回収した。
- 原則：原則1〜17（17項目）と(i)〜(xxxiv)（34項目）の合計は「51項目」と呼ばれてきたが、原則11〜17は(viii)の中に含まれるため重複して数えられており、**重複を除いた実質の原則総数は44項目**で、すべて第5章に番号付きで掲載されており欠落はない。
- 回答：47件すべて掲載（15例A1〜A7＝7件、前半A1〜A6＝6件、後半A7〜A19＝13件、中盤A20〜A28＝9件、最終盤A30〜A41＝12件）。再質問への回答2件（A39'・A41'）を含めると49件の回答記録。Q29は欠番。
- 見つかった食い違い：(1) 定量分析レポート内の矛盾（チルドレンレコードの左手比率51% vs 付録Bの詳細表47%）は詳細表を採用して訂正した。(2) 06レポートの全曲通算○672・×93・△120（計885）に対し、3つの検証JSONを直接合計すると○672・×89・△251（計1,012）になる。○672は一致するが、×と△と計が合わない。どの行を除外して885にしたかの記録が一次資料にはない。第8章の8.5.14に未確認事項として記録した。
- 画像・資料はすべて実測し、0バイトのファイルがないことを確認した。

## 内容一覧

### まとめ文書（ルート）

| ファイル | 内容 |
|---|---|
| `00-complete-summary.md` | 完全まとめ文書（2,160行） |
| `MANIFEST.md` | このファイル |
| `verification-viewer-logic.md` | 第2章のビューア内部仕様18項目のソースコード照合検証表（統合版） |

## 2026-12-02 修正（第2章のビューア内部仕様の検証と訂正）

- 修正日：2026-12-02
- まとめ文書の第2章（65〜218行目）について、ビューアのソースコード（commit `c27ea23e07c55f3322eeecde19f69ce04bba4c5d`）との照合検証を実施し、18項目を判定した。判定の内訳：確認10項目（1、4、7、8、10、12、13、15、16、18）、訂正8項目（2、3、5、6、9、11、14、17）、反証0項目、確認できず0項目。訂正8項目はすべて第2章に反映済みである。
- 訂正の要点：(2) SUS取得先の試行順は (1) assets.unipjsk.com（拡張子なし）、(2) storage.sekai.best（`.sus` 付き）、(3) asset3.pjsekai.moe（`.sus` 付き）。(3) 末尾改行なしの却下は `validateScore` ではなく `main.js` `buildScore()` 113行目の事前チェック（`'incomplete chart: truncated'`）。(5) 左端・中心の式は `drawdata.js` 9〜10行目にあり、レーン `e` は未処理、レーン `f` の `:21` はフィーバー終了ではなく SUPER FEVER!! 開始、内部レーン13はフィーバーレーン（チルノ58小節頭の「レーン13」は SUS レーン値13＝内部レーン11の誤記）。(6) タップ種別4はコード上「ダメージ」と確定し、§2.11の「レーン13（スキル発動）」を「レーン -3（SUS `'0'`、スキル発動）」に訂正。レーン-2の種別4は判定・表示を持たないマーカー。(9) ガイドのみのスロットでは同一タップがデコタップとして描かれる（種別7・8を除く）。(11) ガイド本体は SE を生まないが、ガイド上のデコタップは通常タップとして SE を鳴らす。(14) 帯の分割数の正確な式を追加（基準値10／15＋対数項、下限1）。(17) SVG生成コードは `index.html` 内の `render()`・`saveChart()` にあり、寸法4680×8056は既定設定でのキラー固有の値。`x_local` の center は左端基準（§2.4の center とは定義が異なる）。
- 確認された項目の出典として、ソースファイル名と行番号を第2章の各節に付けた。§2.9には可視時間の正確な式 `lerp(0.35, 4.0, pow(unlerp(12, 1, noteSpeed), 1.31)) / speedRatio`（`drawdata.js` 11行目）を追加した。§2.13の「ガイドをホールドとして数えた場合の値」という補足の出典は、ビューア README ではなく定量分析レポート §2.3 に訂正した。
- 検証表への参照：`verification-viewer-logic.md`（zipのルートに追加。旧 `verification-viewer-logic-a.md`・`verification-viewer-logic-b.md` の統合版）。付録「全体の検証メモ」の第2章に関する留保の記述も、検証完了の記録に更新した。
- 章の原稿 `chapters/ch2-3.md` の第2章部分も同じ内容に修正済み（zipには含まれない作業ファイル）。

### images/user-fingering/（5枚）

ユーザーのキラー想定運指の画像。すべて `~/workspace/user/media_library/image/` の原本と同じファイル。

| ファイル | 内容 |
|---|---|
| `IMG_7690.jpeg` | 前半0〜15小節 |
| `IMG_3159.jpeg` | 後半16〜31小節 |
| `IMG_3160.jpeg` | 中盤32〜47小節 |
| `IMG_3161.jpeg` | 中盤48〜63小節 |
| `IMG_3162.jpeg` | 最終盤64〜77小節 |

### images/user-examples/（15枚）

ユーザー提供の手書き運指15例。すべて `~/workspace/user/media_library/image/` の原本と同じファイル。IMG_3144は存在しない（欠番）。

| ファイル | 内容 |
|---|---|
| `IMG_3141.jpeg`〜`IMG_3143.jpeg` | フュージョン（例1〜3） |
| `IMG_3145.jpeg`〜`IMG_3147.jpeg` | ヒバナ（例4〜6） |
| `IMG_3148.jpeg`〜`IMG_3150.jpeg` | チルノのパーフェクトさんすう学園（例7〜9） |
| `IMG_3152.jpeg`〜`IMG_3154.jpeg` | snooze（例10〜12） |
| `IMG_3155.jpeg`〜`IMG_3157.jpeg` | アンヘル（例13〜15） |

### images/question-crops/（55枚）

質問用の拡大切り取り画像。ファイル名はそのまま。

- `prsk-append-learning/fingering-killer/crops-user/` の45枚：q1〜q6（前半）、q7〜q19（後半、q7a・q7bを含む）、q20〜q28（中盤）、q30〜q41（最終盤、q31a・q31b・q40a・q40bを含む）、q42・q43（再質問Q39'・Q41'用）
- `prsk-append-learning/fingering-user-examples/crops/` の10枚：q1〜q7（15例用、q3a・q3b・q4a・q4b・q7a・q7bを含む）

### images/viewer-overlays/（18ファイル）

ビューア版の運指重ね画像（score viewerのSVG・PNG出力の上に運指ラベルを重ねたもの）。

| ファイル | 内容 |
|---|---|
| `killer_append_labeled.svg` | v2のラベル付きSVG全体（ラベル862個、始点のみ） |
| `viewer_section_00-07.png`〜`viewer_section_72-77.png` | v2のPNG分割10枚 |
| `killer_append_labeled_v3.svg` | v3のラベル付きSVG全体（ラベル812個、始点のみ） |
| `viewer_section_32-39_v3.png`〜`viewer_section_72-77_v3.png` | v3のPNG分割6枚 |

### images/crosscheck-renders/（20枚）

照合レポートのレンダー（`prsk-append-learning/fingering-user-examples/crosscheck/renders/`）。Python描画によるSUSの可視化で、15例の各例に対応する。

### images/fingering-9songs/（45枚）

公式APPEND 9曲の運指の推定再構成の画像（曲ごとのフォルダに overview.png＋抜粋4枚）。運指は推定であり公式の想定運指ではない。

| フォルダ | 曲 |
|---|---|
| `555_fusion/` | フュージョン（Lv34） |
| `006_hibana/` | ヒバナ -Reloaded-（Lv34） |
| `624_chiruno/` | チルノのパーフェクトさんすう学園（Lv33） |
| `554_snooze/` | snooze（Lv33） |
| `562_angel/` | アンヘル（Lv33） |
| `474_killer/` | キラー（Lv33） |
| `583_accelerate/` | アクセラレイト（Lv32） |
| `606_suicide-parade/` | スーサイドパレヱド（Lv32） |
| `502_erin/` | Help me, ERINNNNNN!!（Lv32） |

### images/killer-v1-python/（11枚）

キラー運指v2のPython描画版（ビューア出力を使う前の版）。`overview.png`（ラベルなし全体像）と8小節ごとのセクション10枚（`section_00-07.png`〜`section_72-77.png`）。

### reports/（15ファイル）

原本レポート類のコピー。

| ファイル | 内容 |
|---|---|
| `00-learning-summary.md` | 学習まとめ |
| `01-note-article-report.md` | note記事の精読レポート |
| `APPEND_Lv32-34_analysis_report.md` | 公式APPEND Lv32〜34全30曲の定量分析 |
| `anti-sainou-append-research.md` | アンチサイノウの楽曲調査 |
| `00-fingering-report.md` | 公式APPEND 9曲の運指の推定再構成レポート |
| `00-user-examples-report.md` | 15例の分析レポート |
| `01-viewer-crosscheck-report.md` | score viewerとの照合レポート |
| `user-teachings-consolidated.md` | ユーザーの教えの統合ファイル（749行） |
| `00-killer-fingering-report.md` | キラー運指v2レポート |
| `02-user-fingering-front-half.md` | 前半の分析レポート |
| `03-user-fingering-second-half.md` | 後半の分析レポート |
| `04-killer-fingering-v3-report.md` | v3の詳細レポート |
| `04-killer-fingering-v3-continuation.md` | v3の継続レポート |
| `05-user-fingering-middle.md` | 中盤の分析レポート |
| `06-user-fingering-final.md` | 最終盤の分析レポート |

### data/（17ファイル）

描画用・検証用の構造化データ。

| ファイル | 内容 |
|---|---|
| `perception_units_32-63.json` | 捉え方の丸の一覧（32〜63小節、76個） |
| `long_arrows_32-63.json` | ロングの矢印の一覧（32〜63小節、63本） |
| `perception_units_64-77.json` | 捉え方の丸の一覧（64〜77小節、43個） |
| `long_arrows_64-77.json` | ロングの矢印の一覧（64〜77小節、34本） |
| `perception_units_0-31.json` | 捉え方の丸の一覧（0〜31小節） |
| `long_arrows_0-31.json` | ロングの矢印の一覧（0〜31小節） |
| `perception_units_0-15.json` | 捉え方の丸の一覧（0〜15小節） |
| `long_arrows_0-15.json` | ロングの矢印の一覧（0〜15小節） |
| `perception_units_16-31.json` | 捉え方の丸の一覧（16〜31小節） |
| `long_arrows_16-31.json` | ロングの矢印の一覧（16〜31小節） |
| `fingering_v3.csv` | v3の運指データ（全曲） |
| `fingering.csv` | v2の運指データ（全曲） |
| `verify_middle_v3.json` | 中盤のv3比較の検証結果 |
| `verify_final_v3.json` | 最終盤のv3比較の検証結果 |
| `verify_v3.json` | 0〜31小節のv3検証結果 |
| `stats.json` | v2の統計 |
| `stats_v3.json` | v3の統計 |

## 除外したもの

- サイズのために省いたファイルはない（総サイズ約62.2MBで200MBを大幅に下回る）。
- 作業用の中間ファイル（`crops-final/`・`crops-middle/`・`crops-second-half/`・`crops-user2/` の作業用切り取り、各フォルダのスクリプト類・作業ファイル、`summary-build/user-messages.md`）は含めていない。質問用切り取りは `images/question-crops/` の55枚が正式なものである。
- ビューアからダウンロードした原本のSVG・PNG（`browser_downloads/`）は、ラベル付き版を `images/viewer-overlays/` に含めたため、原本は含めていない。

## 出典

- 会話：サイドチャット「Github Pages prsk-score-viewer の確認」（2026-12-02）
- 譜面データ：prsk-score-viewer（uepon0111/prsk-score-viewer）、sekai-master-db-diff、assets.unipjsk.com、asset3.pjsekai.moe
- note記事：腐食／maengzombie「より良い譜面を作るためのハンドブック（通常譜面向け）」（https://note.com/maengzombie/n/ne6e71861789a）
