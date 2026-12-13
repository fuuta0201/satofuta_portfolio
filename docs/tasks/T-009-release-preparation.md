# T-009: 公開前のsystem verificationとrelease準備

| 項目 | 内容 |
| --- | --- |
| Status | in_progress |
| Phase | P5 |
| Linked specs | `G-002`, `G-003`, `J-001`, `J-002`, `FR-001`, `FR-002`, `FR-005`, `FR-009`〜`FR-011`, `QR-001`〜`QR-006`, `D-004`, `UI-001`〜`UI-007` |
| Depends on | `T-005`, `T-006`, `T-008` |
| Template role | project |
| Owner review | required — 公開metadata、brand asset、release手順と全commit候補を確認するため |
| Plan approval | approved |
| Review base | `205f023` |
| Review head | pending |

## 目的

公開前のstatic siteをsystemとして検証し、production URLが未確定でも誤ったcanonicalを出さないmetadata境界、brandに沿ったrelease asset、再現可能なPreview／production確認手順を整える。

## Source context

- `docs/PROJECT.md`の`G-002`、`QR-001`〜`QR-006`、8節、10節、11節、`R-005`
- `docs/tasks/T-005-application-foundation.md`、`T-006-home-page-vertical-slice.md`、`T-008-works-page.md`

## Scope

### In scope

- 1200×630のOGP PNGと、再生成可能なcode-native SVG sourceを現在のvisual directionで作成する。
- title、description、Open Graph、Twitter Card、theme colorを共通layoutから出力する。
- production URLが設定された場合だけcanonical、`og:url`、絶対OGP URLを出力する境界を設ける。
- favicon、route別title／description、生成HTML、static assetを検証する。
- READMEの画像形式を現行WebP contractへ修正し、clean install／build、route、media、link、404、client JavaScript、privacy境界のrelease確認手順を整える。
- Cloudflare Workers BuildsのPreview／production build設定、smoke test、rollback checklistを文書化する。

### Non-goals

- Cloudflare／GitHub／Netlifyの外部設定、deploy、push、domain／DNS変更を行わない。
- production URL、canonicalの実値、Netlifyのredirect／archive／保持期間を確定しない。
- analytics、tracking、runtime secret、CMS、管理画面を追加しない。
- E2E、unit、interaction、Lighthouse等の常設test layerを追加しない。
- profile写真等の新しい素材をownerへ依頼しない。

### OGP asset brief

- 用途／枚数: SNS等でportfolioを共有するときのpreview画像1枚。
- 寸法／format: 1200×630を制作寸法かつ最低解像度とするopaque PNG。編集可能なSVG sourceを同じ変更単位で保持する。
- crop／背景: 1200×630のcanvas全体を使用し、配信時のcropは行わない。背景は承認済みlight surface `#f7f7f4`で、透過を使わない。主要文字と図形はsafe area内へ収める。
- 権利条件: 第三者の写真、font file、logo等を取り込まず、承認済みdesign tokenとcode-nativeな図形／文字だけで構成する。
- 代替text: 本文内に表示する画像ではないためHTMLの`alt`属性は持たせず、`og:image:alt`と`twitter:image:alt`へ「Futa Sato — Web Frontend Engineer」を設定する。
- Owner review: visual、文言、上記制作条件を第1 checkpointのcommit前review対象とする。

## Implementation plan

1. OGP assetと共通metadataを実装し、production URL未設定時の安全な出力とroute別metadataを検証する。
2. 現行contractに合わせてREADMEを修正し、local system verificationとCloudflare release前後の確認／rollback手順を文書化する。

### Commit checkpoints

1. `fix: 公開metadataとrelease assetsを整備` — OGP、favicon、route metadata、production URL境界を独立して成立させる。
2. `docs: release検証と更新手順を整備` — 現行asset contract、system verification、Preview／production、smoke／rollback手順を再現可能にする。

### Expected changes

- `src/layouts/BaseLayout.astro`、`src/pages/*.astro`、必要なmetadata設定
- `design/assets/og-image.svg`、`public/og-image.png`、`public/favicon.svg`
- `README.md`
- `docs/PROJECT.md`、`docs/tasks/T-009-release-preparation.md`

### Red / Green / Refactor / Verify

- Red: 共通layoutはdescriptionとfaviconだけで、OGP／Twitter Card／theme color／canonical境界がなく、READMEの画像形式もPNGのまま古い。
- Green: code-native OGPと共通metadataを追加し、production URL未設定時は誤った絶対URLを出さず、release確認手順を現行実装へ合わせる。
- Refactor: route固有値と共通metadata生成を分離し、公開URLの確定を外部release taskまで遅延できる単純な境界にする。
- Verify: `npm run check`、生成HTML／PNG寸法／favicon／route／link／client script／privacy contract確認、`npm ci`相当のlockfile整合、harness validation、独立review。

### Risks and recovery

- Risk: production URL未確定の段階でcanonicalや絶対OGP URLへ暫定値を入れ、公開後に誤ったURLが残る。
- Recovery / rollback: `Astro.site`がないbuildではURL依存tagを出さず、URL確定後の別checkpointで設定・生成HTMLを再確認する。
- Risk: OGP visualがサイト本体のbrandと一致しない、またはSNS上で文字が切れる。
- Recovery / rollback: 1200×630のsafe area内へ主要文字を置き、編集可能なSVG sourceからPNGを再生成する。
- Risk: release手順が外部serviceの現行UIや権限を推測して誤る。
- Recovery / rollback: repositoryで確定できるbuild contractと確認項目だけを文書化し、外部操作はT-010で公式情報と実環境を確認して別承認する。

## Approval gate

- Plan presented: yes
- Approved by: owner
- Approved at: 2026-12-11 JST
- Approval covers: 2つのcommit checkpoint、code-native OGP、共通metadataとproduction URL境界、local system verification、release手順文書、軽量品質gate、独立review
- Separate approval still required for: 各commit、push、deploy、外部サービス変更、production URL／cutover判断、破壊操作、課金、scope拡張

承認前はapplication code、test、dependency、configurationを変更しない。承認後は、このtaskで合意したscope内を追加確認なしで実装・検証・独立reviewまで進める。

## Acceptance criteria

- [x] 1200×630のOGP PNGが現在のvisual directionと一貫し、編集可能なsourceから再生成できる。
- [x] `/`、`/works`、`/404.html`がroute固有のtitle／descriptionと共通OGP／Twitter Card／theme colorを持つ。
- [x] production URL未設定時は誤ったcanonical、`og:url`、絶対OGP URLを出さず、設定後に同じlayoutから出力できる。
- [x] faviconとOGPのfile存在、形式、寸法、生成HTML参照を機械的に確認できる。
- [ ] READMEとrelease手順がWebP、local verification、Cloudflare Preview／production、smoke、rollbackの現行contractを説明する。
- [x] analytics、tracking、個人メール、runtime secret、新しい常設test layerを追加していない。
- [ ] 各checkpointとtask全体が独立reviewを通過し、owner reviewが完了する。

## Verification

| command / review | result | evidence / limitations |
| --- | --- | --- |
| `SITE_URL= npm run check` | pass | 2026-12-13。Prettier、ESLint、`astro check`（17ファイル、診断0件）、3ページの本番用ビルドが成功 |
| メタデータ検証 | pass | 2026-12-13。URL未設定では3ページにURL依存タグが出ない。検証用オリジンと氏名・肩書き・紹介文を変更した一時コピーで、3ページの絶対OGP URLとメタデータへのプロフィール反映を確認。トップとWorksにcanonical、404に `noindex, nofollow` が出る |
| `SITE_URL` 設定の検証 | pass | 2026-12-13。空値とHTTP(S)オリジン2例を受理。資格情報、FTP、正規化で消えるパス、クエリ、フラグメントなどの10例は入力値を出さずに拒否。資格情報付きURLは実際のAstroビルドでも値を出さずに拒否 |
| OGP／favicon検証 | pass | 2026-12-13。PNG 1200×630・RGBで、`rsvg-convert design/assets/og-image.svg` の出力とバイト単位で一致。faviconは有効なSVGとして存在し、独立レビューでOGPを目視確認 |
| `python3 scripts/check_harness.py --mode project` | pass | 2026-12-13。project mode成功 |
| `git diff --check HEAD` | pass | 2026-12-13。空白エラーなし |
| release procedure review | not_run | 2つ目のcheckpointで実行 |

`done`ではresultを`pass`、`passed`、`success`、`not_applicable`のいずれかにする。

## Independent review

- Reviewer context: fresh / no implementation conversation
- Review range: pending
- Verdict: not_run
- 完了値: `pass` または `pass_with_non_blocking_findings`
- Findings: pending
- Re-review: pending

## Owner review

- Required: yes
- Reason: 全commit候補に加え、OGP visualとrelease判断を人が確認する必要があるため
- Result: pending
- 完了値: 全checkpointが承認済みなら`approved`

### Commit review log

| checkpoint | candidate base | independent review | owner result | commit |
| --- | --- | --- | --- | --- |
| `fix: 公開metadataとrelease assetsを整備` | `205f023` | pass | approved | self |
| `docs: release検証と更新手順を整備` | pending | not_run | pending | pending |

## Decisions and discoveries

- production URL未確定のため、初回checkpointでは`Astro.site`をcanonical境界として利用し、暫定domainを埋め込まない。
- OGPは新規写真を必要とせず、承認済みcolor、typography、technical labelを使ったcode-native assetとする。
- 座標風の装飾を含む版の独立レビューでは、OGPの制作条件とプロジェクト台帳の現在地を補完し、再レビューで `pass` を得た。
- オーナーレビューを受け、本人との関連が確認されていない位置情報風の装飾 `JP / 35.68°N` をOGPから削除した。2026-12-13にこの版のオーナー承認を得た。
- 画像修正後の独立レビューは `changes_required`。指摘を受け、`SITE_URL` をHTTP(S)のオリジンに制限し、設定エラーには入力値を含めない。ページのメタデータで使う氏名、肩書き、紹介文は既存のプロフィール項目から生成する。共有画像の代替テキストには画像内の文言を使う。
- 2026-12-13の再レビューでは、URLの正規化で消えるパスも拒否する修正を確認し、最終判定は `pass`。未コミット差分全体と追跡外ファイル、URL設定、ビルド済みHTML、OGPの再生成を確認した。公開環境とSNSの実表示は未検証。
- 2026-12-13にオーナーが第1チェックポイントの修正版をローカルへコミットすることを承認した。

## Handoff

- Completed: plan approval、公開metadata／release assetの実装と機械検証。
- Remaining: 第2チェックポイント、タスク全体の独立レビュー。
- Next action: READMEに公開検証と復旧手順を記載する。
- Do not touch: deploy、外部service設定、domain／DNS、Netlify、production URL実値、analytics、管理画面。
