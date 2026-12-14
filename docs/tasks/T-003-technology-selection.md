# T-003: 技術スタックと公開基盤を選定する

| 項目 | 内容 |
| --- | --- |
| Status | done |
| Phase | P2 |
| Linked specs | `G-002`, `G-003`, `FR-002`〜`FR-006`, `FR-009`〜`FR-011`, `QR-001`〜`QR-006`, `X-005`, `D-001` |
| Depends on | `T-002`, `T-004` |
| Template role | project |
| Owner review | required — stack、hosting、運用負荷、学習価値のtrade-offを確定するため |
| Plan approval | approved |
| Review base | legacy-unrecorded |
| Review head | legacy-unrecorded |

## 目的

承認済みproduct要件と`T-004`で確定するexperience要件を満たすapplication stack、content方式、test構成、hosting／deploymentと主要system boundaryを、ownerとの対話、現行の公式情報、必要最小限のspikeに基づいて選定する。

## Source context

- `docs/PROJECT.md`の`G-002`、`G-003`、`FR-*`、`QR-*`、`X-005`、technology decisions、architecture、delivery
- 関連task: `T-002`、`T-004`

## Scope

### In scope

- static生成、server rendering、client hydrationの必要性と境界を要件から決める。
- framework、runtime、package manager、content形式、styling／motion、test toolchainを比較する。
- Netlifyを含むhosting候補について、無料枠、build／帯域、preview、rollback、超過時挙動、vendor lock-inを比較する。
- source codeで更新する構造化contentとUIの境界、validation、失敗時挙動を決める。
- 不確実性が公式資料だけで解消できない場合に限り、破棄可能な小規模spikeを行う。

### Non-goals

- production UI、visual design、page content、animationの実装。
- 有料plan、独自domain、CMS、analyticsの導入。
- production deploy、DNS、Netlify、GitHub repository設定の変更。

## Implementation plan

1. `T-004`で承認したroute、静的HTML、局所的client enhancement、content schema、asset、無料hosting要件を選定の必須条件として固定する。
2. ownerへ一問ずつ相談し、application model／framework、content、styling／motion、test toolchain、hostingの順に、好み、学習価値、保守性のtrade-offを確認する。owner回答前に候補を採用扱いにしない。
3. Astro、Next.js、native Void／Void + meta-frameworkを中心に、要件上の固有利益がある候補だけを比較する。version、機能、無料枠、制限、security／maintenance状態は各製品の最新公式一次資料で再確認する。
4. 公式資料だけではHero enhancementの局所配信、static artifact、preview／rollback等を判断できない場合に限り、目的と破棄条件を明示した小規模spikeを別承認後に行う。
5. 合意したapplication stack、content contract、server／client／build／external service境界、failure／recovery、deployment方針と不採用理由を正本へ記録する。
6. foundation taskへ渡すversion正本、install／build／test要件、risk、検証項目を確定し、project validator、traceability、独立review、owner final reviewを行う。

### Expected changes

- `docs/PROJECT.md`
- `docs/tasks/T-003-technology-selection.md`
- `README.md`（repositoryの現在地と選定結果を同期）
- `.node-version`（ownerがfnm用runtime固定fileの作成を明示承認）
- 別途承認されたspikeが必要になった場合のみ、task内で明示した一時的な検証artifact

### Red / Green / Refactor / Verify

- Red: stack、content形式、test、hosting、system boundaryが未決定で、無料運用と品質要件への適合証拠がない。
- Green: 公式資料と必要最小限のspikeから、各要件に追跡できる採用案と不採用理由を作る。
- Refactor: 製品名に依存しないcontractと、実装上の選択を分離する。
- Verify: project mode、decision traceability、spike結果、independent review、owner approval。

### Risks and recovery

- Risk: 新規性や好みを優先し、静的portfolioに不要なserver／client complexityを持ち込む。
- Recovery / rollback: `FR-*`／`QR-*`への適合証拠が弱い候補を採用せず、最小のarchitectureへ戻す。
- Risk: 無料枠の一時的な条件だけに依存する。
- Recovery / rollback: 制限、超過時挙動、export／移行可能性を記録し、代替hostingへ移せるartifact境界を優先する。

## Approval gate

- Plan presented: yes
- Approved by: owner
- Approved at: 2026-11-21 JST
- Approval covers: ownerとの一問ずつの比較、公式一次資料の再確認、採用案／不採用理由、system boundary、foundation handoff、検証、独立review
- Separate approval still required for: dependency導入、commit、push、deploy、外部サービス変更、破壊操作、scope拡張

2026-11-19に承認された調査scopeではcandidate researchと独立reviewまで完了したが、ownerとの対話前に具体案を確定しすぎたため採用proposalを撤回した。2026-11-21に再選定planの承認を受け、application model／frameworkから一問ずつ相談を開始する。

## Acceptance criteria

- [x] application、content、styling／motion、test、hostingの採用案と不採用理由が、承認済みexperience要件へ追跡できる。
- [x] hostingが通常運用、preview、build、配信を無料枠内で成立させ、超過時挙動と移行経路が明記される。
- [x] contentがUIから分離され、source code編集、validation、preview、rollbackのcontractを持つ。
- [x] WCAG 2.2 AA、performance budget、motion、browser compatibilityをfoundationで検証できるtoolchain案がある。
- [x] server／client／build／external serviceの境界と、secret、failure、recoveryが定義される。
- [x] 独立reviewとowner reviewが完了する。

## Current selection traceability

| requirement | 採用判断 | foundation／後続での保証 |
| --- | --- | --- |
| `FR-002`, `FR-004`〜`FR-006` | Astro static HTML、Astro component、標準client script、native CSS／Web Animations API | no-JS、pointer／touch、keyboard、reduced motionをStorybook interactionとPlaywright E2Eで検証 |
| `FR-003`, `D-001`, `D-002` | JSON + Astro Content Collections schema | ID／order／URL／optional linkをbuildとVitestで検証し、Previewから`main` mergeで公開 |
| `FR-009`〜`FR-011`, `D-003` | external profile、Works link、media metadataをJSON contractへ分離 | 未設定link非表示、accessible name、asset存在／寸法／altをstatic／browser testで検証 |
| `QR-001` | semantic static HTML、Storybook interaction、Playwright、axe、manual review | WCAG 2.2 AA、keyboard、focus、screen reader、motion代替をfoundation／release gateへ実装 |
| `QR-002`, `QR-006` | UI frameworkとmotion libraryを常駐させず、client JavaScriptをHero／navigationへ限定 | Lighthouse CI、test buildの`web-vitals`、bundle／asset budget、reduced-motion E2E |
| `QR-003` | server runtime、API、DB、auth、analytics、runtime secretを初回境界から除外 | public artifact、headers、data flow、repository secret absenceをreview |
| `QR-004`, `X-005`, `D-004` | Cloudflare Workers Static Assets＋Workers Builds、static `dist/`、branch Preview、100 versions rollback | free usage確認、build failure、Preview、auto production、rollback、version skew、static-host fallbackをrehearsal |
| `QR-005` | Playwright Chromium／Firefox／WebKitとmobile emulation | production buildのcritical journeyと代表実機review |

## Withdrawn proposal traceability（research evidence only）

以下は撤回済みAstro／Cloudflare proposalのtraceであり、採用仕様ではない。`T-004`後に候補比較を作り直す。

| requirement | 選定への反映 | foundation／後続での保証 |
| --- | --- | --- |
| `FR-002`, `FR-004`〜`FR-006` | Astro static HTMLを基礎に、必要箇所だけDOM enhancementとMotionを使う | JavaScriptなし／reduced motionでも主要導線と情報を維持するE2E |
| `FR-003` | WorksはContent CollectionsのMarkdown、profile等はtyped TypeScript dataへ分離 | schema、type、ID／order／URL validationとpreview手順 |
| `FR-009`, `FR-010` | external linkと公開可否をtyped dataにし、設定済みlinkだけrender | unit、link、accessible-name test |
| `FR-011` | image metadataに用途、寸法、alt／decorative区分を持たせる | asset existence／dimension testとvisual review |
| `QR-001` | semantic static HTML、Playwright、axe、manual review | WCAG 2.2 AA、keyboard、focus、screen reader gate |
| `QR-002`, `QR-006` | server runtimeを持たずclient JavaScriptを局所化。native CSSとMotionを使い分ける | Lighthouse CI、lab INP、reduced-motion E2E、bundle／asset budget |
| `QR-003` | analytics、Cookie、API、database、runtime secretを初期境界から除外 | public artifact、headers、data flow review |
| `QR-004`, `X-005` | Workers Static Assets Free、Workers Builds Preview、直近100 versionsのrollback。build分枯渇時は新規releaseを止め、既存deploymentを維持する | usage確認、preview rehearsal、新旧assetを持つbridge→finalの二段階deploy、bridge rollback rehearsal、local build＋direct deploy／static-host fallback |
| `QR-005` | framework runtimeをclientへ常駐させず、Playwright 3 engine＋mobile emulationを採用 | Chromium／Firefox／WebKitと代表実機確認 |

## Research evidence

| 対象 | 2026-11-19に確認した公式根拠 | 判断 |
| --- | --- | --- |
| Node.js | [Node.js releases](https://nodejs.org/en/about/previous-releases)で26がLTS、EOL予定は2029年4月 | Node 26 LTSをpinする |
| package manager | [npm ci](https://docs.npmjs.com/cli/npm-ci/)でlockfileとの不一致時に失敗し、install時にmanifest／lockfileを書き換えないcontractを確認 | 単一packageで追加bootstrapを避け、npmと`package-lock.json`を採用する |
| Astro | [Astro 7](https://astro.build/blog/astro-7/)、[Content Collections](https://docs.astro.build/guides/content-collections/)、[Islands](https://docs.astro.build/en/concepts/islands/)、[Testing](https://docs.astro.build/en/guides/testing/) | static output、schema付きlocal content、局所hydrationが要件へ最も直接的に適合 |
| framework alternatives | [Next.js deployment](https://nextjs.org/docs/app/getting-started/deploying)、[Nuxt rendering](https://learn.nuxt.com/en/concepts/rendering-modes)、[SvelteKit adapters](https://svelte.dev/docs/kit/adapters) | いずれも静的化できるが、今回の要件では追加complexityに対する固有利益が不足 |
| motion | [Motion docs](https://motion.dev/docs)、[animate API](https://motion.dev/docs/animate) | UI frameworkなしでHTML／SVGを強化でき、native CSSと段階的に併用可能 |
| test toolchain | [Astro testing](https://docs.astro.build/en/guides/testing/)、[Vitest Why](https://vitest.dev/guide/why)、[Node test runner](https://nodejs.org/api/test.html)、[Playwright browsers](https://playwright.dev/docs/browsers)、[emulation](https://playwright.dev/docs/emulation)、[axe Playwright](https://github.com/dequelabs/axe-core-npm/blob/develop/packages/playwright/README.md)、[Lighthouse CI](https://github.com/GoogleChrome/lighthouse-ci/blob/main/docs/getting-started.md) | Vite-native unit、3 engine＋mobile browser、操作状態ごとのaxe、複数runとbudget assertionを要件ごとに選び、Node test／Cypress／Lighthouse単独等の代替理由を正本7.2へ記録 |
| Cloudflare delivery | [Static Assets billing](https://developers.cloudflare.com/workers/static-assets/billing-and-limitations/)、[Workers Builds limits](https://developers.cloudflare.com/workers/ci-cd/builds/limits-and-pricing/)、[Previews](https://developers.cloudflare.com/workers/ci-cd/builds/)、[rollbacks](https://developers.cloudflare.com/workers/versions-and-deployments/rollbacks/)、[version skew](https://developers.cloudflare.com/workers/versions-and-deployments/version-skew/) | 静的request無料・無制限、Free build 3,000分／月、Preview、100 versionsのrollbackを確認。Free枠枯渇後は新規build不能として停止する。version skewには新旧assetを持つbridge→finalの二段階deployとbridge rollbackを使い、全拠点伝播を証明できないresidual riskを残す |
| hosting alternatives | [Netlify credit plans](https://docs.netlify.com/manage/accounts-and-billing/billing/billing-for-credit-based-plans/credit-based-pricing-plans/)、[Vercel Hobby](https://vercel.com/docs/plans/hobby)、[GitHub Pages limits](https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits) | 無料運用は可能だが、停止条件、利用条件、preview／rollbackの不足からprimaryにしない |
| package versions | npm registryの`npm view`でAstro 7.4.13、Motion 14.14.0、TypeScript 6.0.3、`@astrojs/check` 0.9.12、Vitest 5.1.1、Playwright 1.65.1、axe 4.14.0、Lighthouse CI 0.16.1を確認 | `@astrojs/check`のpeer範囲`^5.0.0 || ^6.0.0`に合わせTypeScript 6を採用案とし、foundationで全依存の互換性を再確認してexact versionを固定する |
| Astro static-first再確認 | 2026-11-21: [on-demand rendering](https://docs.astro.build/en/guides/on-demand-rendering/)、[client scripts](https://docs.astro.build/guides/client-side-scripts/)、[content collections](https://docs.astro.build/en/guides/content-collections/) | static prerenderがdefaultで、Astro componentはclient runtimeを持たず、Heroだけをcomponent内のprocessed client scriptで局所強化できる。local contentのschema validationもbuilt-inで今回の境界へ直接適合 |
| Next.js static export再確認 | 2026-11-21: [static exports](https://nextjs.org/docs/app/guides/static-exports) | routeごとのHTMLを生成して任意のstatic hostへ置ける。一方、default image optimization、Server Actions等はexport modeで使えず、今回の2 routeではReact／App Router固有のclient navigation payloadに見合う利益をまだ確認できない |
| Void static output再確認 | 2026-11-21: [framework overview](https://void.cloud/guide/)、[SSG](https://void.cloud/guide/ssg)、[Pages routing](https://void.cloud/guide/pages-routing/overview) | `output: "static"`でself-contained artifactを生成し、完全staticならWorkerなしで配信できる。native PagesはReact／Vue／Svelte／Solid adapterを使い、page componentがbrowser navigation／interactionにも参加するため、初回releaseではfull-stack／Cloudflare統合とclient framework layerの利益を別途立証する必要がある |
| styling／motion再確認 | 2026-11-21: [Astro styling](https://docs.astro.build/en/guides/styling/)、[client scripts](https://docs.astro.build/guides/client-side-scripts/)、[Web Animations](https://drafts.csswg.org/web-animations-1/)、[Motion animate](https://motion.dev/docs/animate) | Astroはscoped native CSSとframework非依存のclient scriptを標準で扱える。CSS／Web Animations APIでtimingとplayback controlを実装でき、Motionはsequence、spring、SVG path等が必要な場合にmini 3.2 kB／hybrid 22 kBの追加価値を比較できる |
| Storybook／interaction test再確認 | 2026-11-22: [supported frameworks](https://storybook.js.org/docs)、[interaction testing](https://storybook.js.org/docs/writing-tests/interaction-testing)、[Vitest addon](https://storybook.js.org/docs/writing-tests/integrations/vitest-addon/index) | Astro integrationはcommunity-maintained。storyの`play`関数はVitest addonからPlaywright Chromiumのbrowser modeで実行できる。isolated component state／interactionを所有し、3 engineのpage journeyはPlaywright E2Eへ残す |
| Storybook Astro package contract | 2026-11-22: npm registryの`@storybook-astro/framework@1.18.0` metadata、[framework README](https://github.com/storybook-astro/storybook-astro/blob/develop/README.md) | Astro 5〜7、Storybook 10、Vitest 4／5、Vite 6〜8のpeer contractと`./vitest` exportを確認。Node.js 26.13.1は`>=24.0.0`のengine範囲を満たす。exact dependency setはfoundationでまとめて固定する |
| runtime／package manager再確認 | 2026-11-22: [Node.js releases](https://nodejs.org/en/about/previous-releases)、[latest v26 release index](https://nodejs.org/download/release/latest/)、[Astro install](https://docs.astro.build/en/install-and-setup/)、[npm install／ci](https://docs.npmjs.com/cli/install/) | Node.js 26.13.1はLTSで2029年4月までsupport予定。Astroの現行要件を満たす。単一packageでは`.node-version`、Node同梱npm、`package-lock.json`／`npm ci`で追加bootstrapなしに再現可能なinstallを作れる |
| hosting再確認 | 2026-11-22: [Cloudflare static assets billing](https://developers.cloudflare.com/workers/static-assets/billing-and-limitations/)、[Workers Builds limits](https://developers.cloudflare.com/workers/ci-cd/builds/limits-and-pricing/)、[build branches](https://developers.cloudflare.com/workers/ci-cd/builds/build-branches/)、[versions／rollbacks](https://developers.cloudflare.com/workers/versions-and-deployments/)、[Astro guide](https://developers.cloudflare.com/workers/framework-guides/web-apps/astro/)、[Netlify credits](https://docs.netlify.com/manage/accounts-and-billing/billing/billing-for-credit-based-plans/credit-based-pricing-plans/)、[Vercel Hobby](https://vercel.com/docs/plans/hobby) | Cloudflare Workers Static Assetsはstatic requestが無料・無制限、Free build 3,000分／月、branch Preview、直近100 versionsへのrollbackを提供し、static Astroではadapter／Worker script不要。Netlify Freeは300 credits hard limit、Vercel Hobbyはpersonal／non-commercial条件と超過時pauseがある |

## Verification

| command / review | result | evidence / limitations |
| --- | --- | --- |
| official primary-source review | pass | 上記Research evidence。変動するversion／free planはfoundation／release時に再確認する |
| application model／framework round 1 review | pass | 2026-11-21: Astro、Next.js、Voidのstatic output、client runtime境界、content contractを公式資料で再確認し、ownerがAstro static-firstを承認 |
| content／styling／motion round review | pass | 2026-11-21: Astro content schema、scoped CSS、client scripts、Web Animations API、Motionの機能境界を公式資料で確認し、ownerがJSON、native CSS、標準Web APIを承認 |
| Storybook／test layer round review | pass | 2026-11-22: StorybookのAstro support区分、interaction test、Vitest browser mode／Playwright providerを公式資料で確認し、owner承認済み |
| runtime／package manager round review | pass | 2026-11-22: Node.js LTS状態、Astro／Storybook要件、npm lockfile／clean install contractを公式資料で確認し、ownerがNode.js 26.13.1 LTS＋npmを承認 |
| hosting round review | pass | 2026-11-22: Cloudflare Workers、Netlify、Vercelの無料運用、preview、rollback、超過時挙動を公式資料で再確認し、ownerがCloudflare Workers Static Assets＋Workers Buildsを承認 |
| npm registry package contract review | pass | 2026-11-22: registry JSONで`@storybook-astro/framework@1.18.0`のAstro／Storybook／Vitest／Vite peer範囲、Node engine、Vitest exportを確認。dependencyは未導入 |
| technology spike | not_applicable | 初回releaseはstatic boundaryで公式資料と公開package contractから選定可能。Storybook Astroの実render／interaction、Cloudflare artifact／version skewはfoundationの最初のvertical foundation testで実buildを検証する |
| `python3 scripts/check_harness.py --mode project` | pass | 2026-11-22: `Harness validation passed (project mode).` |
| `python3 -m unittest scripts/test_check_harness.py` | pass | 2026-11-22: 23 tests、`OK` |
| `python3 -m py_compile scripts/check_harness.py scripts/test_check_harness.py` | pass | 2026-11-22: exit 0 |
| `git diff --check` | pass | 2026-11-22: exit 0 |
| `.node-version` contract | pass | 2026-11-22: first lineが公式latest v26 LTSの`26.13.1`と一致 |
| `rg -n '[[:blank:]]+$' README.md docs/PROJECT.md docs/tasks/T-003-technology-selection.md .node-version` | pass | 2026-11-22: matchなし（exit 1） |
| withdrawn proposal traceability review | pass | 2026-11-19: 撤回済みproposalの履歴として保持 |
| current decision traceability review | pass | 2026-11-22: `FR-*`、`QR-*`、`X-005`、`D-*`から採用判断とfoundation検証へ追跡できることを上表で確認 |

## Independent review

- Reviewer context: fresh / no implementation conversation
- Review range: legacy-unrecorded — immutable range導入前にreview済みのため正確なcommit境界は推測しない
- Verdict: pass
- 完了値: `pass` または `pass_with_non_blocking_findings`
- Findings: 初回reviewは`changes_required`。medium 2件（Astroのclient island表現とUI frameworkなし境界の矛盾、現行Netlify URLのcutover契約不足）、low 1件（foundation前に`npm ci`が利用可能と読めるREADME）を修正。
- Re-review: 2026-11-22、同reviewerが修正後差分と機械検証を確認し、残存findingなしで`pass`

## Owner review

- Required: yes
- Reason: stack、hosting、運用負荷、学習価値のtrade-offはowner判断を含む。
- Result: approved
- 完了値: `approved`

## Decisions and discoveries

- 初回releaseのapplication modelは全pageをbuild時に生成するstatic-firstとし、server runtime、API、DB、認証を持たせない。将来の管理画面は別段階で再評価する。
- application frameworkはAstroを採用する。static prerenderを基礎に、Hero等の必要箇所だけをAstro component内のprocessed client scriptで局所強化し、UI frameworkと`client:*` hydrationは導入しない。exact versionとdependencyはfoundationで互換性を確認してから固定する。
- About、Works、外部profile等の公開contentはJSONへ分離し、Astro Content Collectionsのschemaでbuild時に検証する。Markdownは将来rich textが必要になった場合だけ追加する。
- stylingはnative CSS、motionはCSS／Web Animations APIをbaselineとする。Motionはsequence、spring、SVG path等の不足が実装時に立証された場合だけ別途追加する。
- StorybookとStorybook interaction testを採用する。isolated component state／interactionはStorybook、3 engine、mobile、JavaScript無効、reduced motionを含むpage journeyはPlaywright E2Eが所有する。Astro integrationはcommunity-maintainedのためfoundationで再現性を先に確認する。
- 初回releaseはReact／Vue等のclient UI frameworkを導入せず、Astro componentと標準client scriptで実装する。Heroで標準Web APIでは満たせない不足が実装時に立証された場合だけ再検討する。
- runtimeはNode.js 26.13.1 LTSを`.node-version`で固定し、package managerはnpm、lockfileは`package-lock.json`、clean installは`npm ci`を使用する。
- quality toolchainは`astro check`／TypeScript／ESLint／Prettier、Vitest、Storybook＋Vitest addon＋Playwright Chromium、Playwright E2E、`@axe-core/playwright`、Lighthouse CI＋test build限定`web-vitals`を採用する。exact versionはfoundationで互換性を確認して固定する。
- hostingはCloudflare Workers Static Assets＋Workers Buildsを採用する。static Astroの`dist/`だけを配信し、Cloudflare adapterとWorker scriptは導入しない。外部service接続とdeployは別承認まで行わない。
- `main`以外のbranch／PRはWorkers Previewを自動更新し、required check済みPRを`main`へmergeした後にproductionを自動deployする。外部接続設定と初回deployは別承認とする。
- 現行Netlify deploymentとURLはdevelopment／Preview中に変更しない。release taskでCloudflare production smoke／rollback後、publication URL、canonical、Netlify redirect／archive／停止、保持期間を別のowner承認で決める。
- 候補は既存のAstro／Netlifyを前提にせず、承認済み要件への適合で比較した。
- CMS、analytics、有料hosting、初回releaseでの独自domainは候補から除外する。
- Next.js、native Void／Void + meta-framework、Nuxt、SvelteKitは初回releaseで不採用とした。Voidを含むfull-stack構成は管理画面の優先度が上がった時点で再評価する。
- ownerは標準Web APIに近い開発へ関心があるが、必須条件ではなく選定軸とする。
- 初回releaseは公開portfolioを優先し、管理画面、認証、session、DB、monorepoは後続候補にする。
- 将来のWorks管理画面はDBへ投稿後、再buildで公開側へ静的反映できればよく即時反映は不要。
- Workers Builds Free枠の枯渇後処理は公式資料で確定できない。新規build不能としてreleaseを停止し、既存deploymentを維持して、local build＋direct deployまたは無料static host移行へ切り替える運用contractとする。
- TypeScriptを含むapplication dependencyのexact versionはfoundationで全toolchainのpeer／engine contractを再確認して固定する。
- version skewはhash名だけでは解消しない。foundationでcritical CSS／scriptのinline化または新旧assetを持つbridge releaseを比較し、通常deployとrollbackの両方向をtestする。全拠点伝播を機械的に証明できない短時間のriskは受容・記録する。
- runtime、package manager、content、styling、motion、testを必要条件ごとに代替比較し、採用／不採用理由と一次資料を正本7.2へ追加した。
- 公式資料で選定に必要な不確実性を解消できたため、dependency導入を伴うspikeは行わない。

## Handoff

- Completed: 初回candidate researchと撤回理由、T-004 experience input、ownerとの一問ずつの再比較、application／content／styling／motion／runtime／test／hosting／deployment判断、`.node-version`の記録、独立review、owner final review。
- T-004 input: routeは`/`、`/works`、`/#about`だけで、作品detail用dynamic routeは不要。全contentをstatic HTMLへ含め、server runtime／SSR／runtime fetchを体験要件にしない。
- T-004 input: client enhancementはHeroのpointer／touch表現とsticky navigation stateへ限定し、Works一覧はhydration不要。JavaScriptなし／reduced motionでも情報と操作を維持する。
- T-004 input: schema付きsource content、responsive image、HTML／CSSのdiagram／terminal、surface別accent、branch preview、rollback、無料運用が必要。初回releaseに管理画面、DB、auth、session、monorepoは不要。
- Foundation input: Astro static output、Astro component＋標準client script、JSON Content Collections、native CSS／Web Animations API、Node.js 26.13.1 LTS＋npm、Storybook／Vitest／Playwright／axe／Lighthouse CI、Cloudflare Workers Static Assets。exact dependencyはfoundationで互換性を確認して固定する。
- Foundation input: `npm ci`、`npm run dev`、`npm run storybook`、`npm run check`、`npm test`、`npm run test:e2e`、`npm run performance`、`npm run build`、`npm run check:all`を再現可能なscriptとして成立させる。
- Remaining: なし。Netlify cutoverは外部service変更を伴うrelease taskへ明示的に延期する。
- Next action: T-005のapplication foundation planについてowner承認を得る。
- Do not touch: application code、dependencies、production／hosting設定。
