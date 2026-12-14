# T-006: トップページのvertical sliceを実装する

| 項目 | 内容 |
| --- | --- |
| Status | done |
| Phase | P4 |
| Linked specs | `FR-001`〜`FR-007`, `FR-009`〜`FR-011`, `QR-001`〜`QR-006`, `D-001`〜`D-003`, `UI-001`〜`UI-004`, `UI-006`, `UI-007` |
| Depends on | `T-004`, `T-005` |
| Template role | project |
| Owner review | required — visual、copy、motionと全commit候補をownerが確認するため |
| Plan approval | approved |
| Review base | `b8ad4f9` |
| Review head | `b689d83` |

## 目的

`/`を、Hero、About、Freestyle 栁屋商会のfeatured work、Works一覧への導線まで一続きで利用できる最初のproduction vertical sliceとして完成させる。JavaScriptなしでも人物像と代表実績を理解でき、progressive enhancementが有効な環境では、承認済みC「Kinetic Archive」のHero表現とcompact navigationを体験できる状態にする。

## Source context

- `docs/PROJECT.md`の`G-001`、`G-003`、`J-001`、関連`FR-*`／`QR-*`、8〜10節
- `docs/tasks/T-004-experience-design.md`のC「Kinetic Archive」、Image brief、Technology handoff
- `docs/tasks/T-005-application-foundation.md`のapplication／content／test foundation
- 補助資料: `design/prototypes/t004-visual-directions/index.html`と`styles.css`。判断artifactとして参照し、production codeをそのまま移植しない

## Scope

### In scope

- profile contentを、現職、Webアプリ／Webサイト開発、個人開発、関心領域、高専の電子制御専攻と深層学習研究の最小限の背景として、UIから分離したJSONとschemaで表現する。公開copyは確認済み事実だけから作り、commit前にownerが確認する。
- Hero、About、featured workを責務別のAstro componentへ分け、`src/pages/index.astro`はContent Collectionsから検証済みdataを渡すcomposition境界にする。
- C「Kinetic Archive」のlight base、electric blue、限定的な傾き／italic、明確なgrid、featured workのdark surfaceをproduction responsive layoutとして実装する。
- Heroの初期viewportで氏名、職種、About／featured workへの導線を認識でき、下端から次sectionの存在を感じられる構成にする。
- Freestyleのdesktop／mobile captureをresponsive `picture`で使い、text情報、公開site、`/works`への導線を画像失敗時にも利用可能にする。
- 単一DOMのprimary navigationを、hero上の最小表示からscroll後のcompact sticky stateへprogressive enhancementする。direct access、no-JS、keyboard focusではnavigationを待ち時間なく利用可能にする。
- Hero titleは固定し、装飾輪郭だけをfine pointerへ遅れて追従させる。touchでは初期viewport内のscrollへ僅かに連動し、reduced motionでは初期位置へ静止する。
- 常設品質gateをPrettier、ESLint、Astro／TypeScript、production buildへ限定し、unit、interaction、E2E、Lighthouse等の過剰な環境を撤去する。
- owner visual review用にdesktop、tablet、mobileのlocal production buildを確認し、copy、hierarchy、motion、responsiveの判断結果をtaskへ記録する。

### Non-goals

- `/works`一覧のproduction visual、4作品の個別layout、diagram／terminal表現は実装しない。既存foundation routeとtopからの導線だけを維持する。
- 作品detail route、Contact、Skills一覧、theme toggle、CMS、管理画面、API、DB、auth、session、analyticsを追加しない。
- React／Vue、GSAP、Motion等のdependencyを追加しない。承認済みのAstro component、native CSS、標準DOM／Web APIで実装する。
- OGP画像、最終favicon、独自domain、Cloudflare／Netlify設定、deploy、production切り替えは行わない。
- 新しい画像をownerへ依頼しない。T-004で確認済みのFreestyle desktop／mobile captureを使用する。
- T-004 prototypeのreview switcher、A／B案、仮のstatus copy、座標labelを要件として持ち込まない。

## Implementation plan

1. profile schema／JSONと既存top skeletonを照合し、確認済み事実だけを持つcontent contract、heading順、landmark、link、no-JS時の読む順序をproduction buildで確認する。
2. Hero、About、Featured workをAstro componentへ分離し、`index.astro`をcontent取得／validation／compositionだけへ整理する。
3. global tokenとcomponent scoped styleを整理し、320pxからdesktopまでのC「Kinetic Archive」responsive visual、dark surface、responsive media、focus／contrastを実装する。
4. Hero装飾とsticky navigationを標準client scriptでprogressive enhancementし、fine pointer、touch scroll、keyboard focus、direct access、reduced motion、no-JSを手動確認する。
5. `npm run check`でformat、lint、Astro／TypeScript、production buildを実行し、desktop、tablet、mobileのowner visual reviewを完了する。

### Commit checkpoints

1. `feat: トップページ基盤と軽量開発環境を整備` — semantic contentとcomponent分割を実装し、常設品質gateをformat、lint、Astro／TypeScript、buildへ限定する。
2. `feat: トップページのresponsive visualを実装` — 承認済みvisual direction、responsive layout、Freestyle media、focus／contrastを実装し、desktop／tablet／mobileのowner visual review候補を作る。
3. `feat: Heroとnavigationのprogressive enhancementを実装` — 輪郭図形のpointer／touch response、compact sticky navigation、reduced motion／no-JS fallbackを実装し、manual reviewとhandoffを完了する。
4. `fix: navigationの現在地とprofile導線を改善` — task全体reviewで判明したcurrent sectionとGitHub iconの不足を補正し、owner interaction reviewとtask完了reviewを記録する。

### Expected changes

- `src/content/site/profile.json`、`src/content/schema.ts`、`src/content/validate.ts`
- `src/pages/index.astro`
- `src/components/`配下のHero、About、Featured work、Navigation、Work media
- `src/styles/global.css`とcomponent scoped style
- `package.json`、`package-lock.json`、不要になったtest／performance configuration
- `docs/PROJECT.md`、`docs/tasks/T-006-home-page-vertical-slice.md`、必要なREADME更新

### Red / Green / Refactor / Verify

- Red: 現在のtop skeletonはsemantic contentを表示するが、C「Kinetic Archive」のresponsive visual、Hero interaction、navigation stateが未実装で、品質環境は個人開発に対して過剰である。
- Green: build時に検証済みのprofile／featured workから、no-JSでも完結するHero→About→Featured work→Works導線を最小実装する。
- Refactor: content取得、semantic component、visual style、client enhancementを分離し、`/works`実装へ再利用できるtoken／link／media contractだけを共有する。
- Verify: Prettier、ESLint、Astro／TypeScript、production build、desktop／tablet／mobileの必要範囲の手動確認。

### Risks and recovery

- Risk: prototypeの見た目を忠実に移すことが目的化し、content hierarchyやresponsive安定性を損なう。
- Recovery / rollback: T-004のcomponent contractとowner visual reviewを優先し、review switcher等のprototype固有実装は移植しない。visual checkpointを単独でrevert可能にする。
- Risk: Heroのpointer／scroll scriptがmain thread、scroll、focus、Web Vitalsへ悪影響を与える。
- Recovery / rollback: static layoutをbaselineにし、装飾だけを`requestAnimationFrame`とmedia queryで局所強化する。budget未達ならinteraction checkpointをrevertして静止表現へ戻す。
- Risk: sticky headerのstate切替でnavigationが重複、不可視、focus不能になる。
- Recovery / rollback: navigation DOMを1つだけ保持し、stateはclass／data属性による表示変更に限定する。no-JS／focus時は常時利用可能な状態をbaselineにする。
- Risk: copy refinementが未確認の経歴や誇張を公開contentへ混ぜる。
- Recovery / rollback: `C-012`とowner発言で確認済みの事実だけを使用し、各copyを最初のcommit前owner review対象として一覧化する。

## Approval gate

- Plan presented: yes
- Approved by: owner
- Approved at: 2026-12-03 JST
- Approval covers: 確認済み事実からのprofile copy、Astro／native CSS／標準Web APIによる実装、local visual確認。2026-12-06にownerが品質環境の軽量化と、今回のcleanupに限るreview省略を追加指示
- Review waiver: owner approved — `feat: トップページ基盤と軽量開発環境を整備` — 2026-12-06の品質環境cleanupと同一commitに含むsemantic foundationは、ownerの明示指示により独立reviewを省略
- Separate approval still required for: 各commit、copy／visual／motionのowner判断、push、deploy、外部サービス変更、破壊操作、scope拡張

承認前はapplication code、test、dependency、configurationを変更しない。承認後は、上記commit checkpointを1つずつ実装・検証・独立reviewし、各checkpointのowner approval後にだけcommitして次へ進む。

## Acceptance criteria

- [x] `/`がHero、About、Freestyle featured work、`/works`導線をbuild時生成し、JavaScript無効でも人物像、代表実績、内部／外部linkを利用できる。
- [x] profile copyがUIから分離したschema付きJSONで管理され、現職と現在の活動を中心に、高専／研究歴は最小限の背景としてowner承認される。
- [x] C「Kinetic Archive」のlight base、electric blue、限定的な傾き／italic、dark featured sectionが320px、mobile、tablet、desktopでhierarchyと可読性を保つ。
- [x] 初期viewportで氏名、職種、About／featured workへの導線が認識でき、通常scrollで次のcontentへ進める。
- [x] Freestyleのdesktop／mobile sourceが適切に切り替わり、寸法予約、alt、画像失敗時のtext／link利用を保証する。
- [x] primary navigationが単一DOMで、keyboard、direct access、scroll後のcompact state、no-JS、reduced motionの各条件で利用できる。
- [x] Heroの装飾輪郭だけがfine pointer／touch scrollへ反応し、titleと操作要素は動かず、reduced motionでは静止する。
- [x] `npm run check`でPrettier、ESLint、Astro／TypeScript、production buildが成功し、不要なtest／performance dependencyと設定が残らない。
- [x] desktop、tablet、mobileのcopy／visual／motionがowner visual reviewを通過する。
- [x] task開始baseからのcommit rangeと残存差分を合わせた変更全体が独立reviewを通過し、正本とREADMEが実装結果に同期する。

## Verification

| command / review | result | evidence / limitations |
| --- | --- | --- |
| `npm ci` | pass | 2026-12-06: lockfileから394 packagesをclean install。旧構成の834 packagesから440 packages削減。npmはtransitive dependencyのlow severity 1件を報告 |
| `npm run check` | pass | 2026-12-06: Prettier、ESLint、`astro check` 16 filesで0 diagnostics、`/`、`/works`、`/404.html`のproduction buildが成功 |
| manual responsive／visual review | pass | 2026-12-08: ownerがlocal表示を反復確認し、About／featuredの改行を修正後にresponsive visualを承認。Codex側のbrowser capture制約によりtabletの独立画像証拠はない |
| `npm run check` | pass | 2026-12-06: responsive visual候補でPrettier、ESLint、`astro check` 16 files・0 diagnostics、3 routeのproduction buildが成功 |
| `git diff --check` | pass | 2026-12-06: whitespace errorなし |
| `python3 scripts/check_harness.py --mode project` | pass | 2026-12-06: test suiteを持たない軽量構成へrequired filesを更新し、project mode成功 |
| cleanup review | not_applicable | 2026-12-06のowner指示により、今回の品質環境cleanupは独立reviewを省略 |
| `npm run check` | pass | 2026-12-08: progressive enhancement候補でPrettier、ESLint、`astro check` 16 files・0 diagnostics、3 routeのproduction buildが成功 |
| production artifact review | pass | 2026-12-08: `/`の生成HTML／CSS／module scriptでnavigation DOMが1件、`IntersectionObserver`、`requestAnimationFrame`、pointer／touch分岐、reduced-motion CSS、no-JS baselineが存在することを確認 |
| manual motion review | pass | 2026-12-08: ownerがpointer／touch表現とruntime reduced-motion切替後の静止を確認し承認。Codex側のbrowser capture制約により独立画像証拠はない |
| post-review `npm run check` | pass | 2026-12-08 21:33 JST: motion lifecycle、responsive custom property、touch処理修正後にPrettier、ESLint、`astro check` 16 files・0 diagnostics、3 routeのproduction buildが成功 |
| post-review artifact review | pass | 2026-12-08: 修正後bundleでmedia queryの`change` listener、RAF cancel、listener／observer cleanup、desktop／mobileのoutline custom property、navigation DOM 1件を再確認 |
| navigation fix `npm run check` | pass | 2026-12-08: current sectionとsocial icon追加後にPrettier、ESLint、`astro check` 17 files・0 diagnostics、3 routeのproduction buildが成功 |
| manual interaction matrix | pass | 2026-12-08: ownerがscroll current state、`/#about` direct access、keyboard focus順、JavaScript無効、runtime reduced motion、screen reader読み上げ、Chrome／Safari／smartphone表示を確認し承認。Codex browser access host／native pipeは再試行後も利用不可 |
| final correction `npm run check` | pass | 2026-12-08: no-JS current state、外部遷移記号、checkpoint別review waiver修正後にPrettier、ESLint、`astro check` 17 files・0 diagnostics、3 routeのproduction buildが成功 |
| final harness／diff check | pass | 2026-12-09: `python3 scripts/check_harness.py --mode project`と`git diff --check`が成功 |

`done`ではresultを`pass`、`passed`、`success`、`not_applicable`のいずれかにする。

## Independent review

- Reviewer context: fresh / no implementation conversation
- Review range: `b8ad4f9..b689d83` + remaining uncommitted diff
- Verdict: pass_with_non_blocking_findings
- 完了値: `pass` または `pass_with_non_blocking_findings`
- Findings: 初回のmedium 2件（primary navigationのcurrent state／GitHub icon不足、手動interaction証拠不足）と、再reviewのmedium 2件（checkpoint別review waiver不足、no-JS時のroot現在地不足）、low 2件（GitHub導線の外部遷移記号不足、task-level owner状態矛盾）は解消。残存はtask外のowner変更`package.json`と生成物`.astro/`をcommit対象外にする運用上のlow findingのみ
- Re-review: 2026-12-09 pass_with_non_blocking_findings — `b8ad4f9..a36c910`と残存差分全体を再確認。runtime、accessibility、security、data contractに新たなfindingなし

## Owner review

- Required: yes
- Reason: 全commit候補に加え、公開copy、responsive visual、motion、brand表現を人が確認する必要があるため
- Result: approved
- 完了値: 全checkpointとvisual判断が承認済みなら`approved`

### Commit review log

| checkpoint | candidate base | independent review | owner result | commit |
| --- | --- | --- | --- | --- |
| `feat: トップページ基盤と軽量開発環境を整備` | `b8ad4f9` | not_applicable | approved | `c843c4c` |
| `feat: トップページのresponsive visualを実装` | `c843c4c` | pass_with_non_blocking_findings | approved | `88be418` |
| `feat: Heroとnavigationのprogressive enhancementを実装` | `88be418` | pass_with_non_blocking_findings | approved | `a36c910` |
| `fix: navigationの現在地とprofile導線を改善` | `a36c910` | pass_with_non_blocking_findings | approved | `b689d83` |

## Decisions and discoveries

- 最初のproduction vertical sliceは`/`とし、Hero→About→featured work→`/works`導線を端から端まで成立させる。4作品のWorks一覧は次taskへ分離する。
- T-004 prototypeはvisual判断artifactであり、production component構造やcopyをそのまま正本化しない。
- 新dependencyと新画像なしで、T-005 foundationと確認済みcaptureだけを使う。
- profileの表示名、Hero statement、About背景はJSONへ分離する。背景copyは、高専の電子制御専攻と深層学習研究、現在の業務／個人開発という確認済み事実だけを使用する。
- 2026-12-06のowner指示により、常設品質gateはformat、lint、Astro／TypeScript、production buildへ限定し、unit、interaction、E2E、Lighthouseと関連fixtureを撤去する。
- Cloudflare公開CLIは通常開発／buildに不要なため`wrangler` dependencyを外し、公開taskで必要になった時点に導入する。static artifact契約の`wrangler.jsonc`は保持する。
- responsive visual checkpointの独立reviewでは、Heroとheaderの合計が100svhでAboutが覗かない点、dark surfaceのmetadata labelが約4.08:1でWCAG AAを下回る点を修正した。Heroを94svhへ縮め、labelを56% opacity・計算上約5.92:1へ変更し、再reviewは`pass`。
- owner visual reviewでAbout見出しを「Webを、／考えて、つくる。」、featured titleを「Freestyle／栁屋商会」の2行に固定した。改行位置はcomponentへ埋め込まずcontent schemaで管理し、About本文は現在の業務・個人開発を簡潔に示すcopyへ更新した。
- owner review中に`package.json`の`dev` scriptへ`--host`が追加され、`.astro/`が生成された。owner側の確認用変更として保護し、このcheckpointのcommit対象には含めない。
- copy／schema変更後の独立reviewは`pass_with_non_blocking_findings`。`.astro/`がignoreされず誤stageの余地がある点だけが非blocking findingだが、owner方針により`.gitignore`へ追加せず、選択的stageでcommit対象外にする。
- owner visual reviewでAbout見出しの2行目がPC／SPとも途中で折り返すことを確認したため、各content lineをblock要素にし、行内折り返しを禁止した。mobile用font sizeは維持し、320pxでも指定した2行構成を優先する。
- progressive enhancementは新dependencyを増やさず、navigationを`IntersectionObserver`、Hero装飾を`requestAnimationFrame`とpointer media queryで実装した。navigation DOMとHero titleは動かさず、no-JS／unsupported browserでは静的baseline、reduced motionではHero scriptを起動しない。
- progressive enhancementの初回独立reviewでは、runtimeでreduced motionへ変更した際に停止しない点、760px以下のfine pointerでCSSがx／y追従を上書きする点を修正した。motion処理をmedia query変更時に開始／停止するlifecycleへ整理し、responsive初期位置もcustom propertyへ統一した。touch scrollはHeroがviewportと交差する間だけlayout read／style writeする。
- progressive enhancementの再reviewは`pass_with_non_blocking_findings`。runtimeのblocking findingは解消し、残存findingはowner変更の`package.json`と生成物`.astro/`を選択的stageで除外する運用上の注意だけ。
- task全体reviewで、navigationのcurrent sectionとGitHub iconが承認済みcontractに不足している点を修正した。Hero／About／Featuredを既存の単一`IntersectionObserver`で監視し、Top／About／Worksへ`aria-current="location"`を反映する。profile iconはservice dataからGitHub／将来のZenn／Qiita表示を選ぶ。
- ownerはnavigation修正後のmanual interaction matrixを確認し、current state、direct access、keyboard focus、no-JS、runtime reduced motion、screen reader、代表browserを承認した。
- task全体再reviewで、root routeのno-JS baselineへTopの`aria-current`を追加し、GitHub iconへ外部遷移記号を併記した。review waiverは対象checkpoint名を必須にし、別checkpointへ流用できないvalidator contractへ修正した。

## Handoff

- Completed: plan approval、4 checkpointの実装・検証・独立review・owner review、responsive visual／motion、progressive enhancement、navigation current state／social icon修正、`npm run check`、artifact review、harness check。
- Remaining: なし。
- Next action: PROJECT索引へ次のimplementation taskを追加し、計画をowner reviewへ提示する。
- Do not touch: `/works`本実装、作品detail、production hosting、Netlify、domain／DNS、管理画面、DB、auth、session、CMS、analytics。
