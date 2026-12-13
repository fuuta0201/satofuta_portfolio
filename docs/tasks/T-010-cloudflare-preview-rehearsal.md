# T-010: Cloudflareの初回接続と公開前リハーサル

| 項目 | 内容 |
| --- | --- |
| Status | in_progress |
| Phase | P5 |
| Linked specs | `G-002`, `J-002`, `QR-001`〜`QR-006`, `D-004`, `ADR-020`, `ADR-021`, `R-005` |
| Depends on | `T-009` |
| Template role | project |
| Owner review | required — 各コミット候補、GitHubとCloudflareの設定、公開前の品質と復旧手順を確認する |
| Plan approval | approved |
| Review base | `828be46` |
| Review head | pending |

## 目的

刷新版をCloudflare Worker Previewで検証し、GitHubのマージ前チェックとCloudflareの復旧手順を確認する。公開先、切り替え、Netlifyの扱いを承認できるよう、観測結果と未確認事項を残す。

## Source context

- [プロジェクト台帳](../PROJECT.md) の品質要件、11節、`R-005`
- [T-009](T-009-release-preparation.md) の検証結果、[READMEの公開手順](../../README.md#cloudflareでの公開手順)

## Scope

### In scope

- Cloudflareのビルドで使うnpmのバージョンと、Worker Previewに必要なWrangler設定を整える。
- 承認後にGitHubの接続先とCloudflareアカウント、Worker、権限、無料枠、ビルド対象ブランチを確認する。必要な接続・Preview起動・マージ条件の変更は操作単位で承認を得る。
- 対象コミットのPreviewでHTTP応答、静的アセット、メタデータ、主要導線、アクセシビリティ、レスポンシブ表示、モーションとプライバシーを確認する。
- 公開候補を隔離された検証用Workerで試し、正常版を含む2つのバージョンでロールバックを試す。既存依存のnpm監査結果を公開前に評価し、必要な修正があれば計画を提示する。
- 公開候補のURL、現行Netlify設定の確認結果、切り替えと復旧の手順を後続の公開判断に引き継ぐ。

### Non-goals

- 本番向けの `main` マージ、本番初回デプロイ、公開URLの確定、DNS変更、Netlifyのリダイレクト・停止。
- 課金、有料プランへの変更、コンテンツ改修、常設テスト基盤の追加。

## Implementation plan

1. `package.json` に `packageManager: npm@11.20.0` を指定し、`wrangler.jsonc` のトップレベルに空の `previews` を追加する。クリーンインストール、`SITE_URL` の有無での生成HTML、静的アセット配信をローカルで検証する。前回コミットで `self` と記録したT-009の参照は実際のSHA `828be46` に固定し、プロジェクトのハーネス検証を通す。
2. 第1コミット後、CloudflareとGitHubの接続状態を読み取りで確認する。初回の接続操作が選択中の本番ブランチを即時デプロイするか確認する。現在の `main` は旧版なので、Previewの経路を安全に分離できる設定が確認できた段階で、対象アカウント、Worker名、ブランチ、操作順を提示して承認を得る。分離できなければ本番リリースを伴う手順の承認まで停止する。
3. 承認済みのpush・接続で `feature/site-renewal` のPreviewを作成し、READMEのスモークテストを実施する。Cloudflareのチェックが対象コミットに作成されることを確認し、そのチェックを `main` へのマージ条件に使えるかを検証する。チェック名と出所を確認してから設定変更を提示する。チェックが要件を満たせない場合は、別の品質チェックを導入する計画を先に承認してもらう。
4. 承認済みの検証用Workerで公開候補をスモークテストし、正常版への復旧とバージョン切り替え時のアセット取得を確認する。主要導線を現行主要ブラウザーと利用可能な実機で確認し、未検証の対象と公開判断への影響を記録する。使用したコミット、デプロイURL、バージョンID、時刻、既存依存の監査判断を記録し、切り替えの判断材料をまとめる。

### Commit checkpoints

1. `chore: Cloudflare Previewのビルド設定を整備` — npmとWranglerの設定、前タスクのレビュー参照、ローカル検証証拠。
2. `docs: Cloudflareの公開前リハーサル結果を記録` — Preview、マージ前チェック、ロールバックの証拠と後続の公開判断。別途承認した外部操作の結果を記録する。

### Expected changes

- 第1コミットは `package.json`、`wrangler.jsonc`、`README.md` の設定説明、このタスク、`docs/PROJECT.md`、`docs/tasks/T-009-release-preparation.md`。
- 第2コミットはこのタスクと `docs/PROJECT.md`。設定変更や追加の修正が必要になった場合は計画を更新する。

### Red / Green / Refactor / Verify

- Red: 現行の manifest にCloudflareのnpm選択用 `packageManager` がなく、Wrangler設定に `previews` がない。実Previewと復旧の証拠がない。
- Green: 既存の静的配信構成でビルド環境を指定し、承認済みの検証環境で対象コミットを配信する。
- Refactor: READMEの手順を参照し、実行結果と未確認事項をこのタスクに置く。
- Verify: `npm ci`、`SITE_URL= npm run check`、検証用のHTTPSオリジンを使うビルド、Wranglerのローカル配信、ハーネス、独立レビュー。外部操作承認後にPreview、マージ条件、復旧を実地確認する。

### Risks and recovery

- 接続直後やpushで意図しないブランチがデプロイされる可能性がある。接続手順を確認して対象と影響を提示し、現行Netlifyと本番ルートを使わない検証で始める。 [Workers Buildsのブランチ設定](https://developers.cloudflare.com/workers/ci-cd/builds/build-branches/)・[GitHub接続](https://developers.cloudflare.com/workers/ci-cd/builds/git-integration/github-integration/)
- Previewが検索対象になる場合や、必要なチェックがGitHubに届かない場合は、原因の確認と再検証を行い、後続の本番マージを保留する。
- 復旧時のバージョン間でアセット参照がずれる可能性がある。隔離されたWorkerで新旧のバージョンIDと応答を記録し、ロールバック後にHTML・CSS・画像を再取得する。 [Cloudflareのロールバック](https://developers.cloudflare.com/workers/versions-and-deployments/rollbacks/)

## Approval gate

- Plan presented: yes
- Approved by: オーナー
- Approved at: 2026-12-13 JST
- Approval covers: T-010の計画と、第1チェックポイントのローカル設定、検証、独立レビュー。
- Separate approval still required for: 各コミット、push、PR作成、GitHub保護設定、Cloudflareアプリ連携と初回接続、Worker作成と配信・復旧操作、公開先決定、DNS・Netlify変更、課金、スコープ拡張。

## Acceptance criteria

- [x] npmのバージョンとWranglerのPreview設定が揃い、URLの有無に応じた成果物を再現できる。
- [ ] 対象コミットのWorker Previewでインデックス制御、主要ページ・404・アセット、品質チェック結果を確認できる。
- [ ] GitHubのマージ前チェックの出所と適用条件、Cloudflareの接続・配信設定を記録する。
- [ ] 検証用Workerで公開候補のスモークテストと正常版への復旧を確認し、未確認項目と公開判断を引き継ぐ。
- [ ] 各コミット候補とタスク全体が独立レビューを通過し、オーナー承認を記録する。

## Verification

| command / review | result | evidence / limitations |
| --- | --- | --- |
| GitHub API読み取り | pass | 2026-12-13。既定ブランチは `main`、先端 `c5a5ea4`。適用ルールなし、ブランチ保護なし、Actionsワークフローなし。`feature/site-renewal` の照会は404 |
| Netlify公開URLのHTTP確認 | pass | 2026-12-13。既存URLのHEAD応答はHTTP 200、`server: Netlify`。管理画面の設定は未確認 |
| `npm ci` と `SITE_URL= npm run check` | pass | 2026-12-13。クリーンな一時コピーでNode.js 26.13.1とnpm 11.20.0を確認。ロックファイルは同一。Prettier、ESLint、Astroの型チェック（17ファイル、診断0件）、3ページのビルドが成功。npm監査はT-009と同じ低1件・中4件を報告 |
| 公開URLの有無による生成HTMLの確認 | pass | 2026-12-13。空の `SITE_URL` で3ページにURL依存タグが出ないことを確認。検証用HTTPSオリジンでトップとWorksのcanonical・`og:url`、3ページの共有画像URL、404の `noindex, nofollow` を確認 |
| Wranglerのローカル配信 | pass | 2026-12-13。Wrangler 4.173.1の `dev --local` でトップ、Works、OGP、favicon、作品WebPにHTTP 200、`/works` に307、未知のパスにカスタム404を確認。環境制約でファイル変更の監視は無効。実Previewのデプロイとヘッダーは未検証 |
| ハーネスと差分検証 | pass | 2026-12-13。`python3 scripts/check_harness.py --mode project` と `git diff --check HEAD` が成功 |
| Cloudflare Preview／復旧リハーサル | not_run | 接続と配信操作の承認後に実施 |

## Independent review

- Reviewer context: fresh / no implementation conversation
- Review range: pending
- Verdict: not_run
- Findings: pending
- Re-review: pending

## Owner review

- Required: yes
- Reason: 各コミット候補に加え、外部操作の対象、公開前の品質と復旧手順を確認する。
- Result: pending

### Commit review log

| checkpoint | candidate base | independent review | owner result | commit |
| --- | --- | --- | --- | --- |
| `chore: Cloudflare Previewのビルド設定を整備` | `828be46` | pass | approved | self |
| `docs: Cloudflareの公開前リハーサル結果を記録` | pending | not_run | pending | pending |

## Decisions and discoveries

- Cloudflareのアカウント、対象Worker、GitHubアプリの接続状態は未確認。初回接続を承認する前に対象を確定する。
- 既存のnpm監査指摘の詳細とローカル検証の証拠はT-009に記録済み。公開前の判断は本タスクで記録する。
- 2026-12-13の第1チェックポイントの独立レビューは、HEAD `828be46` と追跡外を含む未コミット差分が対象。T-009のレビュー範囲の表記を明確にし、再レビューは `pass`、残存指摘なし。実際のWorkers Buildsによるnpmの選択、PreviewのHTTPヘッダー、GitHubチェック、復旧は未検証。
- 2026-12-13にオーナーが第1チェックポイントのローカルコミットを承認した。

## Handoff

- Completed: 第1チェックポイントの設定変更、ローカル検証、独立レビューとオーナー承認。
- Remaining: 接続先と初回ビルド条件の確認、個別に承認された外部操作と検証。
- Next action: CloudflareとGitHubの設定を読み取りで確認し、必要な外部操作の対象と影響を提示する。
