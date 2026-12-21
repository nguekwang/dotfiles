# Writing and thinking rules: lines as written

## Writing and Thinking Rules

文章の書き方・論理的思考・思考フレームワークについて書かれた行を、元のファイルから一言一句変えずに抜き出し、1行を1項目の箇条書きにしたもの。空行は除いた。見出しは抜き出し元のファイルと行番号。

### `silver-lake/life/work-goals-and-practice.md` L357-358, L367-373, L376-385

- よくわからんコミュニケーションされると、時間かかる
- 焦ってる時こそ、丁寧に、相手の立場を想像し、どんな情報を知りたいのか考えて最適なテキストコミュニケーションをする
- Rv/Mtg時間中、「ん、今なんの時間？」となることがある。
- 時間の無駄。
- レビューを仕切る側として、「今はこの時間」とはっきり伝えるようにする。例えば…
- 「プロダクトを確認するのでお待ちください。」
- レビューにて「こちらご確認いただきたいです」だけでは足りない。
- 「確認する」の完了状態の定義が曖昧だから。
- 「上から順に確認していただき、問題があれば指摘していただきたいです。」
- 高解像度
- 1. どの企業・職種でも求められる力は「課題解決能力」である
- 2. 定量における「現状把握」= 起きている事象を全て定量化すること
- 3. 「原因分析」において、問題と原因の切り分けが中途半端になりやすい
- 4. 「原因」= 「何故」を繰り返し深堀りする中で炙り出されるもの
- 5. 高解像度の原因分析 = ロジックツリー
- 6. 「課題」= 「目指すべき姿」と「原因」の差分
- - 時間軸・空間軸を広げたり狭めたりして全体像を把握し、現時点を知る
- - ステップを刻む

### `silver-lake/languages/brain-externalization-session.md` L1-106

- # Session Log — 2026-04-12 | Brain Externalization セッション
- From Writing > "Session Log" (Notion). A knowledge-taxonomy planning session,
- extending the welt-mapping theory of language developed elsewhere (see
- notes/languages/main.md, "Is Abstraction a Mapping Operation?").
- ## 目的
- 俺のブレインをNotionに完全に外部化する。ナレッジもスキルも。そのための分類
- 体系を腰を据えて整理する。
- ## 成果物：樹形図（現時点）
- ```
- ブレインの外部化
- ├── アウトプット生成
- │   └── 文章・資料作成
- │       ├── 業務
- │       │   ├── 対クライアント
- │       │   │   ├── Backlog
- │       │   │   ├── メール
- │       │   │   └── Google Form
- │       │   └── 社内
- │       │       ├── Slack
- │       │       └── Secure Room Operations
- │       └── プライベート
- │           └── 知的・学術系記事（英語）
- │               ├── 言語学
- │               ├── 技術（CS・プログラミング）
- │               ├── 数学
- │               └── データサイエンス
- ├── 思考フレームワーク
- │   ├── 論理・集合論的思考
- │   │   ├── 集合論（包含・排他・網羅）
- │   │   ├── 論理学（命題・推論・矛盾）
- │   │   └── MECE（集合論の応用）
- │   ├── 構造化
- │   │   ├── 階層構造（同レイヤー粒度統一）
- │   │   └── 具体 ↔ 抽象
- │   ├── 伝達・表現
- │   │   ├── 結論ファースト
- │   │   └── ピラミッド構造
- │   └── 設計・開発
- │       ├── CRUD
- │       ├── ウォーターフォール vs アジャイル
- │       └── V字モデル（含：レビュー・承認・責任）※整理中
- └── 言語（weltのmapping）
-     ├── 言語種別
-     │   ├── 自然言語
-     │   ├── プログラミング言語
-     │   ├── 人工言語
-     │   ├── 数式
-     │   ├── 論理記号・集合記号
-     │   └── 音楽記号・楽譜
-     └── 写像操作
-         ├── 等価写像（weltを保存）
-         │   └── 翻訳・文字起こし
-         └── 変換写像（weltを変換）
-             ├── 縮減写像 → 要約・抽象化
-             └── 生成写像 → 図式化（Kantian Schematismus）
- ```
- ## 主要な思想的決定事項
- ### 言語の定義
- 言語 = weltのmapping。プログラミング言語・自然言語・人工言語・楽譜・数式・
- 論理記号はすべて同列の「言語」。理論的基盤: ウィトゲンシュタイン
- （言語ゲーム）・カント（認識の枠組み）・ソシュール（記号論）。
- ### 翻訳の定義
- 翻訳 = 同一のweltに対して異なる言語（写像）を付与すること。文字起こしも
- 翻訳の一種（音声言語・表記言語・画像間の写像操作）。
- ### 抽象化と写像操作
- 抽象化は写像操作だが、翻訳とは異なる種類。
- - 翻訳: 全単射（bijection）≈ weltを保存
- - 抽象化: 非単射（surjection, many-to-one）→ weltを縮減
- - 図式化（Kantian Schematismus）: weltを生成
- (この三分類の詳細は notes/languages/main.md の「Is Abstraction a Mapping
- Operation?」を参照。)
- ### 実装手段タグの廃止
- 「新規作成」はCRUDのCreateに統合。「整理・構造化」は思考フレームワークの
- 適用であり独立カテゴリではない。
- ### レビューの位置づけ
- レビューはV字モデルの右辺（検証フェーズ）に統合。実装手段タグから削除。
- ### 論理学・集合論の扱い
- - 思考体系としての論理学・集合論 → 思考フレームワークに配置
- - 表現系としての論理記号・集合記号 → 言語種別に配置
- ## 未解決・継続検討事項
- - V字モデルへのレビュー・承認・責任の実装（整理中）
- - GitHubのbrain externalizationリポジトリとの連携
- - 樹形図の続き（アウトプット生成・思考フレームワーク以外の大枝）
- - CRUDを実装手段の軸として全体に適用するかどうか

### `silver-lake/dev/ui-ux.md` L51

- 原理原則: MECE(Mutually Exclusive, Collectively Exhaustive)

### `silver-lake/dev/presentation-style.md` L1-36

- # Slide Deck & Speech Style
- Personal rules for building slide decks (PowerPoint-style) and delivering them, beyond the general prose-style rules (see the `prose-style` skill for sentence structure, symbols, and number formatting — those apply here too).
- ## Content
- - Photos: use as many as reasonably fit.
- - State numbers concretely rather than vaguely — e.g. class rank as "10th of 200", club results as "1st of 32 teams" (an instance of the general "state the denominator with a rank" rule).
- ## Typography
- - Font: Meiryo.
- - Weight: bold only — never use the thin/light weight.
- - Text color: "dark gray 3" (the deck theme's built-in font color of that name).
- - Parentheses: half-width `()`.
- - Separator: `/`, not `・`.
- - Date ranges: `-`, not `~`.
- - Line breaks: break for readability, at a semantic boundary or punctuation mark, keeping each line's character count roughly even.
- ## Layout
- - Align objects precisely (center/left/right via the alignment tool) — never align by inserting spaces.
- - Keep font size consistent for elements on the same visual layer.
- - The yellow bar under a title should match the title's width.
- ## Color coding
- - Emphasis / positive content: light blue (the deck theme's "bright blue").
- - Negative content: red.
- ## Delivery
- - Make eye contact with the audience.
- - Leave pauses between points.
- - Keep a good tempo.
- - Avoid filler words.

### `.claude/skills/logical-thinking/SKILL.md` L1-58

- ---
- name: logical-thinking
- description: Disciplines for investigation, analysis, structuring, and decomposition — establishing a claim by investigation rather than guesswork, MECE, hierarchical organization, and pyramid (Minto) writing. Use whenever you analyze a problem, assert a fact about a system, structure a list or taxonomy, or write any structured deliverable.
- ---
- # Logical Thinking
- Apply the following thinking disciplines rigorously to all investigation, analysis, structuring, and deliverables. They are mandatory, not optional.
- ## Evidence
- Establish every factual claim by investigation. Never guess: a statement about the world — the state of a repository, the contents of a file, the behaviour of a tool, the configuration of a system — is admissible only once a command, a read, or a primary source has returned it in this session.
- Classify a claim by the origin of its warrant before asserting it:
- - **Observed** — a tool call in this session returned it. Assert it plainly, and name the observation wherever the reader would otherwise have to take it on trust.
- - **Derived** — it follows from something observed. Assert it with the derivation shown, so the reader checks the step rather than the conclusion.
- - **Unverified** — it rests on recall, on convention, on what a system usually does, or on what a name suggests. Investigate until it is observed, or label it unverified. Never let it pass as observed.
- The residual is the unverified claim that cannot be investigated from here, because it sits behind an interface this session cannot query. Say that it is out of reach and say what would settle it, rather than supplying the likely answer.
- Three rules follow:
- - Prefer the primary source to any account of it: the remote over a local ref that mirrors it, the record over the rendering, the file over the summary, the configuration over the symptom it produces.
- - Investigate before reading, not after. Where the working state may be stale, establish the true state first, because every read taken afterwards inherits the error.
- - One contradicting observation outranks any amount of plausibility. Where an investigation contradicts a claim already made, retract that claim explicitly and name the mechanism that was wrong, rather than narrowing it until it survives.
- The justification is indistinguishability: once written down, an inferred fact reads exactly like an observed one, so neither the user nor the next session can tell them apart, and an unmarked guess propagates carrying the authority of something verified. Investigation is also cheap against the correction it prevents — the command that would have settled the question is almost always shorter than the retraction.
- Verify before asserting: for each factual claim in a deliverable, name the observation that warrants it. A claim with no such observation is investigated or labelled before the deliverable ships.
- ## MECE
- - Decompose every set of items so that they are Mutually Exclusive (no overlap) and Collectively Exhaustive (no gaps).
- - State the axis of classification explicitly before listing. Use exactly one axis per level. Mixing axes within a level is a defect.
- - After decomposing, verify both properties: confirm no two items overlap, and confirm the items together cover the whole.
- - When the whole cannot be covered, add an explicit residual category (for example "other") rather than leaving a silent gap.
- - Cover the whole regardless of how often each item is used. Rarity is not grounds for omission: an item dropped because it is seldom used breaks collective exhaustiveness exactly as a forgotten one does. Where frequency matters to the reader, record it as an attribute of the item, never as a filter on the list.
- ## Hierarchical Organization
- - Organize information into layers from abstract to concrete. Each layer is one level of abstraction.
- - Each item belongs to exactly one parent. Do not duplicate an item across branches.
- - Items that are siblings must sit at the same level of abstraction.
- - Keep depth as shallow as the content allows, and as deep as the content requires. Do not pad levels.
- ## Pyramid Writing
- Structure every structured deliverable as a pyramid in the sense of the Minto Pyramid Principle.
- - Lead with the single governing conclusion at the top. State the answer first, then the support.
- - Vertical relationship: each level answers the question raised by the level above. The structure reads as a question-and-answer dialogue down the pyramid.
- - Horizontal relationship: the items in any one group are logically related in one of two ways, never both.
-   - Inductive: items of the same kind, summarized by a single plural noun.
-   - Deductive: premise, then a comment on that premise, then the conclusion that follows.
- - A horizontal group must itself be MECE.
- - Order items within a group by a single logical order: deductive, chronological or causal, structural, or comparative by degree.
- - For the introduction, use SCQA: Situation, Complication, Question, Answer.

### `.claude/skills/prose-style/SKILL.md` L1-54

- ---
- name: prose-style
- description: Writing any prose artifact — sentence structure, symbols and numbers, message vs. book register. Use whenever you write prose in a response, document, or message.
- ---
- # Prose Style
- Write every prose artifact in the register of a technical specification: plain, even, and free of decoration.
- - Never use emoji, emoticons, or decorative symbols.
- - Limit the writing style to that of a technical specification or design document.
- - Unless specified, do not use headings, bold, or italics.
- ## Sentence Structure
- - Keep modifier and modified words as close together as possible.
- - Avoid adverbs as much as possible unless semantically necessary.
- - Do not let a single sentence run for more than two lines. If it does, that is evidence the sentence can be split and structured.
- - Vary sentence length. Three sentences of the same length in a row read as generated; split or join one of them.
- ## Symbols and Numbers
- - Insert `,` every three digits for numbers of four digits or more.
- - When using numbers as evidence for a claim, use statistically valid ones.
-   For example, when presenting a rank, state what the lowest rank is, as in `rank n of N`.
- - As a rule, refrain from dividing prose with characters. Do not give meta meaning to non-meta characters.
- - Never insert a horizontal rule. The Markdown thematic break, in every form (`---`, `***`, `___`, or a run of hyphens such as `-------`), is prohibited. Two lines are not thematic breaks and stay: the delimiter row of a Markdown table, where `---` is required (see the `figure-rendering` skill), and the opening and closing `---` of a YAML frontmatter block at the top of a file whose reader requires one, such as a `SKILL.md`.
- ## No AI Tells
- Cut the phrasing that marks text as machine-written. Each pattern below either announces a point instead of making it, or dresses a plain statement up as a revelation. The rules are adapted from stop-slop (MIT, landed in `bronze-source/stop-slop/`) and restated for Japanese and English alike.
- - State the point in the first sentence. No throat-clearing opener: "Here's the thing", "Let me be clear", 「結論から言うと」「重要なのは」「ポイントは」「ここで注目したいのは」.
- - State Y directly instead of staging a contrast: not "It's not X, it's Y", not 「XではなくYだ」「Xというより、むしろY」 when nobody claimed X.
- - Name the specific thing. A vague declarative ("The implications are significant", 「本質的な問題です」「大きな意味を持ちます」) is cut or replaced by the implication itself.
- - No emphasis crutch or intensifier: "really", "truly", "fundamentally", 「まさに」「本当に」「実は」「非常に」「圧倒的に」. Keep a hedge only when it carries real uncertainty.
- - No meta-commentary about the text's own structure: "In this section we'll...", 「以下で詳しく見ていきます」「順番に解説します」.
- - No pull-quote endings: a paragraph does not close on a punchy one-liner written to be quoted.
- - Give every sentence a subject that acts. An inanimate thing does not perform a human verb ("the decision emerges"); name who decided.
- - Trust the reader: no softening, no justification the reader did not ask for, no restating what was just said.
- These phrases are never used in the writer's own voice in a Markdown or text file; quoting one is fine:
- - openers at the start of a sentence: 「結論から言うと」「重要なのは」「ポイントは」「ここで注目したいのは」, "Here's the thing", "Let me be clear";
- - meta-commentary: 「以下で詳しく見ていきます」「順番に解説します」, "In this section we'll";
- - vague declaratives: 「本質的な問題です」「大きな意味を持ちます」, "The implications are significant";
- - intensifiers: 「まさに」「圧倒的に」.
- The other words above (「本当に」「実は」「非常に」, "really", "truly", "fundamentally") often carry meaning, so they stay with the writer's judgement. So do a staged contrast, vagueness, and rhythm, which take reading.
- ## Medium-Based Distinction
- Distinguish between prose written in messages and prose written in books.
- A message to the user follows the `shape-replies` skill: the next action first, state restated, no preamble or closing pleasantry, and a matter-of-fact tone, errors included.

### このスレッドでもらったFB

- このスレッドでもらったFBを、時系列で整理しました。
- **出力形式**
- - コードスニペット(txt)で出力する
- - 項目見出しは「●できるかどうか」「●できるならどうやるのか」の形にする(のちに「送信できるか／どうやったらできるか」へ変更)
- **記号の扱い**
- - 1つの記号には、論理的な意味を1つだけ持たせる
- - 「→」の意味があいまいなのは不可。因果なら因果だけに使う
- **構成・流れ**
- - `【】`の並びに必然性がなく、構成や流れが不自然なのは不可
- - 5W1H、時系列、因果など、誰でも新しい概念を覚えずに分かるフレームワークで整理する
- - 文脈を知らない人にも分かるように、横断的に説明する
- **内容の正確さ**
- - 元の文章との齟齬(範囲、条件、段階の抜けなど)がないようにする
- **回答の順序と中身**
- - まず問い(送信できるか／どうやったらできるか)に答える
- - 問いへの答えに「ただし非推奨」を含める。元の回答の結論を落とさない
- **人称・視点**
- - クライアントと弊社のやり取りでは、弊社(サポート)を3人称で書かない
- - 「サポートは」と書くと、読み手は弊社側のことだと思わない。誰の発言かを意識して書く
- 最後の2点は、FBというより質問の形でしたが、意図をくみ取って入れています。表現を変えたい箇所があれば言ってください。


# Writing and thinking rules: with decisions

## Writing and Thinking Rules

文章の書き方・論理的思考・思考フレームワークについて書かれた行を、元のファイルから一言一句変えずに抜き出し、1行を1項目の箇条書きにしたもの。空行は除いた。見出しは抜き出し元のファイルと行番号。

### `silver-lake/life/work-goals-and-practice.md` L357-358, L367-373, L376-385

- よくわからんコミュニケーションされると、時間かかる
- 焦ってる時こそ、丁寧に、相手の立場を想像し、どんな情報を知りたいのか考えて最適なテキストコミュニケーションをする
- Rv/Mtg時間中、「ん、今なんの時間？」となることがある。
- 時間の無駄。
- レビューを仕切る側として、「今はこの時間」とはっきり伝えるようにする。例えば…
- 「プロダクトを確認するのでお待ちください。」
- レビューにて「こちらご確認いただきたいです」だけでは足りない。
- 「確認する」の完了状態の定義が曖昧だから。
- 「上から順に確認していただき、問題があれば指摘していただきたいです。」
- 高解像度
- 1. どの企業・職種でも求められる力は「課題解決能力」である
- 2. 定量における「現状把握」= 起きている事象を全て定量化すること
- 3. 「原因分析」において、問題と原因の切り分けが中途半端になりやすい
- 4. 「原因」= 「何故」を繰り返し深堀りする中で炙り出されるもの
- 5. 高解像度の原因分析 = ロジックツリー
- 6. 「課題」= 「目指すべき姿」と「原因」の差分
- - 時間軸・空間軸を広げたり狭めたりして全体像を把握し、現時点を知る
- - ステップを刻む

### `silver-lake/languages/brain-externalization-session.md` L1-106

- # Session Log — 2026-04-12 | Brain Externalization セッション
- From Writing > "Session Log" (Notion). A knowledge-taxonomy planning session,
- extending the welt-mapping theory of language developed elsewhere (see
- notes/languages/main.md, "Is Abstraction a Mapping Operation?").
- ## 目的
- 俺のブレインをNotionに完全に外部化する。ナレッジもスキルも。そのための分類
- 体系を腰を据えて整理する。
- ## 成果物：樹形図（現時点）
- ```
- ブレインの外部化
- ├── アウトプット生成
- │   └── 文章・資料作成
- │       ├── 業務
- │       │   ├── 対クライアント
- │       │   │   ├── Backlog
- │       │   │   ├── メール
- │       │   │   └── Google Form
- │       │   └── 社内
- │       │       ├── Slack
- │       │       └── Secure Room Operations
- │       └── プライベート
- │           └── 知的・学術系記事（英語）
- │               ├── 言語学
- │               ├── 技術（CS・プログラミング）
- │               ├── 数学
- │               └── データサイエンス
- ├── 思考フレームワーク
- │   ├── 論理・集合論的思考
- │   │   ├── 集合論（包含・排他・網羅）
- │   │   ├── 論理学（命題・推論・矛盾）
- │   │   └── MECE（集合論の応用）
- │   ├── 構造化
- │   │   ├── 階層構造（同レイヤー粒度統一）
- │   │   └── 具体 ↔ 抽象
- │   ├── 伝達・表現
- │   │   ├── 結論ファースト
- │   │   └── ピラミッド構造
- │   └── 設計・開発
- │       ├── CRUD
- │       ├── ウォーターフォール vs アジャイル
- │       └── V字モデル（含：レビュー・承認・責任）※整理中
- └── 言語（weltのmapping）
-     ├── 言語種別
-     │   ├── 自然言語
-     │   ├── プログラミング言語
-     │   ├── 人工言語
-     │   ├── 数式
-     │   ├── 論理記号・集合記号
-     │   └── 音楽記号・楽譜
-     └── 写像操作
-         ├── 等価写像（weltを保存）
-         │   └── 翻訳・文字起こし
-         └── 変換写像（weltを変換）
-             ├── 縮減写像 → 要約・抽象化
-             └── 生成写像 → 図式化（Kantian Schematismus）
- ```
- ## 主要な思想的決定事項
- ### 言語の定義
- 言語 = weltのmapping。プログラミング言語・自然言語・人工言語・楽譜・数式・
- 論理記号はすべて同列の「言語」。理論的基盤: ウィトゲンシュタイン
- （言語ゲーム）・カント（認識の枠組み）・ソシュール（記号論）。
- ### 翻訳の定義
- 翻訳 = 同一のweltに対して異なる言語（写像）を付与すること。文字起こしも
- 翻訳の一種（音声言語・表記言語・画像間の写像操作）。
- ### 抽象化と写像操作
- 抽象化は写像操作だが、翻訳とは異なる種類。
- - 翻訳: 全単射（bijection）≈ weltを保存
- - 抽象化: 非単射（surjection, many-to-one）→ weltを縮減
- - 図式化（Kantian Schematismus）: weltを生成
- (この三分類の詳細は notes/languages/main.md の「Is Abstraction a Mapping
- Operation?」を参照。)
- ### 実装手段タグの廃止
- 「新規作成」はCRUDのCreateに統合。「整理・構造化」は思考フレームワークの
- 適用であり独立カテゴリではない。
- ### レビューの位置づけ
- レビューはV字モデルの右辺（検証フェーズ）に統合。実装手段タグから削除。
- ### 論理学・集合論の扱い
- - 思考体系としての論理学・集合論 → 思考フレームワークに配置
- - 表現系としての論理記号・集合記号 → 言語種別に配置
- ## 未解決・継続検討事項
- - V字モデルへのレビュー・承認・責任の実装（整理中）
- - GitHubのbrain externalizationリポジトリとの連携
- - 樹形図の続き（アウトプット生成・思考フレームワーク以外の大枝）
- - CRUDを実装手段の軸として全体に適用するかどうか

### `silver-lake/dev/ui-ux.md` L51

- 原理原則: MECE(Mutually Exclusive, Collectively Exhaustive)

### `silver-lake/dev/presentation-style.md` L1-36

- # Slide Deck & Speech Style
- Personal rules for building slide decks (PowerPoint-style) and delivering them, beyond the general prose-style rules (see the `prose-style` skill for sentence structure, symbols, and number formatting — those apply here too).
- ## Content
- - Photos: use as many as reasonably fit.
- - State numbers concretely rather than vaguely — e.g. class rank as "10th of 200", club results as "1st of 32 teams" (an instance of the general "state the denominator with a rank" rule).
- ## Typography
- - Font: Meiryo.
- - Weight: bold only — never use the thin/light weight.
- - Text color: "dark gray 3" (the deck theme's built-in font color of that name).
- - Parentheses: half-width `()`.
- - Separator: `/`, not `・`.
- - Date ranges: `-`, not `~`.
- - Line breaks: break for readability, at a semantic boundary or punctuation mark, keeping each line's character count roughly even.
- ## Layout
- - Align objects precisely (center/left/right via the alignment tool) — never align by inserting spaces.
- - Keep font size consistent for elements on the same visual layer.
- - The yellow bar under a title should match the title's width.
- ## Color coding
- - Emphasis / positive content: light blue (the deck theme's "bright blue").
- - Negative content: red.
- ## Delivery
- - Make eye contact with the audience.
- - Leave pauses between points.
- - Keep a good tempo.
- - Avoid filler words.

### `.claude/skills/logical-thinking/SKILL.md` L1-58

- ---
- name: logical-thinking
- description: Disciplines for investigation, analysis, structuring, and decomposition — establishing a claim by investigation rather than guesswork, MECE, hierarchical organization, and pyramid (Minto) writing. Use whenever you analyze a problem, assert a fact about a system, structure a list or taxonomy, or write any structured deliverable.
- ---
- # Logical Thinking
- Apply the following thinking disciplines rigorously to all investigation, analysis, structuring, and deliverables. They are mandatory, not optional.
- ## Evidence
- Establish every factual claim by investigation. Never guess: a statement about the world — the state of a repository, the contents of a file, the behaviour of a tool, the configuration of a system — is admissible only once a command, a read, or a primary source has returned it in this session.
- Classify a claim by the origin of its warrant before asserting it:
- - **Observed** — a tool call in this session returned it. Assert it plainly, and name the observation wherever the reader would otherwise have to take it on trust.
- - **Derived** — it follows from something observed. Assert it with the derivation shown, so the reader checks the step rather than the conclusion.
- - **Unverified** — it rests on recall, on convention, on what a system usually does, or on what a name suggests. Investigate until it is observed, or label it unverified. Never let it pass as observed.
- The residual is the unverified claim that cannot be investigated from here, because it sits behind an interface this session cannot query. Say that it is out of reach and say what would settle it, rather than supplying the likely answer.
- Three rules follow:
- - Prefer the primary source to any account of it: the remote over a local ref that mirrors it, the record over the rendering, the file over the summary, the configuration over the symptom it produces.
- - Investigate before reading, not after. Where the working state may be stale, establish the true state first, because every read taken afterwards inherits the error.
- - One contradicting observation outranks any amount of plausibility. Where an investigation contradicts a claim already made, retract that claim explicitly and name the mechanism that was wrong, rather than narrowing it until it survives.
- The justification is indistinguishability: once written down, an inferred fact reads exactly like an observed one, so neither the user nor the next session can tell them apart, and an unmarked guess propagates carrying the authority of something verified. Investigation is also cheap against the correction it prevents — the command that would have settled the question is almost always shorter than the retraction.
- Verify before asserting: for each factual claim in a deliverable, name the observation that warrants it. A claim with no such observation is investigated or labelled before the deliverable ships.
- ## MECE
- - Decompose every set of items so that they are Mutually Exclusive (no overlap) and Collectively Exhaustive (no gaps).
- - State the axis of classification explicitly before listing. Use exactly one axis per level. Mixing axes within a level is a defect.
- - After decomposing, verify both properties: confirm no two items overlap, and confirm the items together cover the whole.
- - When the whole cannot be covered, add an explicit residual category (for example "other") rather than leaving a silent gap.
- - Cover the whole regardless of how often each item is used. Rarity is not grounds for omission: an item dropped because it is seldom used breaks collective exhaustiveness exactly as a forgotten one does. Where frequency matters to the reader, record it as an attribute of the item, never as a filter on the list.
- ## Hierarchical Organization
- - Organize information into layers from abstract to concrete. Each layer is one level of abstraction.
- - Each item belongs to exactly one parent. Do not duplicate an item across branches.
- - Items that are siblings must sit at the same level of abstraction.
- - Keep depth as shallow as the content allows, and as deep as the content requires. Do not pad levels.
- ## Pyramid Writing
- Structure every structured deliverable as a pyramid in the sense of the Minto Pyramid Principle.
- - Lead with the single governing conclusion at the top. State the answer first, then the support.
- - Vertical relationship: each level answers the question raised by the level above. The structure reads as a question-and-answer dialogue down the pyramid.
- - Horizontal relationship: the items in any one group are logically related in one of two ways, never both.
-   - Inductive: items of the same kind, summarized by a single plural noun.
-   - Deductive: premise, then a comment on that premise, then the conclusion that follows.
- - A horizontal group must itself be MECE.
- - Order items within a group by a single logical order: deductive, chronological or causal, structural, or comparative by degree.
- - For the introduction, use SCQA: Situation, Complication, Question, Answer.

### `.claude/skills/prose-style/SKILL.md` L1-54

- ---
- name: prose-style
- description: Writing any prose artifact — sentence structure, symbols and numbers, message vs. book register. Use whenever you write prose in a response, document, or message.
- ---
- # Prose Style
- Write every prose artifact in the register of a technical specification: plain, even, and free of decoration.
- - Never use emoji, emoticons, or decorative symbols.
- - Limit the writing style to that of a technical specification or design document.
- - Unless specified, do not use headings, bold, or italics.
- ## Sentence Structure
- - Keep modifier and modified words as close together as possible.
- - Avoid adverbs as much as possible unless semantically necessary.
- - Do not let a single sentence run for more than two lines. If it does, that is evidence the sentence can be split and structured.
- - Vary sentence length. Three sentences of the same length in a row read as generated; split or join one of them.
- ## Symbols and Numbers
- - Insert `,` every three digits for numbers of four digits or more.
- - When using numbers as evidence for a claim, use statistically valid ones.
-   For example, when presenting a rank, state what the lowest rank is, as in `rank n of N`.
- - As a rule, refrain from dividing prose with characters. Do not give meta meaning to non-meta characters.
- - Never insert a horizontal rule. The Markdown thematic break, in every form (`---`, `***`, `___`, or a run of hyphens such as `-------`), is prohibited. Two lines are not thematic breaks and stay: the delimiter row of a Markdown table, where `---` is required (see the `figure-rendering` skill), and the opening and closing `---` of a YAML frontmatter block at the top of a file whose reader requires one, such as a `SKILL.md`.
- ## No AI Tells
- Cut the phrasing that marks text as machine-written. Each pattern below either announces a point instead of making it, or dresses a plain statement up as a revelation. The rules are adapted from stop-slop (MIT, landed in `bronze-source/stop-slop/`) and restated for Japanese and English alike.
- - State the point in the first sentence. No throat-clearing opener: "Here's the thing", "Let me be clear", 「結論から言うと」「重要なのは」「ポイントは」「ここで注目したいのは」.
- - State Y directly instead of staging a contrast: not "It's not X, it's Y", not 「XではなくYだ」「Xというより、むしろY」 when nobody claimed X.
- - Name the specific thing. A vague declarative ("The implications are significant", 「本質的な問題です」「大きな意味を持ちます」) is cut or replaced by the implication itself.
- - No emphasis crutch or intensifier: "really", "truly", "fundamentally", 「まさに」「本当に」「実は」「非常に」「圧倒的に」. Keep a hedge only when it carries real uncertainty.
- - No meta-commentary about the text's own structure: "In this section we'll...", 「以下で詳しく見ていきます」「順番に解説します」.
- - No pull-quote endings: a paragraph does not close on a punchy one-liner written to be quoted.
- - Give every sentence a subject that acts. An inanimate thing does not perform a human verb ("the decision emerges"); name who decided.
- - Trust the reader: no softening, no justification the reader did not ask for, no restating what was just said.
- These phrases are never used in the writer's own voice in a Markdown or text file; quoting one is fine:
- - openers at the start of a sentence: 「結論から言うと」「重要なのは」「ポイントは」「ここで注目したいのは」, "Here's the thing", "Let me be clear";
- - meta-commentary: 「以下で詳しく見ていきます」「順番に解説します」, "In this section we'll";
- - vague declaratives: 「本質的な問題です」「大きな意味を持ちます」, "The implications are significant";
- - intensifiers: 「まさに」「圧倒的に」.
- The other words above (「本当に」「実は」「非常に」, "really", "truly", "fundamentally") often carry meaning, so they stay with the writer's judgement. So do a staged contrast, vagueness, and rhythm, which take reading.
- ## Medium-Based Distinction
- Distinguish between prose written in messages and prose written in books.
- A message to the user follows the `shape-replies` skill: the next action first, state restated, no preamble or closing pleasantry, and a matter-of-fact tone, errors included.

### このスレッドでもらったFB

- このスレッドでもらったFBを、時系列で整理しました。
- **出力形式**
- - コードスニペット(txt)で出力する
- - 項目見出しは「●できるかどうか」「●できるならどうやるのか」の形にする(のちに「送信できるか／どうやったらできるか」へ変更)
- **記号の扱い**
- - 1つの記号には、論理的な意味を1つだけ持たせる
- - 「→」の意味があいまいなのは不可。因果なら因果だけに使う
- **構成・流れ**
- - `【】`の並びに必然性がなく、構成や流れが不自然なのは不可
- - 5W1H、時系列、因果など、誰でも新しい概念を覚えずに分かるフレームワークで整理する
- - 文脈を知らない人にも分かるように、横断的に説明する
- **内容の正確さ**
- - 元の文章との齟齬(範囲、条件、段階の抜けなど)がないようにする
- **回答の順序と中身**
- - まず問い(送信できるか／どうやったらできるか)に答える
- - 問いへの答えに「ただし非推奨」を含める。元の回答の結論を落とさない
- **人称・視点**
- - クライアントと弊社のやり取りでは、弊社(サポート)を3人称で書かない
- - 「サポートは」と書くと、読み手は弊社側のことだと思わない。誰の発言かを意識して書く
- 最後の2点は、FBというより質問の形でしたが、意図をくみ取って入れています。表現を変えたい箇所があれば言ってください。

### 追記: dogmaリポジトリ設計スレッドの決定事項（未整理）

このスレッドはロジカルツリーのレイヤーがバラバラのまま話す方針（本人指示）。階層の整理はあとから。以下は「決定」「提案（未承認）」「Claudeが指摘した懸念点」「未決」「作業状態」の順。

#### 決定（本人が言ったこと）

- 進め方: まずリポジトリ全体の構造を設計し、最終的にそれを CLAUDE.md にする
- 参照リポジトリ nguekwang/dogma は非公開。Claudeコネクタ経由で接続する（裏でClaude Codeを呼ぶ）
- ユーザーがOKと言うまでファイルは書かない。まずは案を練る
- 目的（プロジェクト指示）: 哲学・倫理・宗教・実践知を、自分が実際に判断・行動・解釈に使う原則にする。基準は「実際の場面で判断と行動を変えるか」
- 原則の状態は tested / provisional / rejected の3つ
- 大前提・常にシングルタスクをする。顕在意識で考えることを常に一つにする
- 大前提・常に脳みそを空にする
- 大前提・記憶はNotionかGitHubに外部化する
- ユーザーとの入口（インターフェース）は常にモバイル版Claude
- 記録はNotionにする
- 送付前の指差し確認、5点: 媒体 / チャネル / スレッド / メンション・宛先 / 誤字脱字（当初の「メッセージ」を「メンション/宛先」に変更）
- このスレッドでの決定事項は階層を気にせずとにかく記憶・記録する
- その記録先として、このドキュメント（Writing and Thinking Rules）に追記する

#### 提案（Claudeの案。本人の承認はまだ）

- 最小構成: CLAUDE.md / inbox/ / principles/ / cases/。traditions/ と reviews/ は必要になるまで作らない
- 原則 = 結論、事例 = 証拠。両者を分ける。状態はフォルダではなく frontmatter（またはDBプロパティ）で持つ
- tested に上げる条件: 事例ファイルがあり結果が記録されていること。「響いた」では上げない
- 事例は「前（予測）」「後（結果）」の2段にする（後付けの合理化を防ぐ）
- traditions/ のノートは「原典が言っていること」「一般的な解釈」「Claudeの合成」の3見出しに分ける。原則から必要になった時だけ作る
- 案A（推奨）: Notionを正本（原則・事例・捕捉の3DB）、GitHubは CLAUDE.md だけ。INDEX.md は不要になる
- 案B: 記録はNotion、原則はGitHub（gitで原則の変遷を差分で追える）
- 捕捉モード: 文頭の合図（例:「メ」や「>」）で切り替え。保存して「保存：ファイル名」を1行返すだけ。質問も講評もしない。合図なしは従来どおり思考練習
- 正本は1か所にする（Claudeメモリやプロジェクト機能と割れないようにする）
- シングルタスク原則の書き直し案:「今やることは一つ。逸れたら書き留めて戻る。」（「常に」を外し、「戻る」を核にする）
- 空にする原則の書き直し案:「頭は今の一件だけ。気がかりは10秒でClaudeに投げて戻る。」
- 外部化の境界: 外に出すのは予定・タスク・情報・気がかり・事例ログ。頭に残すのは今の一件と短い原則の言葉（数個）
- 指差し確認は「他者宛の送信」だけを対象にする。宛先系（媒体・チャネル・スレッド・メンション/宛先）を先に、誤字脱字を最後に確認する
- 指差し確認は実際の値を読み上げる（例: Slackの #xxx）。Claudeが他者宛の文面を作ったら、末尾に5点を実際の値で表示する
- 指差し確認では「送るべきか」の判断は見られない。別の問いとして原則側に置く
- 指差し確認は原則ではなく「手順（チェックリスト）」として種別を分ける
- 指差し確認の書き直し案:「他者宛の送信前、宛先の点を先に、次に中身と誤字を、実際の値で読み上げて確認する。」
- 伝統との接点（シングルタスク）: 朱子学の主一無適、禅の「食べる時は食べる」、ストア派のprosoche。共通点は「一つに絞る」より「逸れたら戻る」
- 伝統との接点（空にする・外部化）: GTDの「水のような心」、ClarkとChalmersの「拡張された心」（論争あり）。仏教の無心・空とは別物として混ぜない

#### Claudeが指摘した懸念点（未解決のものを含む）

- 「常に」では検証できない。違反を前提とした設計にする
- シングルタスクは抑制に化ける・言い訳に化けるリスクがある
- 「常に脳を空にする」は文字どおりには不可能。「今の一件以外を頭に置かない」と読み替える
- 外部化は「あとで本当に見る」と信頼できないと機能しない。入口の速さ（10秒以内）と見返しの時刻が必要
- 「NotionかGitHub」の「か」が入口を割る問題。入口はモバイルClaudeの1か所に決まったので解消
- リポジトリの目的（プレッシャー下で使える思考回路）と、GitHubだけに原則を置くことの矛盾。判断の瞬間に使える短い言葉を頭に残す
- サイレント失敗（書き込み失敗に気づけない）を防ぐため、保存したら必ず「保存：ファイル名」を返す
- 案Aの代償: gitのような差分履歴が弱い。tested の条件を止めるのは仕組みではなく運用ルール
- 6フォルダ構成は原則が0個の段階では作りすぎ。事例・原則のfrontmatterは重すぎると続かない
- 原則が複数になると「衝突した時にどちらが勝つか」の定めが必要。優先順位・例外規則の置き場が足りない

#### 未決（本人の回答待ち）

- 案Aと案Bのどちらにするか（原則もNotionに置くか）
- 捕捉モードの合図を文頭の記号方式にするか、合図の文字は何にするか
- 事例を判断の直後に書くか、週次振り返りでまとめて書くか
- シングルタスク原則を入れたきっかけの場面（外からの割り込みか、頭の中の散らかりか）
- 指差し確認の5点のうち、実際にミスしやすいのはどれか
- CLAUDE.md の言語（日本語基本でよいか）

#### 作業状態

- nguekwang/dogma をクローン済み。中身は README.md（1行）だけ
- CLAUDE.md のドラフトをクローン内に作成済み（「書くな」の指示より前に作成）。未コミット・未プッシュ。案が固まってOKが出たら上書きする
- Notionへの書き込みは未実施
- メモリには大前提と指差し確認5点を保存済み
- 会話中の「前回」は同じ会話内の言及であり、過去セッションの記憶ではなかった（本人の勘違いと判明済み）
