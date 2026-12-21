# 作業レジスタ＋漏れ検知フック仕様

## 目的

受けたタスクが「言っただけで始まらない」「始まったまま止まる」「yoshi 待ちのまま放置される」ことを、文章の約束ではなく機械検知で防ぐ。

## データ

| 項目 | 内容 |
| --- | --- |
| 正本 | `~/workspace/goals/goal-103/hidden_files/work-register.json` |
| 形式 | `version` と `items[]`（各 item: `id` / `title` / `status` / `updated_at` / `note`） |
| ステータス | `announced`（受けた直後）/ `started`（着手済み）/ `queued`（順番待ち）/ `waiting_yoshi`（yoshi の判断・承認・操作待ち）/ `done`（完了） |

## ルール

1. 受けたタスクは、その場のターンでレジスタに登録する（登録しないまま「次はXを進める」とだけ言わない）
2. 状態が変わるたびに `status` と `updated_at` を更新する
3. 完了したら同じターンで `done` にする
4. yoshi 待ちになったら、その時点で主チャットへ知らせる（棚卸しまで黙って置かない）

## 検知（leak-guard フック）

| 項目 | 内容 |
| --- | --- |
| 間隔 | 10分ごとにレジスタをポーリング |
| 起こす条件 | `announced` のまま 30分超 / `started` のまま 24時間超の停滞 / `waiting_yoshi` のまま 48時間超 |
| 動作 | 条件に当たった item を検知してエージェントを起こし、主チャットへ報告させる |

## 日次棚卸し

| 項目 | 内容 |
| --- | --- |
| ジョブ | `daily-open-work-inventory` cron、毎日 08:00 JST |
| 動作 | 追跡項目（Goals / tracking）とレジスタを突合し、未完了の全量リストを報告する |
