# T-005: application foundationを構築する

| 項目 | 内容 |
| --- | --- |
| Status | done |
| Phase | P4 |
| Linked specs | `FR-001`〜`FR-011`, `QR-001`〜`QR-006`, `X-001`〜`X-005`, `D-001`〜`D-003`, `HR-002`〜`HR-004`, `HR-007`, `HR-008`, `HR-012` |
| Depends on | `T-003`, `T-004` |
| Template role | project |
| Owner review | required — 全commit候補でfile単位の目的、検証、独立review、影響をownerが確認するため |
| Plan approval | approved |
| Review base | `107f6e6` |
| Review head | `b8ad4f9` |

## 目的

Astro static application、schema付きcontent、native CSS、test toolchain、Cloudflare向けstatic artifactの最小vertical sliceを構築し、後続のpage実装を同じcommandと品質gateで安全に進められる状態にする。

## Source context

- `docs/PROJECT.md`の`FR-*`、`QR-*`、`X-*`、7〜11節、12節
- 関連task: `T-003`、`T-004`

## Scope

### In scope

- Node.js 26.13.1 LTS＋npmで、Astro static outputとTypeScriptのapplication skeletonを作る。
- `/`と`/works`のroute、shared layout、JSON Content Collections schema、最小fixtureを用意し、build時validationを成立させる。
- native CSSのlayer、design token、focus、reduced-motion、responsive image予約領域のfoundationを作る。
- Storybook＋Astro integration＋Vitest addonで、Astro componentのrenderと1件のinteraction testを実証する。
- Vitest、Playwright E2E 3 engine、axe、Lighthouse CI／test session限定web-vitalsの設定と代表testを用意する。
- Cloudflare Workers Static Assetsへ渡せる`dist/`とlocal preview contractを設定する。Cloudflare account接続やdeployは行わない。
- `npm ci`、`npm run dev`、`npm run storybook`、`npm run check`、`npm test`、`npm run test:e2e`、`npm run performance`、`npm run build`、`npm run check:all`を再現可能にする。
- plan承認後にscope内の次の1 commit分を実装・検証・独立reviewし、owner approval後だけcommitして次へ進むrepository workflowとexec policyを整備する。

### Non-goals

- 承認済みprototypeの全page／全component実装、copy確定、最終visual polishは行わない。
- React／Vue等のUI framework、Motion、SSR、API、DB、auth、session、CMS、analyticsを導入しない。
- Cloudflare／Netlify／GitHubの外部設定変更、deploy、domain／DNS、Netlify cutoverを行わない。
- push、PR作成を行わない。commitは各subtaskの検証・review後に、`AGENTS.md`の承認手順に従って別途実行する。

## Implementation plan

1. 公式資料とpackage metadataからNode engine、Astro／Vite／Storybook／Vitest／Playwrightのpeer contractを再確認し、互換するexact dependencyをlockfileへ固定する。
2. Astro static application、route、layout、Content CollectionsのJSON schemaと最小fixtureを作り、不正contentがbuild前に失敗するtestを先に置く。
3. CSS layer／token、semantic shell、responsive media contractを実装し、JavaScriptなしでもroute内容とnavigationを利用可能にする。
4. Storybookで最小Astro componentをrenderし、keyboard／role／focusまたはnavigation stateの代表interactionをVitest addon＋Playwright Chromiumで実行する。
5. unit、integration、Playwright 3 engine＋mobile＋JavaScript無効＋reduced motion、axe、Lighthouse CI／web-vitalsの最小representative testを段階的に追加する。
6. `dist/`のstatic artifact、404／asset参照、Cloudflare Static Assets設定、通常build／rollback両方向のversion-skew対策候補をlocal artifactで検証する。
7. standard commandをREADMEと正本へ同期し、clean installから`check:all`までの再現性を確認する。
8. 検証証拠を記録し、会話履歴を継承しない別エージェントの独立reviewを通す。

### Commit checkpoints

各checkpointは対象の実装、検証、独立reviewまで自動で進める。変更fileと目的、検証、review結果、commit予定message、影響をownerへ提示し、明示的なOK後にだけcommitして次へ進む。

1. `chore: commit前のreview workflowを整備` — repository規約、skill、task template、validator、T-005計画をcommit前review方式へ統一する。
2. `chore: Astro application foundationを初期化` — exact dependency、lockfile、Astro／TypeScript／format／lint、基本command。
3. `feat: schema付きcontentとstatic routeの基盤を追加` — Content Collections、最小fixture、`/`、`/works`、layout、native CSS foundation。
4. `test: component interaction test基盤を追加` — Storybook、Astro integration、Vitest addon、代表story／interaction。
5. `test: browserと品質検証の基盤を追加` — Playwright 3 engine、mobile、no-JS、reduced motion、axe、Lighthouse CI／web-vitals、static artifact検証。
6. `docs: application foundationの検証結果を記録` — README、正本、task evidence、独立review修正、handoff。

### Expected changes

- `package.json`、`package-lock.json`、`.node-version`
- Astro、TypeScript、ESLint、Prettier、Storybook、Vitest、Playwright、Lighthouse CI、Cloudflare static artifact用configuration
- `src/`、`.storybook/`、`tests/`、`public/`のfoundation files
- `README.md`
- `AGENTS.md`、`.agents/skills/app-development-harness/SKILL.md`、`.agents/skills/independent-change-review/SKILL.md`
- `.codex/rules/project.rules`、`docs/tasks/TEMPLATE.md`
- `scripts/check_harness.py`、`scripts/test_check_harness.py`
- `docs/PROJECT.md`
- `docs/tasks/T-005-application-foundation.md`

### Red / Green / Refactor / Verify

- Red: schema違反fixture、未定義route、Storybook Astro render、代表interaction、E2E journey、accessibility／performance budgetを失敗するcheckとして先に観測する。
- Green: 各layerを成立させる最小application／configuration／testだけを追加する。
- Refactor: command、fixture、browser setup、CSS tokenの重複を共有し、page本実装へ拡張できる境界へ整理する。
- Verify: clean install、static／unit／interaction／integration／E2E／axe／performance／buildを個別と`check:all`で確認する。

### Risks and recovery

- Risk: community-maintainedのStorybook Astro integrationと最新Storybook／Vitest／Viteのpeer範囲が両立しない。
- Recovery / rollback: application本体とtest harnessを分離し、互換する最新範囲へversionを固定する。成立しない場合は変更をcommitせず、実測した競合と代替案をtaskへ戻してscope変更のowner承認を求める。
- Risk: 3 engine、Storybook browser test、Lighthouseを含む`check:all`がlocal／CIで過度に重くなる。
- Recovery / rollback: 品質layerは省略せず、fast checkとfull checkのscriptを分け、release gateではfull checkを維持する。
- Risk: Cloudflareのversion skewをlocal static artifactだけでは完全に再現できない。
- Recovery / rollback: foundationではasset 404を防ぐartifact contractを検証し、実Preview／rollback rehearsalは外部接続承認後のrelease taskへ明示的に引き継ぐ。

## Approval gate

- Plan presented: yes
- Approved by: owner
- Approved at: 2026-11-26
- Approval covers: 上記scope内のapplication、configuration、test、documentation、repository workflow／exec policyについて、計画した次の1 commit分の実装・検証・独立review
- Separate approval still required for: 各local commit、push、branch／共有履歴変更、deploy、外部サービス変更、資格情報、破壊操作、課金、scope拡張

承認前はapplication code、test、dependency、configurationを変更しません。承認後は次のcheckpointのdependency導入、実装、検証、独立reviewまで追加確認なしで進め、owner approvalを待ってからcommitします。

## Acceptance criteria

- [x] Node.js 26.13.1 LTSで`npm ci`から全commandを再現でき、exact dependencyとlockfileのpeer／engine contractが検証される。
- [x] Astroが`/`と`/works`をstatic生成し、JavaScript無効でも最小contentとnavigationを利用できる。
- [x] JSON Content Collections schemaが必須field、order、ID、link、media metadataをbuild時に検証し、UIから分離される。
- [x] native CSS foundationがtoken、layer、focus、reduced motion、responsive mediaのlayout reservationを持つ。
- [x] StorybookでAstro componentをrenderでき、少なくとも1件のinteraction testがVitest addon＋Playwright Chromiumで成功する。
- [x] unit、3 engine E2E、mobile、JavaScript無効、reduced motion、axe、performanceの代表testがstandard commandから成功する。
- [x] `dist/`がserver runtimeなしのstatic artifactで、Cloudflare Static Assetsへ渡せる設定とlocal preview／asset contractを持つ。
- [x] task開始base `107f6e6`からのcommit rangeと残存差分を合わせた変更全体が独立reviewを通過し、正本とREADMEが実装結果に同期する。

## Verification

| command / review | result | evidence / limitations |
| --- | --- | --- |
| official documentation／package contract review | pass | 2026-11-30: lockfileのexact dependencyをNode.js 26.13.1で解決し、`npm ls --depth=0`でAstro 7.4.13、Vite 8.4.0、Storybook 10.6.9、Vitest 5.1.2、TypeScript 6.0.3、ESLint 10.15.0等のtop-level contractに欠落／peer errorがないことを確認 |
| exec policy contract review | pass | 2026-11-29: `codex execpolicy check --resolve-host-executables`で`git`、`/usr/bin/git`、`npm`が`prompt`となることを確認。tool approvalは補助境界であり、commit前owner approvalはrepository workflowで必須化 |
| workflow policy independent review | pass | 2026-11-29: 初回medium 3件、再reviewのmedium 1件、再々reviewのlow 2件をすべて修正。最終再reviewはfindingなしで`pass` |
| application foundation independent review | pass | 2026-12-01: `.astro/types.d.ts`の生成前errorをoptional wildcardと`env.d.ts`で修正。生成前後の型解決を確認し、再reviewはfindingなしで`pass` |
| `npm ci` | pass | 2026-12-03: Node.js 26.13.1でlockfileから834 packagesをclean install。top-level dependencyの欠落／peer errorなし。deprecated transitive packageの警告はあるが`npm audit`は0 vulnerabilities |
| `npm run check` | pass | 2026-12-03: Prettier、ESLint、`astro check` 22 files、Storybook config専用TypeScript checkが成功 |
| `npm run test:unit` | pass | 2026-12-03: HTTPS link、Worksのexact ID／order／media kind、画像file／寸法、profileと公開GitHub linkのcontent contract 4件と、Lighthouseの3回中央値判定contract 1件が成功 |
| `npm test` | pass | 2026-12-03: unit 5件と、Astro `SiteHeader` storyのChromium interaction 1件（current state、external link contract、Tab focus順）が成功。browser serverのlistenが必要なためsandbox外で実行 |
| `npm run build:storybook` | pass | 2026-12-03: clean install後も`foundation-siteheader--works-current`をindexと`astro-prerendered-stories.json`へ生成。終了処理時にcommunity Astro framework由来の`transport was disconnected`がerror levelで出るがexit 0でbuild artifactは生成済み |
| `npm audit` | pass | 2026-12-03: ESLint経由の`cross-spawn@7.0.6`に追加されたcritical advisoryを許容範囲内の7.1.2へ更新し、clean install後の監査は0 vulnerabilities |
| `npm run test:e2e` | pass | 2026-12-01: Chromium／Firefox／WebKit、Pixel 7、iPhone 15、no-JS、reduced motionの7 projectsでjourney、overflow、keyboard、broken image、axeを実行し18件成功。project非対象24件は意図的skip |
| `npm run performance` | pass | 2026-12-03: production buildへtest session内だけ`web-vitals`を注入。Pixel 7、4×CPU、150ms、1.6Mbps／750kbpsの5 sessionは最大CLS 0、INP 48ms、LCP 420ms。Playwright固定Chromium 159.0.8154.6で2 routeを3回計測し、Lighthouse assertionを中央値で判定。通常artifactとreportにprobeなし |
| `npm run build` | pass | 2026-12-01: `/`、`/works`、`/404.html`の3 pageをstatic生成。client script／server runtimeなし、全local参照、custom 404、Wrangler static assets contractをartifact verifierで確認 |
| `npm run check:all` | pass | 2026-12-03: clean `npm ci`後、static、unit 4件、Storybook interaction 1件、通常build／artifact、E2E 18件、Web Vitals 5 session、Lighthouse 6 runを単一commandで完走。中央値contract追加後は関連するunit 5件とperformance gateを再実行 |
| `python3 scripts/check_harness.py --mode project` | pass | 2026-12-03: project mode成功。`python3 -m unittest scripts/test_check_harness.py`はT-005のlive statusに依存しないtemporary repository fixtureを使い、owner review、checkpoint順序、done gate、stale review head、candidate base＝HEAD、履歴連鎖、commit ancestry、`self`位置と正常連鎖を含む37件成功。`git diff --check`も成功 |
| content／static route independent review | pass | 2026-12-01: 初回と再reviewの全指摘（contrast、mobile比率、content contract、HTTPS、公開状態／media purpose、固定表示順、profile全件検証、`.astro/`除外、gutter／favicon token）を修正。再々reviewはfindingなし |
| component interaction independent review | pass | 2026-12-01: 初回review後、ownerが`Preview`型と`parameters`の不一致を発見。`definePreview()`と専用TypeScript checkへ修正し、再reviewはfindingなし |
| browser／quality independent review | pass | 2026-12-01: 初回のLighthouse対象artifact、Chrome固定、Wrangler検証、再reviewの未参照probe bundle混入を修正。test session注入へ変更し、再々reviewはfindingなし |
| independent review | pass | 2026-12-03: task開始baseからの5 commitsと残存差分をfresh contextでreview。Lighthouse集約方法とharness fixtureの状態依存に関するMedium各1件を修正し、最終再reviewはfindingなし |

## Independent review

- Reviewer context: fresh / no implementation conversation
- Review range: `107f6e6..b8ad4f9` + remaining uncommitted diff
- Verdict: pass
- 完了値: `pass` または `pass_with_non_blocking_findings`
- Findings: Medium 2件。Lighthouse CIの既定`optimistic`集約を`median`と設定contract testへ修正。harness unitのT-005 fixtureをlive status非依存のnormalizerと3状態回帰testへ修正
- Re-review: 2026-12-03、各修正後に全rangeと残存差分を再確認し、最終reviewはfindingなしで`pass`

## Owner review

- Required: yes
- Reason: 全commit候補でfileごとの目的、検証、独立review、commit予定message、影響を確認する。
- Result: approved
- 完了値: 全checkpointが承認済みなら`approved`

### Commit review log

| checkpoint | candidate base | independent review | owner result | commit |
| --- | --- | --- | --- | --- |
| `chore: commit前のreview workflowを整備` | `107f6e6` | pass | approved | `9e1b6be` |
| `chore: Astro application foundationを初期化` | `9e1b6be` | pass | approved | `9905329` |
| `feat: schema付きcontentとstatic routeの基盤を追加` | `9905329` | pass | approved | `c5155b0` |
| `test: component interaction test基盤を追加` | `c5155b0` | pass | approved | `ce6ff62` |
| `test: browserと品質検証の基盤を追加` | `ce6ff62` | pass | approved | `b2828c7` |
| `docs: application foundationの検証結果を記録` | `b2828c7` | pass | approved | `b8ad4f9` |

## Decisions and discoveries

- dependencyのexact versionはplan承認後、導入前の公式資料／package metadata確認で固定する。
- npmのinstall script allowlistは、Astro／Vite build、macOS watcher、Cloudflare local toolに必要な`esbuild@0.28.2`、`fsevents@2.3.3`、`workerd@1.20261123.1`だけをpackage単位で許可する。
- TypeScript 6で非推奨の`baseUrl`は`ignoreDeprecations`で抑制せず削除し、Astro公式例どおり`paths`を`./src/*`へ直接対応付ける。
- owner方針により`.astro/`は`.gitignore`へ追加せず、commit候補にも含めない。Astro commandで再生成された場合は検証後に明示的に削除する。
- `.astro/types.d.ts`は生成前に存在しないためexact fileとしてincludeせず、`.astro/**/*.d.ts`でoptionalに取り込む。`src/env.d.ts`は生成前にも`astro/client`の基本型を安定して提供し、将来の環境変数や`Window`等の独自global型を集約する入口として保持する。
- Works contentはschemaによるfield／HTTPS URL／公開状態／media purpose検証に加え、build時assertで承認済み4件、JSON filenameとIDの一致、order、media kind、画像fileと実寸を保証する。
- responsive sourceとしてFreestyleとmy-ramenのdesktop／mobile captureを使い、各source固有のaspect ratioを予約するcontractにするが、本taskでは最終Works visualを作らない。
- dark themeの小さい文字とlinkには承認済みの`#7187FF`を使用し、明るい背景のaccent `#2D4BFF`と分離する。
- Storybook Test addonは専用Vitest configでAstro storyをChromium実行し、page E2Eとはcomponent state／keyboard interactionの責務を分ける。
- `.storybook/preview.ts`はCSF4の返却型`Preview`を設定objectへ直接付けず、frameworkの`definePreview()`で定義する。`.storybook/*.ts`は`astro check`だけでは型不整合を検出できないため専用`tsconfig.storybook.json`でも検証する。
- `storybook build`はexit 0でStorybook indexとAstro prerendered storyを生成する。一方、Astro 7.4.13とcommunity framework 1.18.0の終了処理で`astro:server`由来の`transport was disconnected`が1行error levelで出るため、upstream integration由来の観測事項として残し、application build gateとは分離する。
- 2026-12-01に公開された`cross-spawn`のcommand injection advisoryは、ESLintが許容する7.1.2へtransitive updateして解消する。
- Astro 7はagent環境でdev／previewを自動background化するため、Playwright／Lighthouseの管理下では`--ignore-lock`でforeground serverとして起動し、親processのlifecycleをtest runnerへ一致させる。
- E2EはChromium／Firefox／WebKitにPixel 7／iPhone 15を加え、同じ公開journeyをno-JS／reduced motionでも確認する。axeが検出したWCAG 2.5.3違反は、表示labelをaccessible nameの先頭へ含めて解消する。
- Web Vitalsはproduction buildへPlaywright test session内だけで注入し、公開artifactには計測codeを生成しない。artifact verifierはHTMLのscript参照に加え、全JS bundleからprobe file名／識別子の混入を検出する。5 sessionはPixel 7、4×CPU、150ms latency、1.6Mbps download／750kbps uploadへ固定し、Lighthouseは各route 3回計測する。
- Lighthouse前に通常buildへ戻し、lock済みPlaywright Chromiumのexecutableを`CHROME_PATH`へ固定して実行時versionを記録する。これによりprobe入りartifactとsystem Chromeへ計測条件がずれることを防ぐ。
- Lighthouse CIの3回計測は既定の`optimistic`集約を使わず、`QR-002`どおり中央値でassertionを判定する。unit testでrun数と集約方法の設定contractを固定する。
- Cloudflare Workers Static Assetsは`dist/`、auto trailing slash、custom 404だけを設定し、Worker script／runtime secret／外部service接続は持たない。
- harness unit testのtemporary repositoryは実projectのT-005履歴と進行状態を持たないため、copy後のstatus、review範囲、commit review logを初期fixtureへ正規化する。live taskが`in_progress`、`in_review`、`done`のいずれでも同じfixtureを生成する回帰testを持ち、正本とvalidator本体は変更しない。

## Handoff

- Completed: T-005のapplication foundation、全checkpointのowner review、task全体の独立review。
- Remaining: foundation上で実装する最初のvertical sliceを次taskとして定義する。
- Next action: `docs/tasks/TEMPLATE.md`から次taskを作成し、scopeとcommit checkpointをowner reviewする。
- Do not touch: production／hostingの外部設定、Netlify、domain／DNS、管理画面、DB、auth、session、CMS、analytics。
