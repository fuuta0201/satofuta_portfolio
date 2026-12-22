# T-011: Node.js 26.15.1へのセキュリティ更新と本番配信

| 項目 | 内容 |
| --- | --- |
| Status | done |
| Phase | P5 |
| Linked specs | `G-002`, `J-002`, `QR-003`, `QR-004`, `D-004`, `ADR-018`, `ADR-020`, `ADR-021`, `ADR-022` |
| Depends on | `T-010` |
| Template role | project |
| Owner review | required — 各コミット候補と本番配信の対象・影響・復旧手順を確認する |
| Plan approval | approved |
| Review base | `a6368526a108cd83047bec108bd35d7a4e159986` |
| Review head | `ba2026446181e147c796500dd89227f0c5a15ab4` |

## 目的

ローカルとCloudflare Workers Buildsのビルド環境を、`JSON.parse()` の脆弱性が修正されたNode.js 26.15.1 LTSへ更新する。更新後の環境で検証した静的サイトを本番配信し、ビルドログと公開結果を記録する。

## Source context

- [プロジェクト台帳](../PROJECT.md) の技術選定、品質要件、公開手順と [T-010](T-010-cloudflare-preview-rehearsal.md) の公開記録
- [Node.jsのセキュリティ告知](https://nodejs.org/ja/blog/vulnerability/december-2026-json-parse-vulnerability)、[26.15.1 LTSのリリース情報](https://nodejs.org/ja/blog/release/v26.15.1)、[Workers Buildsのバージョン指定](https://developers.cloudflare.com/workers/ci-cd/builds/build-image/)

## Scope

### In scope

- Node.jsの固定値とドキュメント、ローカルでのクリーンインストールと既存の品質チェック、独立レビュー。
- GitHubの `main` を対象に既存のPR経由で更新し、Cloudflareの `satofuta-portfolio` で自動ビルドと本番配信を確認する。

### Non-goals

- npmやアプリケーション依存の更新、サイトの機能・表示変更、DNS・Netlify・Preview・Cloudflareの配信構成の変更。

## Implementation plan

1. Node.js公式配布の26.15.1を使い、`.node-version`、`package.json` と `package-lock.json` のルート `engines.node` をそろえる。npmは `11.20.0` を使い、READMEの利用手順とプロジェクト台帳の現行仕様を更新する。
2. クリーンな環境で `node --version`、`npm --version`、`npm ci`、本番オリジンでの `npm run check` を確認する。ロック済み依存に差分がないことと、生成ページと静的アセットを確認する。T-010の `self` 参照を確定済みコミット `eca8668` に更新し、ハーネス検証と独立レビューを実施する。
3. オーナーレビュー後にコミットする。承認を得た上でGitHubのPRを用意する。マージ前にCloudflareの本番ブランチ、ビルド設定、現在の正常バージョンとロールバック経路を読み取りで確認する。マージで起動する本番配信をオーナー承認後に実施する。
4. Workers Buildsのログで対象コミットと実際のNode.js・npm、ビルド・デプロイの成功を確認する。本番URLでトップ、Works、リダイレクト、カスタム404、正規URLと共有画像、HTMLが参照する静的アセットを確認し、公開結果を記録する。

### Commit checkpoints

1. `fix: Node.jsを26.15.1 LTSに更新` — ローカル・ビルド設定、現行仕様、ローカル検証記録。
2. `docs: Node.js更新の本番配信結果を記録` — 対象コミット、実際のビルド環境とデプロイ、公開確認とタスク完了記録。

### Expected changes

- 第1コミットは `.node-version`、`package.json`、`package-lock.json`、`README.md`、`docs/PROJECT.md`、このタスクと `docs/tasks/T-010-cloudflare-preview-rehearsal.md` の確定済みコミット参照。
- 第2コミットは `docs/PROJECT.md` とこのタスク。

### Red / Green / Refactor / Verify

- Red: ローカルの `node -v` とリポジトリの3か所の固定値は26.13.1。
- Green: ローカルとWorkers Buildsで、修正済みの26.15.1を選択する。
- Refactor: 現行仕様、利用者向け手順、実行結果を各正本に記録する。
- Verify: バージョン照合、`npm ci`、本番設定での `npm run check`、`python3 scripts/check_harness.py --mode project`、`git diff --check HEAD`、独立レビュー、Workers Buildsログ、本番スモークテスト。

### Risks and recovery

- Workers Buildsが指定バージョンを取得できない場合やビルド設定が変わっていた場合は、ログや設定を確認し、現在の配信を維持したまま原因を特定する。設定変更が必要な場合は対象と影響を提示して承認を得る。
- 公開後に問題が発生した場合は、承認を得てCloudflareの直前正常バージョンの静的成果物にロールバックし、公開URLを再確認する。次のビルドでも修正済みNode.jsを使う。 [ロールバック手順](https://developers.cloudflare.com/workers/versions-and-deployments/rollbacks/)

## Approval gate

- Plan presented: yes
- Approved by: オーナー（会話で `ok`）
- Approved at: 2026-12-22 JST
- Approval covers: T-011の計画と第1チェックポイントのローカル実装、検証、独立レビュー。
- Separate approval still required for: 各コミット、ブランチ作成、push、PR操作、本番マージと自動デプロイ、外部設定変更または復旧操作。

## Acceptance criteria

- [x] リポジトリのNode.js指定が26.15.1にそろい、依存解決を保ったクリーンインストールと品質チェックが成功する。
- [x] 本番 `main` の対象コミットをWorkers BuildsがNode.js 26.15.1でビルドし、Cloudflareへ自動配信する。
- [x] 本番スモークテストが成功し、コミットSHA、ビルド・デプロイ識別子、確認結果を記録する。

## Verification

| command / review | result | evidence / limitations |
| --- | --- | --- |
| 現行のNode.jsと公開先 | pass | 2026-12-22。ローカルはNode.js `v26.13.1` とnpm `11.20.0`。Cloudflare本番トップは200、旧Netlify URLは404。 |
| 更新バージョン、`npm ci`、本番設定での `npm run check` | pass | 2026-12-22。公式配布アーカイブのSHA-256を照合し、一時ディレクトリでNode.js `v26.15.1`、npm `11.20.0`、クリーンインストールを確認。既存の書式・lint、Astroの型チェック（17ファイル、診断0件）、静的3ページのビルドが成功。npm監査は低1件・中5件を報告。 |
| 依存と生成成果物の照合 | pass | 2026-12-22。manifestとlockfileのルート `engines.node` 以外の内容はHEADと一致。トップとWorksのcanonicalと `og:url`、3ページの共有画像URL、404の検索除外、参照アセット7件を確認した。 |
| `python3 scripts/check_harness.py --mode project`、`git diff --check HEAD` | pass | 2026-12-22。計画時はT-010の `self` 参照が現在のHEADとの不一致を起こした。確定済みの `eca8668` を記録した後に両チェックが成功。 |
| GitHubのPRとWorkers Builds | pass | 2026-12-22 22:20 JSTに [PR #18](https://github.com/fuuta0201/satofuta_portfolio/pull/18) を `main` へマージ。`1b58586bce61de4f8078bc5cb17ea5daec30afeb` のツリーはレビュー済みの `7f56645` と一致し、`.node-version` は `26.15.1`。22:21:53 JSTに [Workers Builds](https://github.com/fuuta0201/satofuta_portfolio/runs/157680947759) が成功。ビルドID `08c874d2-7d71-4da9-8782-5e4ac0d104d3`、Workerバージョン `49204eb3-275d-4991-b4da-9f386704605e`。直前の正常ビルドが報告したバージョンは `26cb2875-7a08-4c90-8cd1-b8eda540c671`。 |
| 本番スモークテスト | pass | ビルド成功後にトップと `/works/` の200、`/works` の307、未知のパスのカスタム404を確認。正規URL、OGP、404の検索除外を確認し、HTML3ページと参照アセット7件がローカル成果物と一致した。 |
| Cloudflareビルドログ | pass | オーナー提供の対象ビルドのログを確認。13:21:01 UTCにNode.js 26.15.1とnpm 11.20.0を検出し、Node.js 26.15.1を導入。`npm ci && npm run check`で書式・lint・Astro診断0件・静的3ページのビルドに成功。13:21:50 UTCに `npx wrangler deploy`（Wrangler 4.176.2）がバージョン `49204eb3-275d-4991-b4da-9f386704605e` を配信し、GitHubのチェック出力とも一致した。npm監査は低1件・中5件。デプロイメント一覧はCloudflare APIの認証切れで未確認。 |

## Independent review

- Reviewer context: fresh / no implementation conversation
- Review range: `a6368526a108cd83047bec108bd35d7a4e159986..ba2026446181e147c796500dd89227f0c5a15ab4` + remaining uncommitted diff
- Verdict: pass_with_non_blocking_findings
- Findings: 2026-12-22。第2チェックポイントとタスク全体で、PRのマージとツリー、ビルドログ、GitHubチェック、本番応答と成果物を照合し、公開結果に阻害指摘なし。技術選定表の時点と配信記録に使うCloudflareの識別子の説明に軽微な指摘があった。
- Re-review: 技術選定表に選定時点を明記し、READMEの公開手順に沿って公開版のWorkerバージョンIDを記録した理由を追記。文書の明確化後にハーネスと両レビュー範囲の差分検証を再実行した。

## Owner review

- Required: yes
- Reason: 各コミット候補と、本番への変更および復旧手順を確認する。
- Result: approved
- 2026-12-22にオーナーが第1チェックポイントの差分・検証・独立レビューの提示後、ローカルブランチ `fix/node-26.15.1` の作成とコミットを承認した。
- 2026-12-22にオーナーが、変更ブランチのpush、PR作成、作成直後の `main` へのマージと本番配信を承認した。
- 2026-12-22にオーナーが、実行環境・配信版の記録とレビュー結果の提示後、第2チェックポイントの2ファイルのローカルコミットを承認した。
- 2026-12-22にオーナーが、完了記録を共有するための参照修正コミット、変更ブランチのpush、共有PRの作成と `main` へのマージ、自動ビルドの確認を承認した。

### Commit review log

| checkpoint | candidate base | independent review | owner result | commit |
| --- | --- | --- | --- | --- |
| `fix: Node.jsを26.15.1 LTSに更新` | `a6368526a108cd83047bec108bd35d7a4e159986` | pass | approved | `7f56645149d81c405e5de28afd60e5be7cd94617` |
| `docs: Node.js更新の本番配信結果を記録` | `7f56645149d81c405e5de28afd60e5be7cd94617` | pass_with_non_blocking_findings | approved | `ba2026446181e147c796500dd89227f0c5a15ab4` |

## Decisions and discoveries

- Astroのビルド成果物はCloudflare Workers Static Assetsで配信する。Node.jsの更新対象はローカルとWorkers Buildsのビルド環境。
- Node.js 26.15.1の公式配布版にはnpm 11.21.3が同梱されている。READMEにnpm 11.20.0の選択手順を追加し、ローカル検証をWorkers Buildsのnpm指定とそろえた。
- [READMEの公開手順](../../README.md#preview本番のスモークテスト) に従い、公開版のデプロイ識別子にはGitHubチェックとWranglerのデプロイログが一致して示すCloudflareのバージョンIDを記録した。
- 2026-12-22の第1チェックポイントの独立レビューは、記録された候補ベースと追跡外を含む差分7ファイルが対象。依存グラフ、旧タスクのコミット参照、ハーネス、差分、検証ログ、生成成果物を照合し、指摘なし。Cloudflareでのビルド・配信は公開時に確認する。
- オーナーの依頼により、完了記録を `main` へ共有する前に、レビュー範囲と第2チェックポイントの `self` を確定済みSHAに固定する。公開時の追加変更は履歴参照、ログの出典表記、レビュー記録に限る。確認はハーネス、差分、独立レビュー、マージ後のWorkers Buildsで行う。
- 共有前の独立レビューは `pass_with_non_blocking_findings`。公開文書のログ出典から管理画面への直接リンクを外した。確定SHAを `main` の履歴に残すため、共有PRはマージコミット方式で取り込む。

## Handoff

- Completed: Node.jsの更新を `main` に取り込み、Cloudflareで実際のビルド環境と本番配信を確認し、公開記録のレビューとローカルコミットを完了した。
- Remaining: なし。
- Next action: なし。
