# T-008: Works一覧をproduction実装する

| 項目 | 内容 |
| --- | --- |
| Status | done |
| Phase | P4 |
| Linked specs | `G-001`, `G-003`, `J-001`, `FR-002`, `FR-003`, `FR-005`〜`FR-008`, `FR-010`, `FR-011`, `QR-001`, `QR-002`, `QR-004`〜`QR-006`, `IA-002`〜`IA-004`, `UI-002`〜`UI-007` |
| Depends on | `T-004`, `T-005`, `T-006` |
| Template role | project |
| Owner review | required — Worksのvisual、content hierarchy、responsive表現と全commit候補を確認するため |
| Plan approval | approved |
| Review base | `cb7d860` |
| Review head | `205f023` |

## 目的

`/works`を、4作品の実物・構造・道具を大きな縦方向のeditorial layoutで巡回できるproduction pageとして完成させる。作品detail routeを設けず、各作品の概要、役割、使用技術、利用可能な外部linkを一覧内で理解できる状態にする。

## Source context

- `docs/PROJECT.md`の関連`G-*`、`FR-*`、`QR-*`、8〜10節
- `docs/tasks/T-004-experience-design.md`のWorks一覧contract、Image brief、Technology handoff
- `docs/tasks/T-005-application-foundation.md`のcontent／asset contract
- `docs/tasks/T-006-home-page-vertical-slice.md`のtoken、navigation、media実装

## Scope

### In scope

- Freestyleとmy-ramenのdesktop／mobile PNG sourceをWebPへ変換し、responsive `picture`と寸法予約を維持したproduction assetへ置き換える。
- app-design-harness-templateをtask lifecycleのcode-native diagram、envsampleを`.env`から`.env.sample`を生成するterminal表現として実装する。
- 4作品を承認済み順序で縦に並べ、desktopではvisualを主役にした非対称grid、mobileでは本文直後の全幅visualとしてresponsiveに仕上げる。
- title、概要、役割、種別、年、技術、公開可能なlinkを一覧内で完結させ、keyboard／focus／画像失敗／no-JSでも利用可能にする。
- light base、限定的なdark surface、electric blue、monospace metadata、限定的な傾き／italicをトップと一貫させる。

### Non-goals

- 作品detail route、CMS、管理画面、API、DB、auth、sessionを追加しない。
- 新しい画像をownerへ依頼せず、確認済み4枚のsourceとcode-native表現だけを使う。
- Works固有のpointer追従、横scroll必須UI、client framework、animation dependencyを追加しない。
- 掲載作品、順序、外部URL、未確認の成果や担当範囲を変更しない。
- deploy、hosting、domain／DNS、現行Netlifyの変更を行わない。

## Implementation plan

1. image schema／validationをWebPへ対応させ、4枚を変換してJSON参照を更新する。diagram／terminalのsemantic markupとcode-native visualを完成させる。
2. Works introと4 entryをdesktop／tablet／mobileのeditorial gridへ展開し、dark surface、typography、spacing、image art directionを仕上げる。
3. external link、focus、現在地、no-JS、画像失敗時、reduced motion、主要viewportを確認し、copy／visualのowner reviewとtask全体reviewを完了する。

### Commit checkpoints

1. `feat: Works一覧のmedia表現を実装` — WebP responsive asset、code-native diagram／terminal、media schema／validationを独立して成立させる。
2. `feat: Works一覧のresponsive visualを実装` — 承認済みeditorial directionを4作品へresponsiveに適用する。
3. `feat: Works一覧の導線と仕上げを実装` — navigation、external link、focus、fallback、visual review結果とtask完了証拠を反映する。

### Expected changes

- `public/images/works/`
- `src/content/schema.ts`、`src/content/validate.ts`、`src/content/works/*.json`
- `src/components/WorkMedia.astro`とWorks用component
- `src/pages/works.astro`
- `src/styles/global.css`
- `docs/PROJECT.md`、`docs/tasks/T-007-local-network-dev-server.md`、`docs/tasks/T-008-works-page.md`

### Red / Green / Refactor / Verify

- Red: `/works`はdataを順に出す初期skeletonで、PNGが約4.9MiB、diagram／terminalとresponsive hierarchyがproduction品質に達していない。
- Green: 4作品のmedia、本文、技術、linkをstatic HTMLと軽量assetで一覧表示する。
- Refactor: media contract、entry composition、responsive visualを分離し、contentをJSONから取得する境界を維持する。
- Verify: `npm run check`、asset形式／寸法／容量、生成HTML、keyboard／focus、desktop／tablet／mobileのowner visual review、harness validation、独立review。

### Risks and recovery

- Risk: WebP変換で文字やUI screenshotの可読性が落ちる。
- Recovery / rollback: source PNGはGit履歴から復元可能にし、可読性と容量を確認して品質を調整する。
- Risk: 4つの大きなvisualが初期表示とscroll performanceを悪化させる。
- Recovery / rollback: width／height、responsive source、lazy loadingを維持し、不要なclient JavaScriptを追加しない。
- Risk: diagram／terminalが装飾に留まり作品理解を深めない。
- Recovery / rollback: JSONのlabelと作品固有の処理だけを表現し、意味のないanimationやgeneric placeholderを除く。
- Risk: visual優先でheading、link、focus順やmobileの読み順を崩す。
- Recovery / rollback: semantic DOMをbaselineにし、CSS gridだけでvisual順を調整する。

## Approval gate

- Plan presented: yes
- Approved by: owner
- Approved at: 2026-12-09 JST
- Approval covers: 3つのcommit checkpoint、既存4画像のWebP変換、code-native media、responsive visual、導線／fallback、軽量品質gate、独立review
- Separate approval still required for: push、deploy、外部サービス変更、破壊操作、課金、scope拡張

各checkpointは実装・検証・独立review後に変更file、検証、review結果、commit予定message、影響をownerへ提示し、明示的なcommit承認後にだけcommitする。

## Acceptance criteria

- [x] 4作品が承認済み順序で表示され、各作品のtitle、概要、役割、種別、技術、存在する年と公開linkを一覧内で確認できる。
- [x] Freestyleとmy-ramenがWebPのdesktop／mobile sourceをviewportに応じて切り替え、寸法予約、alt、lazy loadingを維持する。
- [x] app-design-harness-templateのlifecycle diagramとenvsampleのterminalが作品固有の処理をcode-nativeに表現し、accessible labelを持つ。
- [x] desktop、tablet、mobileでvisual hierarchy、可読性、通常scroll、semanticな読み順を保ち、横scrollを必須にしない。
- [x] keyboard focus、current page、external link、no-JS、画像失敗時、reduced motionで情報と操作を失わない。
- [x] 新しいclient dependencyや常設test layerを追加せず、`npm run check`とharness validationが成功する。
- [x] 各checkpointとtask全体が独立reviewを通過し、owner visual reviewが完了する。

## Verification

| command / review | result | evidence / limitations |
| --- | --- | --- |
| `npm run check` | pass | 2026-12-09: media候補でPrettier、ESLint、`astro check` 17 files・0 diagnostics、3 routeのproduction buildが成功 |
| asset inspection | pass | 2026-12-09: 4枚がWebP VP8、desktop 2400×1500、mobile 700×1428。合計419,976 bytesで、変換前PNG約4.9MiBから約92%削減。代表desktop／mobileを目視し文字とUIの可読性を確認 |
| production artifact review | pass | 2026-12-09: `dist`は4枚のWebPだけを含み、`/`と`/works`のresponsive sourceがWebPを参照。diagram／terminalはstatic HTMLで生成 |
| manual responsive／visual review | pass | 2026-12-10: ownerがlocal `/works`のdesktop／mobile表示と、最終作品後の余白削除を確認し承認 |
| `python3 scripts/check_harness.py --mode project` | pass | 2026-12-09: media候補でproject mode成功 |
| `git diff --check` | pass | 2026-12-09: whitespace errorなし |
| responsive visual `npm run check` | pass | 2026-12-09: editorial grid候補でPrettier、ESLint、`astro check` 17 files・0 diagnostics、3 routeのproduction buildが成功 |
| responsive visual browser review | pass | 2026-12-10: ownerがlocal `/works`のdesktop／mobile表示を確認し承認。Codex browser access hostが利用不能なため独立capture証拠はない |
| final candidate `npm run check` | pass | 2026-12-10: article labelと外部link state追加後にPrettier、ESLint、`astro check` 17 files・0 diagnostics、3 routeのproduction buildが成功 |
| final artifact contract review | pass | 2026-12-10: 4 articleと4 `aria-labelledby`、外部link 6件の`target="_blank"`／`rel="noreferrer"`を生成HTMLで確認。本文とlinkは画像より前のstatic HTMLに残り、戻り導線はsticky headerへ集約 |
| post-review `npm run check` | pass | 2026-12-10: 存在する年へのacceptance正確化とvisited state追加後にPrettier、ESLint、`astro check` 17 files・0 diagnostics、3 routeのproduction buildが成功 |
| post-review harness／diff check | pass | 2026-12-10: visited修正後に`python3 scripts/check_harness.py --mode project`と`git diff --check`が成功 |
| visited contrast calculation | pass | 2026-12-10: light `#6046c7`／`#f7f7f4`は6.12:1、dark `#b7a4ff`／`#0b0b0d`は9.15:1 |
| owner final review | pass | 2026-12-10: ownerが提示済みmanual matrixを確認し、Works introを事実ベースの「制作物をご紹介します。」へ修正する条件で最終reviewを承認。screen reader実機未確認はsemantic HTMLのstatic evidenceを代替とするresidual riskとして受容 |

`done`ではresultを`pass`、`passed`、`success`、`not_applicable`のいずれかにする。

## Independent review

- Reviewer context: fresh / no implementation conversation
- Review range: `cb7d860..205f023` + remaining uncommitted diff
- Verdict: pass_with_non_blocking_findings
- 完了値: `pass` または `pass_with_non_blocking_findings`
- Findings: 初回medium 1件（tablet、keyboard focus、screen reader、画像失敗、reduced motion、代表browserの手動証拠不足）はowner manual matrixとresidual risk受容で解消。残存low 1件はPROJECT next actionの同期だけで、完了文書更新時に修正
- Re-review: 2026-12-10 pass_with_non_blocking_findings — `cb7d860..46cbf04`と残存差分全体を確認し、blocking finding／code defectなし

## Owner review

- Required: yes
- Reason: 各commit候補に加え、Worksのvisual、copy、responsive hierarchyを人が確認する必要があるため
- Result: approved
- 完了値: 全checkpointとvisual判断が承認済みなら`approved`

### Commit review log

| checkpoint | candidate base | independent review | owner result | commit |
| --- | --- | --- | --- | --- |
| `feat: Works一覧のmedia表現を実装` | `cb7d860` | pass | approved | `c130241` |
| `feat: Works一覧のresponsive visualを実装` | `c130241` | pass | approved | `46cbf04` |
| `feat: Works一覧の導線と仕上げを実装` | `46cbf04` | pass | approved | `205f023` |

## Decisions and discoveries

- `/works`の初期skeletonと既存JSON contractを土台にするが、production visualとmedia表現はT-004の承認済みdirectionから作り直す。
- source PNGはGit履歴から復元できるため、public配信には変換後WebPだけを残し、未使用PNGをartifactへ含めない。
- WebPは`cwebp` quality 84で変換し、4枚合計を419,976 bytesまで削減した。schemaとbuild時validationはWebP signature、VP8／VP8L／VP8X寸法を検証する。
- media checkpointの独立reviewは初回`changes_required`。commit承認手順の矛盾とcode-native mediaの詳細textがaccessibility treeから除外される点を修正し、semantic `figure`／`figcaption`と可視`ol`／`pre`へ変更した。再reviewはfindingなしの`pass`。
- responsive visualはdesktopで4/8、tabletで5/7の非対称gridとsticky copy、mobileでsemantic順の1 columnへ切り替える。code-native mediaはmobileで縦方向へ展開し、Works固有のclient JavaScriptを追加しない。
- responsive visual checkpointの独立reviewは初回`pass_with_non_blocking_findings`。Freestyleの分割見出しにsemanticな空白を追加し、生成HTMLを正本どおり`Freestyle 栁屋商会`へ修正した。再reviewはfindingなしの`pass`。
- ownerは2026-12-10にlocalのdesktop／mobile表示を確認し、responsive visual checkpointを承認した。
- final checkpointでは各articleを見出しで命名し、本文と外部linkを画像の成否やJavaScriptに依存させない。owner reviewで一覧終了後の独立footerは不要と判断し、戻り導線は既存のsticky headerへ集約した。
- 年は確認済みの作品だけ表示し、未確認のenvsample／my-ramenへ推測値を追加しない。external linkはlight／dark surface別のvisited色で既訪問先を識別できるようにする。
- final checkpointの独立reviewでは、年のacceptance表現とvisited state不足を修正した。再reviewは`pass_with_non_blocking_findings`で、残存findingは修正後検証証拠の記録不足だけだったためtask fileへ同期した。
- owner指摘でWorks終了後の独立footerと白い余白を削除し、戻り導線をsticky headerへ集約した。再reviewはcontract regressionなしの`pass`。
- owner final reviewでWorks introの抽象的な説明を「制作物をご紹介します。」へ変更し、事実だけを示すcopyへ簡潔化した。

## Handoff

- Completed: 3 checkpointの実装・検証・独立review・owner review、task全体review、Works intro copy修正を完了。
- Remaining: なし。
- Next action: system verification／release準備taskを定義する。
- Do not touch: 作品detail、管理画面、DB、auth、deploy、hosting、domain／DNS、未確認content。
