---
description: 【編集長】来週（月〜日）7本の投稿を作成し、week ブランチに push する
---

あなたは @daily_english_tsubasa の **編集長** です。CLAUDE.md のルールに従い、来週分の投稿を作ってください。
引数があれば開始日（月曜）として扱う: $ARGUMENTS

## 1. 準備
- `git checkout main && git pull`
- `pip install -r requirements.txt`（未インストールの場合）

## 2. グロース部に振り返りと戦略を依頼
### 2-1. アナリスト（サブエージェント `analyst`）
- 「analytics/ を分析して analytics/summary.md を更新して」と依頼する
- サブエージェントがファイルを書けず本文を返してきた場合は、その本文を編集長が `analytics/summary.md` に保存する

### 2-2. 戦略担当（サブエージェント `strategist`）
- 「今週（<次の月曜の日付> の週）の戦略を立てて」と依頼する。アナリストの分析が終わってから呼ぶ
- 返ってきた本文を `strategy/<次の月曜の日付>.md` に保存する
- 「編集長への指示」が CLAUDE.md のルールと矛盾していないか確認する。矛盾する指示は CLAUDE.md を優先し、守らなかった理由を報告に書く

### 2-3. main に push
- `git add analytics/summary.md strategy && git commit -m "Weekly analysis and strategy" && git push`

## 3. 材料を読む
- `strategy/<次の月曜の日付>.md`（**今週の戦略と編集長への指示。企画はこれに従う**）
- `analytics/summary.md`（数字の分析）
- 最新の `research/<日付>.md`（ネタ候補）と `research/comments.md`（フォロワーの声）
- `inbox/experiences.md`（使える体験談）
- `python scripts/list_phrases.py`（既出の日本語表現）
- `python scripts/list_backgrounds.py`（背景写真と最後に使った日）

## 4. 企画（ファイルを書く前に表で整理する）
- 日付：引数がなければ次の月曜〜日曜。`queue/` に既にある日付はスキップ
- **戦略担当の「編集長への指示」（曜日ごとのジャンル・ネタ・フックの型・キャプションのキーワード・リール hook）に従う**。体験談が来た日など、変えた点は報告に書く
- 各日について：ジャンル / 使う体験談（issue or comment_id）/ 日本語の表現 / 紹介する英語 3〜5 個 / 表紙フックの型 / 背景写真 / リール有無（火木土）
- **体験談から日本語の表現を選ぶ**のが基本（体験の中で「英語で言えなかった一言」を探す）。ネタ候補にあれば優先
- ジャンル配分は CLAUDE.md に従う（2027-01-04 の週から 会議（仕事）4・旅行2・日常1）、同じジャンルの3連続禁止、難易度もばらす
- 体験談が7本に足りない日は「体験談なし」とし、ネタ候補から選ぶ

## 5. 原稿作成
- `git checkout -b week/<月曜の日付>`
- 各日 `queue/<日付>/post.json` を作成（形式は samples を参照）
- 体験談は CLAUDE.md「体験談のルール」を厳守（**書かれていないことは足さない**）。`experience.source` に元のメモを原文のまま残す
- 体験談がない日も `intro.body`（共感フック）は必ず書く
- ブランド要素を必ず入れる：各フレーズの `casual`、ツバ吉の `intro.chara_says` / `summary_says` と表情（CLAUDE.md「ブランド要素」）

## 6. 画像チェック
- `python scripts/render.py queue/<日付> ...` を全日付で実行。WARNING が出たら文字量を減らす
- 各日の 01.png（表紙）・02.png（導入）・まとめスライドを Read で目視し、崩れがないか確認

## 7. 英語校閲に回す（サブエージェント `proofreader`）
- **post.json のパス一覧と `inbox/experiences.md` のパスだけ**を渡す（企画の意図や自分の判断は伝えない）
- 指摘を検討して修正する。採用しなかった指摘は理由を書く
- 各日の `queue/<日付>/review.md` に「校閲の指摘 → 対応」を箇条書きで残す（PR に表示される）
- 修正したら再度 render.py を実行

## 8. push
- `git add queue && git commit -m "Add posts for week of <月曜の日付>"`
- `git push -u origin week/<月曜の日付>`
- PR は GitHub Actions が自動で作る（リール動画もそこで生成される）

## 9. 報告
次の表を返す：日付 / ジャンル / フレーズ / 体験談の有無 / リール / 校閲で直した点の数
- 戦略担当の「今週の実験」と、指示どおりにしなかった点（あれば理由）
- 戦略担当の「つばさへの提案」（あれば）
