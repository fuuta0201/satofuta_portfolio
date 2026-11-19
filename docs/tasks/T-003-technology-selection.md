# T-003: 技術スタックと公開基盤を選定する

| 項目 | 内容 |
| --- | --- |
| Status | planned |
| Phase | P2 |
| Linked specs | `G-002`, `G-003`, `FR-002`〜`FR-006`, `FR-009`〜`FR-011`, `QR-001`〜`QR-006`, `X-005`, `D-001` |
| Depends on | `T-002`, `T-004` |
| Template role | project |
| Owner review | required — stack、hosting、運用負荷、学習価値のtrade-offを確定するため |
| Plan approval | pending |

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

1. 要件から評価軸と必須条件を抽出し、比較対象を過不足なく選ぶ。
2. version、機能、無料枠、制限、security／maintenance状態を各製品の公式一次資料で確認する。
3. application、content、styling／motion、test、hostingの候補を比較し、必要な場合だけ限定spikeで不確実性を検証する。
4. 採用stack、system boundary、content contract、failure／recovery、deployment方針と不採用理由を正本へ記録する。
5. foundation taskに渡すversion正本、install／build／test要件、risk、検証項目を確定する。
6. project validatorとtraceabilityを検証し、独立reviewとowner reviewを行う。

### Expected changes

- `docs/PROJECT.md`
- `docs/tasks/T-003-technology-selection.md`
- spikeが承認範囲に含まれた場合のみ、task内で明示した一時的な検証artifact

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

- Plan presented: no — `T-004`完了後にexperience要件を取り込んで再提示する
- Approved by: pending
- Approved at: pending
- Approval covers: pending
- Separate approval still required for: dependency導入、commit、push、deploy、外部サービス変更、破壊操作、scope拡張

2026-11-19に承認された調査scopeではcandidate researchと独立reviewまで完了したが、ownerとの対話前に具体案を確定しすぎたため採用proposalを撤回した。`T-004`後にplanを再提示するまでapplication code、dependency、configurationを変更しない。

## Acceptance criteria

- [ ] application、content、styling／motion、test、hostingの採用案と不採用理由が、承認済みexperience要件へ追跡できる。
- [ ] hostingが通常運用、preview、build、配信を無料枠内で成立させ、超過時挙動と移行経路が明記される。
- [ ] contentがUIから分離され、source code編集、validation、preview、rollbackのcontractを持つ。
- [ ] WCAG 2.2 AA、performance budget、motion、browser compatibilityをfoundationで検証できるtoolchain案がある。
- [ ] server／client／build／external serviceの境界と、secret、failure、recoveryが定義される。
- [ ] 独立reviewとowner reviewが完了する。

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

## Verification

| command / review | result | evidence / limitations |
| --- | --- | --- |
| official primary-source review | pass | 上記Research evidence。変動するversion／free planはfoundation／release時に再確認する |
| npm registry version review | pass | `npm view`で候補packageのversion／enginesをread-only確認。dependencyは未導入 |
| technology spike | not_applicable | 撤回済みproposalでは不要と判断した。Voidのmonorepo／static publish trigger等、再選定時の未知には限定spikeを検討する |
| `python3 scripts/check_harness.py --mode project` | pass | 2026-11-19、`Harness validation passed (project mode).` |
| `python3 -m unittest scripts/test_check_harness.py` | pass | 2026-11-19、23 tests成功 |
| `python3 -m py_compile scripts/check_harness.py scripts/test_check_harness.py` | pass | 2026-11-19、exit 0 |
| `git diff --check` | pass | 2026-11-19、exit 0。tracked差分だけが対象 |
| `rg -n '[[:blank:]]+$' docs/PROJECT.md docs/tasks/T-003-technology-selection.md` | pass | 2026-11-19、matchなし（exit 1）。未追跡のT-003対象文書を含むtrailing whitespace検査 |
| decision traceability review | pass | 撤回済みAstro／Cloudflare proposalについて実施。次回選定の承認を意味しない |
| independent review | pass | 2026-11-19、撤回済みproposalの文書整合性review。次回選定は別途reviewする |

## Independent review

- Reviewer context: fresh / no implementation conversation
- Verdict: pass（withdrawn proposalの履歴）
- 完了値: `pass` または `pass_with_non_blocking_findings`
- Findings: 初回のmedium 1件（Workers Builds Free枯渇時の挙動／fallback不足）とlow 1件（未追跡文書のwhitespace証拠）を修正。2回目のmedium 2件（TypeScript／`@astrojs/check`非互換、version skew対策不足）を修正。3回目のmedium 1件（runtime／package manager／test等の比較根拠不足）を修正
- Re-review: 2026-11-19、fresh contextでpass。dependency導入、実build、Cloudflare rehearsalは後続taskの検証対象

## Owner review

- Required: yes
- Reason: stack、hosting、運用負荷、学習価値のtrade-offはowner判断を含む。
- Result: changes_requested — ownerとの対話とexperience designを先行して再選定する
- 完了値: `approved`

## Decisions and discoveries

- 候補は既存のAstro／Netlifyを前提にせず、承認済み要件への適合で比較する。
- CMS、analytics、有料hosting、初回releaseでの独自domainは候補から除外する。
- Astro、Next.js、native Void、Void + meta-framework等を未決定候補として扱う。hostingもCloudflare、Vercel、Netlify等をframeworkと一緒に再比較する。
- ownerは標準Web APIに近い開発へ関心があるが、必須条件ではなく選定軸とする。
- 初回releaseは公開portfolioを優先し、管理画面、認証、session、DB、monorepoは後続候補にする。
- 将来のWorks管理画面はDBへ投稿後、再buildで公開側へ静的反映できればよく即時反映は不要。
- Workers Builds Free枠の枯渇後処理は公式資料で確定できない。新規build不能としてreleaseを停止し、既存deploymentを維持して、local build＋direct deployまたは無料static host移行へ切り替える運用contractとする。
- TypeScriptは現行`@astrojs/check`のpeer contractに合わせ6を採用案とし、foundationで全toolchainの互換性を再確認する。
- version skewはhash名だけでは解消しないため、新旧assetを持つbridge versionからfinal versionへ切り替え、bridgeをrollback先にする。全拠点伝播を機械的に証明できない短時間のriskは受容・記録する。
- runtime、package manager、content、styling、motion、testを必要条件ごとに代替比較し、採用／不採用理由と一次資料を正本7.2へ追加した。
- 公式資料で選定に必要な不確実性を解消できたため、dependency導入を伴うspikeは行わない。

## Handoff

- Completed: 初回candidate researchと撤回理由の記録。
- Remaining: `T-004`の承認済みexperience要件を取り込み、対話形式でplanと候補比較を作り直す。
- Next action: `T-004`を実行する。
- Do not touch: application code、dependencies、production／hosting設定。
