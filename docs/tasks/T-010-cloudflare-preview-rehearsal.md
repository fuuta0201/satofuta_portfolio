# T-010: Cloudflareの初回公開

| 項目 | 内容 |
| --- | --- |
| Status | done |
| Phase | P5 |
| Linked specs | `G-002`, `J-002`, `QR-001`〜`QR-006`, `D-004`, `ADR-020`, `ADR-021`, `R-005` |
| Depends on | `T-009` |
| Template role | project |
| Owner review | required — 各コミット候補、GitHubとCloudflareの設定、公開前の品質と復旧手順を確認する |
| Plan approval | approved |
| Review base | `828be46` |
| Review head | `eca8668` |

## 目的

刷新版を `main` に取り込み、Cloudflare Workersで初回公開する。本番の配信結果と今後の更新に使うビルド設定を記録する。

## Source context

- [プロジェクト台帳](../PROJECT.md) の品質要件、11節、`R-005`
- [T-009](T-009-release-preparation.md) の検証結果、[READMEの公開手順](../../README.md#cloudflareでの公開手順)

## Scope

### In scope

- Cloudflareのビルドで使うnpmのバージョンと、Worker Previewに必要なWrangler設定を整える。
- GitHub接続済みのWorkerで `main` を本番ブランチに設定する。Previewは `develop` だけに絞れる場合に有効にする。
- ローカルの品質チェックを通した刷新ブランチをPRで `main` にマージし、Cloudflareに初回デプロイする。公開後にHTTP、主要ページ、カスタム404、メタデータ、静的アセットを確認する。

### Non-goals

- 追加のPreview検証、隔離Workerでの復旧リハーサル、GitHub保護設定の変更、DNS変更、Netlifyのリダイレクト・停止。
- 課金、有料プランへの変更、コンテンツ改修、常設テスト基盤の追加。

## Implementation plan

1. `package.json` に `packageManager: npm@11.20.0` を指定し、`wrangler.jsonc` のトップレベルに空の `previews` を追加する。クリーンインストール、`SITE_URL` の有無での生成HTML、静的アセット配信をローカルで検証する。前回コミットで `self` と記録したT-009の参照は実際のSHA `828be46` に固定し、プロジェクトのハーネス検証を通す。
2. GitHub接続先とビルドの無効化を確認し、Workersの本番HTTPS URLを `SITE_URL` にしたローカルビルドを検証する。
3. PRを作成し、対象の先端を照合して `feature/site-renewal` を `main` にマージする。最初の配信をWranglerから行い、以後の更新に向けてWorkers Buildsの本番ビルドを有効にする。
4. 公開URLを確認し、コミットSHA、Workerのバージョンとデプロイ、確認結果を記録する。

### Commit checkpoints

1. `chore: Cloudflare Previewのビルド設定を整備` — npmとWranglerの設定、前タスクのレビュー参照、ローカル検証証拠。
2. `docs: Cloudflare初回公開の結果を記録` — GitHubとWorkers Buildsの実際の設定、マージ、本番配信の検証結果。

### Expected changes

- 第1コミットは `package.json`、`wrangler.jsonc`、`README.md` の設定説明、このタスク、`docs/PROJECT.md`、`docs/tasks/T-009-release-preparation.md`。
- 第2コミットはこのタスクと `docs/PROJECT.md`、`README.md` のPreview運用手順。実際の公開と保存済み設定を記録する。

### Red / Green / Refactor / Verify

- Red: 現行の manifest にCloudflareのnpm選択用 `packageManager` がなく、Wrangler設定に `previews` がない。実Previewと復旧の証拠がない。
- Green: 既存の静的配信構成でビルド環境を指定し、承認済みの検証環境で対象コミットを配信する。
- Refactor: READMEの手順を参照し、実行結果と未確認事項をこのタスクに置く。
- Verify: `npm ci`、`SITE_URL= npm run check`、本番HTTPSオリジンを使うビルド、Wranglerのローカル配信、ハーネス、独立レビュー。公開後に本番配信とWorkers Buildsの保存設定を確認する。

### Risks and recovery

- 接続直後やpushで意図しないブランチがデプロイされる可能性がある。接続手順を確認して対象と影響を提示し、現行Netlifyと本番ルートを使わない検証で始める。 [Workers Buildsのブランチ設定](https://developers.cloudflare.com/workers/ci-cd/builds/build-branches/)・[GitHub接続](https://developers.cloudflare.com/workers/ci-cd/builds/git-integration/github-integration/)
- 現行 `main` には旧版があるため、刷新版が `main` に入るまでCloudflareの本番ビルドを停止する。既存のNetlify設定により、`main` の更新がNetlifyにも反映される可能性がある。設定は変更せず、マージ後の状態を確認する。
- 初回公開はCloudflareに直前の正常デプロイがない。公開結果に問題があれば追加配信を止めて原因を確認する。正常版が揃った後の復旧手順はREADMEを使う。

## Approval gate

- Plan presented: yes
- Approved by: オーナー
- Approved at: 2026-12-13 JST
- Approval covers: T-010の計画と、第1チェックポイントのローカル設定、検証、独立レビュー。
- Separate approval still required for: 各コミット、push、PR作成、GitHub保護設定、Cloudflareアプリ連携と初回接続、Worker作成と配信・復旧操作、公開先決定、DNS・Netlify変更、課金、スコープ拡張。

## Acceptance criteria

- [x] npmのバージョンとWranglerのPreview設定が揃い、URLの有無に応じた成果物を再現できる。
- [x] 初回のWorker Previewでインデックス制御、主要ページ・404・アセットを確認できる。
- [x] Workers Buildsの接続・本番ブランチ・ビルド設定と、Previewを有効にした場合の対象を記録する。
- [x] 刷新版が `main` に入り、本番で主要ページ、カスタム404、静的アセット、公開URL依存のメタデータが配信される。
- [x] 各コミット候補とタスク全体が独立レビューを通過し、オーナー承認を記録する。

## Verification

| command / review | result | evidence / limitations |
| --- | --- | --- |
| GitHub API読み取り | pass | 2026-12-13。既定ブランチは `main`、先端 `c5a5ea4`。適用ルールなし、ブランチ保護なし、Actionsワークフローなし。`feature/site-renewal` の照会は404 |
| Netlify公開URLのHTTP確認 | pass | 2026-12-13。既存URLのHEAD応答はHTTP 200、`server: Netlify`。管理画面の設定は未確認 |
| `npm ci` と `SITE_URL= npm run check` | pass | 2026-12-13。クリーンな一時コピーでNode.js 26.13.1とnpm 11.20.0を確認。ロックファイルは同一。Prettier、ESLint、Astroの型チェック（17ファイル、診断0件）、3ページのビルドが成功。npm監査はT-009と同じ低1件・中4件を報告 |
| 公開URLの有無による生成HTMLの確認 | pass | 2026-12-13。空の `SITE_URL` で3ページにURL依存タグが出ないことを確認。検証用HTTPSオリジンでトップとWorksのcanonical・`og:url`、3ページの共有画像URL、404の `noindex, nofollow` を確認 |
| Wranglerのローカル配信 | pass | 2026-12-13。Wrangler 4.173.1の `dev --local` でトップ、Works、OGP、favicon、作品WebPにHTTP 200、`/works` に307、未知のパスにカスタム404を確認。環境制約でファイル変更の監視は無効。実Previewのデプロイとヘッダーは未検証 |
| ハーネスと差分検証 | pass | 2026-12-13。`python3 scripts/check_harness.py --mode project` と `git diff --check HEAD` が成功 |
| Cloudflareダッシュボードの読み取り | pass | 2026-12-13。サブドメインは `satofuta0201.workers.dev`。Workers & Pages一覧には別リポジトリのPagesプロジェクト1件のみで、`satofuta-portfolio` は未作成。WranglerのCLI認証は期限切れ |
| GitHubのチェックと連携状況の読み取り | pass | 2026-12-13。`main` のチェックとコミットステータスは0件。リポジトリのWebhookとデプロイ履歴は空。GitHub Appのインストール照会は401で、アプリ連携の権限は未確認 |
| Cloudflare初回Preview | pass | 2026-12-13 23:13 JST。コミット `8d61e81` のクリーンビルドをWrangler 4.173.1で配信。デプロイID `8417b2c5-1778-442b-b2c1-c0c99fffa206`。固定URLとブランチURLでトップ・WorksのHTTP 200と `X-Robots-Tag: noindex`、`/works` の307、カスタム404を確認。HTMLと参照アセット7件はローカル成果物と一致し、トップとWorksの `Set-Cookie` および公開URL依存のタグは未出力。通常のWorker URLはHTTP 404 |
| ログイン切り替え後のCloudflare Preview | pass | 2026-12-13 23:33 JST。コミット `8d61e81` の同じ成果物を `satofuta0201-a59.workers.dev` のアカウントへ配信。デプロイID `996fc95b-39fe-4648-92c7-d4e886dc8620`。各Preview URLでトップ・WorksのHTTP 200と `X-Robots-Tag: noindex`、`/works` の307、カスタム404、静的アセット7件の一致を確認。公開URL依存タグと `Set-Cookie` は未出力。通常のWorker URLはHTTP 404 |
| 公開GitHubへの刷新ブランチのpush | pass | 2026-12-13。GitHub APIで `feature/site-renewal` の先端 `8d61e81`、`main` の先端 `c5a5ea4`、刷新ブランチ先端のチェック0件を確認 |
| Workers Builds接続 | pass | 2026-12-14。オーナーがビルド無効の状態で接続。ダッシュボードで `fuuta0201/satofuta_portfolio` と本番ブランチ `main` を確認 |
| 未配信のWorkerバージョン | pass | 2026-12-14。PreviewのHTMLと一致する `8d61e81` の成果物をWranglerで登録。バージョンID `bb29c8b2-25e8-44b1-9237-575edd2c6f88`。バージョン1件、通常デプロイ0件、通常URLはHTTP 404。Version URLと既存PreviewはHTTP 200、`X-Robots-Tag: noindex` |
| 復旧リハーサル | not_applicable | 2026-12-14。初回公開では追加のPreview検証とともに、オーナーの指示で省略 |
| 本番URLでのローカルビルド | pass | 2026-12-14。コミット `8d61e81` の一時コピーで `npm ci --no-audit` と `SITE_URL=https://satofuta-portfolio.satofuta0201-a59.workers.dev npm run check` が成功。3ページの共有画像URLと、トップ・Worksのcanonicalおよび404の検索除外を確認 |
| 現行Netlifyプロジェクトの確認 | pass | 2026-12-14。ポートフォリオのプロジェクトに同じGitHubリポジトリが連携済み。マージ後に既存URLがHTTP 200を返し、刷新版のタイトルを確認 |
| PR作成とマージ | pass | 2026-12-14。PR #16をマージ。GitHubの `main` は `46281b56`。ツリーが検証済みの `8d61e81` に一致。NetlifyのPR Previewチェックは最終的に成功 |
| Cloudflare本番スモークテスト | pass | 2026-12-14 22:19 JSTに `46281b56` と同一ツリーの本番成果物を配信。デプロイ `289f673f-0b5d-4d9f-a6b9-4ddb0ef78f2f`、バージョン `0483a157-f257-4b47-a544-5399fa95216c` にトラフィック100%。トップとWorksはHTTP 200でcanonicalを確認。Worksへの307、カスタム404、7件のアセットの一致を確認 |
| Workers Buildsの継続設定 | pass | 2026-12-14。設定画面を開き直し、Productionで `main`、自動ビルド有効、`npm ci && npm run check`、`npx wrangler deploy`、`SKIP_DEPENDENCY_INSTALL=1`、本番 `SITE_URL`、Build cacheオフを確認。Previews Baseで自動ビルドオフを確認。初回はWranglerで配信済みで、設定後の新規pushによる自動ビルドは未実行 |

## Independent review

- Reviewer context: fresh / no implementation conversation
- Review range: `828be46..eca8668` + remaining uncommitted diff
- Verdict: pass
- Findings: READMEとプロジェクト台帳のPreview手順を保存済みの運用に合わせた。
- Re-review: 2026-12-14。第2チェックポイントの対象は `8d61e81` と当時の未コミット差分、タスク全体は `828be46..8d61e81` と当時の未コミット差分。両方で残存指摘なし。GitHubのマージと本番成果物のツリー、本番とPreviewの応答・メタデータ・アセット7件、書式、差分、ハーネスを再確認。設定後の自動ビルドと旧Netlify閉鎖は未確認。

## Owner review

- Required: yes
- Reason: 各コミット候補に加え、外部操作の対象、公開前の品質と復旧手順を確認する。
- Result: approved
- 2026-12-14にオーナーが継続設定の保存を報告し、初回公開の記録を完了してローカルにコミットすることを承認した。

### Commit review log

| checkpoint | candidate base | independent review | owner result | commit |
| --- | --- | --- | --- | --- |
| `chore: Cloudflare Previewのビルド設定を整備` | `828be46` | pass | approved | `8d61e81` |
| `docs: Cloudflare初回公開の結果を記録` | `8d61e81` | pass | approved | `eca8668` |

## Decisions and discoveries

- 最初のPreviewでは `satofuta0201.workers.dev` のアカウントを使用した。その後、オーナーの指示で `satofuta0201-a59.workers.dev` のアカウントに切り替え、本番は同アカウントのWorkerで配信した。
- 既存のnpm監査指摘の詳細とローカル検証の証拠はT-009に記録済み。公開前の判断は本タスクで記録する。
- 2026-12-13の第1チェックポイントの独立レビューは、HEAD `828be46` と追跡外を含む未コミット差分が対象。T-009のレビュー範囲の表記を明確にし、再レビューは `pass`、残存指摘なし。実際のWorkers Buildsによるnpmの選択、PreviewのHTTPヘッダー、GitHubチェック、復旧は未検証。
- 2026-12-13にオーナーが第1チェックポイントのローカルコミットを承認した。
- 2026-12-14にオーナーが方針を変更し、初回の追加Preview検証と復旧リハーサルを省略して、`feature/site-renewal` の `main` へのマージとCloudflare初回デプロイを指示した。本番は `main`。Previewは `develop` だけに限定できる場合に有効にする。
- 2026-12-14にオーナーがPR作成を承認し、[PR #16](https://github.com/fuuta0201/satofuta_portfolio/pull/16) を作成・マージした。初回は本番URLを使った検証済みの静的成果物をWranglerから配信した。CloudflareのUI変更は以後オーナーが操作し、エージェントは画面と結果の読み取りを担当する。
- 2026-12-13にオーナーがWranglerの認証更新と初回Previewの配信を承認した。最初のOAuthスコープではPreview APIが403を返した。Workers Scriptsの書き込みスコープで認証し直し、対象Workerの初回Previewを作成した。 [固定デプロイ](https://8417b2c5-satofuta-portfolio.satofuta0201.workers.dev/)・[ブランチPreview](https://feature-site-renewal-satofuta-portfolio.satofuta0201.workers.dev/)
- 2026-12-13にオーナーが `feature/site-renewal` のpushと、`fuuta0201/satofuta_portfolio` だけを既存Workerへ接続することを承認した。接続確定前に本番ビルドが始まらないことを確認する条件付き。push後、Cloudflareダッシュボードで対象Workerに本番バージョンやデプロイがないことを確認した。
- GitHub認証後に接続ボタンが無効だった。新アカウントのWorkerに `wrangler versions upload` で未配信バージョンを追加すると、接続フォームを開けるようになった。 [Wranglerのバージョン操作](https://developers.cloudflare.com/workers/wrangler/commands/workers/)
- 2026-12-13にオーナーがCloudflareへのGitHubログインでの入り直しとPreviewの再配信を依頼した。以前のWrangler認証は新しいアカウントで使えなかったため、再認証し、ダッシュボードとCLIで対象が一致することを確認した。以後のPreview検証は新しいURLを使用する。切り替え前の固定URLへの確認は接続タイムアウトだった。以前のアカウントで予定していたバージョン追加は実施しなかった。 [新しい固定デプロイ](https://996fc95b-satofuta-portfolio.satofuta0201-a59.workers.dev/)・[新しいブランチPreview](https://feature-site-renewal-satofuta-portfolio.satofuta0201-a59.workers.dev/)

## Handoff

- Completed: GitHub接続、PR #16のマージ、Cloudflare初回配信、公開後のHTTP確認、Workers Builds設定の保存確認、公開記録のレビュー。
- Remaining: Netlifyの閉鎖・削除はオーナーが別途行う予定で、実施は未確認。
- Next action: 次回の `main` 更新で自動配信の実行結果を確認する。
