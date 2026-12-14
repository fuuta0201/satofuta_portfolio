# T-004: 情報設計とvisual directionを確定する

| 項目 | 内容 |
| --- | --- |
| Status | done |
| Phase | P3 |
| Linked specs | `G-001`, `G-003`, `K-001`, `K-002`, `K-005`, `FR-001`, `FR-002`, `FR-004`〜`FR-011`, `QR-001`, `QR-002`, `QR-005`, `QR-006`, `IA-001`〜`IA-004` |
| Depends on | `T-002` |
| Template role | project |
| Owner review | required — 情報設計、visual、motion、ブランド表現はownerの判断が必要なため |
| Plan approval | approved |
| Review base | legacy-unrecorded |
| Review head | legacy-unrecorded |

## 目的

公開ポートフォリオの情報設計、visual direction、route、主要interaction／motionをownerとの対話で確定し、技術選定を体験要件から再開できる状態にする。

## Source context

- `docs/PROJECT.md`の`G-001`、`G-003`、`K-001`、`K-002`、`K-005`、`FR-*`、`QR-*`、experience and design system
- 関連task: `T-002`、後続task `T-003`

## Scope

### In scope

- ownerへ一度に論点を詰め込まず、情報量、route、探索体験、visual、motionについて順に質問して判断を得る。
- single page／multi page等のIA候補を比較し、About、Works、外部profile、戻り方、direct accessを設計する。
- 2〜3個のvisual directionを、言葉だけでなく比較可能な画面またはcode-native prototypeとして提示する。
- 選択した方向でhero、navigation、Works探索の代表画面をmobile／tablet／desktopで具体化する。
- motion、transition、pointer／keyboard、focus、reduced motion、loading／empty等のinteraction contractを定義する。
- design token候補、主要component contract、content hierarchy、画像要否を定義する。画像が必要になった時点で用途、枚数、寸法／比率、format、crop等をownerへ具体的に依頼する。
- `K-001`、`K-002`、`K-005`の5分間review用質問票と記録様式を固定する。
- 後続のframework／hosting比較に渡すrendering、hydration、routing、animation、asset要件を抽出する。

### Non-goals

- production framework、package manager、hostingの採用。
- production application、管理画面、認証、session、DB、monorepoの実装。
- 全Works本文、最終copy、全画像assetの完成。
- dependency導入、deploy、外部service設定。

## Implementation plan

1. 既存要件、`refactor/renewal`の参考構成、掲載content量をread-onlyで整理し、ownerへ一問ずつ確認する。
2. content hierarchyとroute／navigationのIA候補を2〜3案比較し、ownerが選べる形で提示する。
3. 選択IAに対してvisual directionを2〜3案作り、typography、color、density、grid、art direction、探索感を比較する。
4. ownerが選んだ方向をresponsiveな代表画面と主要interactionへ展開する。必要ならframework非依存のHTML／CSS／最小JavaScript prototypeを作る。
5. design tokens、component／motion contract、reduced-motion代替、content／asset要件、engineer review様式を正本へ記録する。
6. accessibility、responsive、主要journey、visual consistencyを検証し、独立review後にowner final reviewを行う。
7. 承認済みdesignから`T-003`の技術評価軸と必要spikeを更新する。

### Expected changes

- `docs/PROJECT.md`
- `docs/tasks/T-004-experience-design.md`
- owner承認後、必要な場合のみrepository内のdesign prototype artifact。新設前に`docs/PROJECT.md`の補助資料台帳へ登録する
- `docs/tasks/T-003-technology-selection.md`のhandoff／評価軸

### Red / Green / Refactor / Verify

- Red: route、visual、motion要件が未決定で、framework選定の根拠とポートフォリオ固有の見た目がない。
- Green: 複数案を比較し、ownerが選択したIA／visual／interaction proposalを代表画面で具体化する。
- Refactor: 装飾とcontent hierarchy、表現とaccessibility、design要件とframework実装を分離する。
- Verify: responsive review、keyboard／focus／reduced-motion contract、5分間review様式、project validator、independent review、owner approval。

### Risks and recovery

- Risk: 流行のvisualや演出がcontent理解と探索性を上回る。
- Recovery / rollback: 各表現を`G-001`／`G-003`／`K-*`へ対応付け、根拠が弱い装飾を除く。
- Risk: framework未決定のためprototypeがproduction codeとして再利用できない。
- Recovery / rollback: prototypeは判断artifactと割り切り、DOM／interaction contractだけを後続実装へ渡す。
- Risk: 画像制作がdesign判断を止める。
- Recovery / rollback: 初期比較はplaceholder／shapeで進め、採用方向で本当に必要になった画像だけ具体的に依頼する。

## Approval gate

- Plan presented: yes
- Approved by: owner
- Approved at: 2026-11-19 JST
- Approval covers: 一問ずつの要件確認、IA候補比較、visual direction比較、選択案のresponsive展開、motion／interaction contract、必要なprototype、検証、独立review
- Separate approval still required for: dependency導入、commit、push、deploy、外部サービス変更、破壊操作、scope拡張

承認前はdesign prototype、application code、dependency、configurationを変更しない。承認後は、合意したscope内で質問、IA比較、visual exploration、必要なprototype、検証、独立reviewまで進める。

## Acceptance criteria

- [x] About、Works、外部profile、探索導線、direct accessを含むIAとroute構成がowner承認される。
- [x] visual directionが複数案から比較され、選択理由と非採用理由が記録される。
- [x] hero、navigation、Works探索の代表画面がmobile／tablet／desktopで確認できる。
- [x] motion／transition、keyboard、focus、reduced motion、loading／emptyのcontractが定義される。
- [x] design tokens候補、主要component contract、content hierarchy、必要画像briefが記録される。
- [x] `K-001`、`K-002`、`K-005`の質問票と記録様式が再現可能になる。
- [x] framework／hosting選定へ渡す技術要件と必要spikeが明記される。
- [x] 独立reviewとowner final reviewが完了する。

## Verification

| command / review | result | evidence / limitations |
| --- | --- | --- |
| `python3 scripts/check_harness.py --mode project` | pass | 2026-11-21: `Harness validation passed (project mode).` |
| `python3 -m unittest scripts/test_check_harness.py` | pass | 2026-11-21: 23 tests、`OK` |
| `node --check design/prototypes/t004-visual-directions/prototype.js` | pass | 2026-11-21: exit 0 |
| `git diff --check` | pass | 2026-11-21: exit 0 |
| external link contract review | pass | 2026-11-21: prototype内の全12 external linksが`target="_blank"`、`rel="noreferrer"`、新しいtabを明示するaccessible nameを持つことを`rg`出力で確認 |
| Works technology source review | pass | 2026-11-21: Freestyle公開HTMLのNext.js asset／Tailwind utility、my-ramenとenvsampleの公開`package.json`、app-design-harness-templateの公開READMEを一次情報として、4 entryのtechnology metadataを確認 |
| independent review fix checks | pass | 2026-11-21: external link 12件のcontract、technology group 4件、device依存alt 0件をNodeで確認。mobile 500×844でGitHub導線を目視確認。非表示selector／撤回route参照なし（`rg` exit 1） |
| color contrast calculation | pass | 2026-11-21: light ink 17.59:1、muted 5.35:1、accent 5.49:1、dark ink 17.83:1、dark accent 6.19:1 |
| withdrawn detail route review | pass | 2026-11-21: prototypeと`PROJECT.md`に`freestyle.html`／`/works/[slug]`参照なし（`rg` exit 1） |
| Works capture dimension／content review | pass | 2026-11-22: ownerがFreestyle／my-ramenのmobile captureを各700×1428 pxで撮り直した。2枚とも秘密情報、browser chrome、cursor、開発用overlay、loading途中を含まず、主要見出しと代表画面が欠けないことを目視確認。後続実装では両作品のdesktop／mobile sourceをresponsiveに使い、production formatへ変換する |
| responsive visual review | pass | 2026-11-21: headless Chromeでdesktop 1440×1000、tablet 834×1112、mobile breakpoint 500×844をrenderして確認。mobileの見出しを21vwへ修正し、独立review後にGitHub導線を保持したheaderを再render。macOS環境では厳密な390px captureに制約があるためproduction実装時にbrowser testで再確認する |
| Freestyle detail visual review | not_applicable | 2026-11-21: responsive render後のowner reviewで、個人開発紹介には詳細routeが過剰と判断。prototypeとroute proposalを撤回し、一覧完結型へ変更 |
| keyboard／focus／reduced-motion contract review | pass | 2026-11-21: semantic link／button／nav、skip link、`:focus-visible`、単一DOM navigation、`prefers-reduced-motion`の静止contractを確認。production behaviorはframework選定後のinteraction testで再保証する |
| independent review | pass | 2026-11-21: 初回`changes_required`のmedium 2件／low 2件を修正し、同reviewerの再reviewでfindingなし、`pass` |

## Independent review

- Reviewer context: fresh / no implementation conversation
- Review range: legacy-unrecorded — immutable range導入前にreview済みのため正確なcommit境界は推測しない
- Verdict: pass
- 完了値: `pass` または `pass_with_non_blocking_findings`
- Findings: 初回medium 2件（mobileでGitHub profile導線消失、Worksにtechnology metadata欠落）、low 2件（responsive sourceとaltの不一致、external link件数／handoffの陳腐化）。全件修正済み。再reviewで新規findingなし。
- Re-review: 2026-11-21、同reviewerが修正後差分と検証証拠を確認し`pass`

## Owner review

- Required: yes
- Reason: IA、visual、motion、brand expression、画像要否は自動testで決められないため。
- Result: approved
- 完了値: `approved`

## Decisions and discoveries

- technologyを先に固定せず、承認済みexperience要件からframeworkとhostingを選ぶ。
- 初回releaseは公開portfolioの見た目と探索体験を優先し、管理画面は後続候補にする。
- 対話は一問ずつ進め、owner判断前に一つの案を既成事実化しない。
- IAはhybridとし、`/`にheroとAboutを一続きで置き、Worksは`/works`一覧へ分ける。初回releaseでは`/works/[slug]`を設けない。
- 初期viewportはheroをほぼ画面いっぱいにし、下端からAboutの一部を覗かせてscroll可能性を伝える。
- navigationはhero内で最小限に見せ、scroll後は現在地と主要導線を持つcompactなsticky headerへ変化させる。reduced motion／direct accessでは待ち時間なく利用可能にする。
- Aboutの後はFreestyle 栁屋商会だけを大きなfeatured workとして見せ、公開siteとWorks一覧へ誘導する。他3件はtopに小さく並べない。
- Works一覧は4作品を大きく縦に並べるeditorial layoutとし、通常のscroll／keyboardで順番に主役が切り替わる。横scrollを必須にしない。
- Works一覧では各作品の実物を表すvisualを主役にし、title、短い概要、担当範囲、種別、年を隣接させる。desktopではvisualを表示幅のおよそ3分の2、mobileではtextの直後に全幅で置き、visual内へ可読性に依存するtextを重ねない。
- 2026-11-21のowner reviewで、Cを展開したWorks一覧のvisual directionを承認した。
- Freestyle詳細prototypeをresponsiveに展開して比較した結果、ownerは個人開発の紹介に独立した詳細pageは不要と判断した。詳細route proposalとprototypeは撤回し、`/works`内でvisual、概要、役割、使用技術、公開site／GitHub linkまで完結させる。
- visualはeditorial／preciseを土台にし、digital laboratoryのtechnical label、状態表現、interactionを局所的に加える。
- color modeはlightを基本にし、featured workやtechnicalな発見箇所だけintentionalなdark sectionへ切り替える。theme toggleは設けない。
- typographyは日本語／英語ともmodern sansを主役にし、番号、metadata、技術情報だけmonospaceを使う。
- 共通accentはelectric blue系とし、link、focus、active state、technical labelへ限定する。exact valueはprototypeで比較する。
- motionはeditorial kineticを主軸にし、pointer等へ反応するlaboratory表現はheroまたはWorks内の1箇所だけに限定する。
- laboratory的なinteractive表現はHeroの1箇所だけに置き、第一印象として開発力と探索性を示す。Worksでは作品情報と外部導線の理解を優先し、同種のpointer演出を反復しない。
- Heroのtitle文字は可読性のため動かさず、背面のelectric blueの輪郭図形だけを反応させる。fine pointerではpointerへ少し遅れて追従し、touchでは最初のviewport内のscroll量へ僅かに連動し、`prefers-reduced-motion: reduce`では初期位置に静止する。操作や情報取得にinteractionを必須としない。
- visual directionはC「Kinetic Archive」を土台にする。決め手はlight baseとelectric blueを中心とする色使い、および傾き、非対称layout、italicを過剰にせず効かせたバランス。A／Bは比較案としてprototypeに残すが、本番方向としては展開しない。
- Cの傾きとitalicは見出し等の限定箇所へ使い、本文の可読性やlayoutの安定を崩すほど反復しない。形状変化は採用理由ではないため、局所的interactionとして意味がある場合だけ残す。
- 公開site、live app、GitHub等の外部linkは新しいtabで開き、視覚上の`↗`だけに依存せずaccessible nameで挙動を伝える。`target="_blank"`と`rel="noreferrer"`を一組のcontractとして検証する。

### Image brief

top featuredとWorks一覧で実物画面を主役にするため、UIを持つ2作品だけ次のcaptureを必要assetとする。browser chrome、cursor、開発用overlay、個人情報、secretは含めず、PNGの無劣化sourceとして用意し、production formatは後続taskでAVIF／WebP等へ変換する。

| Work | 用途 | 必要capture | source条件 | crop／alt |
| --- | --- | --- | --- | --- |
| Freestyle 栁屋商会 | top featured、Works一覧 | desktop 1枚: 2400×1500 px（8:5）、mobile 1枚: 1170×2532 px相当（約9:19.5） | 公開topの第一印象が伝わる同一時点の画面。site内写真は公開許諾済みの表示状態だけをcaptureする | 主要見出しとart directionを安全領域中央70%へ収める。altは画像内textの転記ではなく「FREESTYLE 栁屋商会トップページのdesktop／mobile表示」のように文脈を記述する |
| my-ramen | Works一覧 | desktop 1枚: 2400×1500 px（8:5）、mobile 1枚: 700×1428 px（約9:18.4） | 主要機能とapplicationらしさが分かる代表状態。sample dataだけを使用する | 主操作と結果を安全領域中央70%へ収め、altは代表状態と何ができる画面かを記述する |

app-design-harness-templateはtask lifecycle／正本構造をHTML／CSSで組むcode-native diagram、envsampleは入力`.env`から`.env.sample`が生成されるterminal表現を使い、現時点ではraster画像を要求しない。desktop 2枚は2026-11-20、mobile 2枚はownerが2026-11-22に撮り直した。productionでは両作品をdesktop／mobileの`picture` sourceでart directionする。my-ramen本体のresponsive品質はcapture artifactだけでは評価せず、本projectのscopeへ修正を混ぜない。

## Five-minute engineer review

実装に関与していないWeb engineer 3名へ、説明や誘導なしで開始URLだけを渡し、5分間自由に探索してもらう。design承認時はprototype、release前はproduction候補を使い、同じ質問と記録欄で比較する。

### Questions

1. この人物の現在の職種と、普段つくっているものを説明してください。
2. 強みだと感じた点を2つ挙げ、それぞれ画面上の根拠を示してください。
3. 覚えている制作物を2件以上挙げ、何をつくったものか説明してください。
4. デザイン力の根拠と開発力の根拠を、それぞれ1つ以上挙げてください。
5. サイト内で「こんな実装／表現もあるのか」と感じた発見を1つ挙げてください。
6. さらに詳しく見る価値を1〜5で評価し、理由を説明してください。

### Record format

| field | 記録内容 |
| --- | --- |
| session | 実施日、reviewer匿名ID、prototype／release revision |
| environment | device区分、viewport、browser、入力方式、reduced motion設定 |
| journey | 開始URL、訪問順、About到達、到達したWorks数、利用した外部link |
| comprehension | 職種／活動、強み2点、記憶したWorksと説明 |
| evidence | design力、開発力、発見として挙げた具体的要素 |
| rating | 1〜5評価、理由、迷った箇所 |
| result | `K-001`、`K-002`、`K-005`の各基準を満たしたか |

`K-001`は質問1〜3、`K-002`は質問4と6、`K-005`はjourney記録と質問5で判定する。reviewerへ正解や画面の見方を説明せず、観察者は操作を助けない。3名中2名以上の基準を各KPIへ適用する。

## Technology handoff

- public routeは`/`と`/works`の2つだけで、`/#about`へ直接到達できる。作品detail用dynamic routeは不要。
- 全contentはbuild時に静的HTMLへ含め、JavaScript無効でも人物像、4 Works、内部navigation、外部linkを利用可能にする。server runtime、SSR、runtime data fetchは体験要件からは不要。
- client enhancementはHeroの輪郭図形とsticky navigation stateに限定する。Heroはfine pointer／touch scrollを扱い、reduced motionでは静止する。Works一覧はhydrationを要求しない。
- profile、external links、Works 4件はUIから分離したschema付きcontentとし、ID、順序、summary、role、technology、optional links、media metadataをbuild時にvalidationする。
- responsive assetはFreestyleとmy-ramenのdesktop／mobile sourceを使い、width／heightまたはaspect-ratioを予約する。code-native diagram／terminalはHTML／CSSでrenderする。
- stylingはlight／dark surface別accent、fluid typography／spacing、限定的な傾きを表現できること。motion libraryはHero contractをCSS／Web APIで満たせない場合だけ比較する。
- hostingはstatic artifact、branch／PR preview、直前正常版へのrollback、無料運用を満たせばよい。管理画面、DB、auth、server session、monorepoは初回releaseの選定を複雑化させない。
- technology spikeが必要なのは、候補frameworkでHero enhancementを局所配信できるか、static artifactのasset／performance budgetを満たすかを公式資料だけで判断できない場合に限定する。

## Handoff

- Completed: plan approval、一覧完結型IA、C「Kinetic Archive」の選択、Hero interaction、画像brief／capture、top／Works一覧のstatic responsive prototype、独立review、owner final review。Freestyle詳細proposalは比較後に撤回。
- Remaining: なし。
- Next action: 承認済みexperience要件を入力に、T-003の技術選定planをownerへ提示する。
- Do not touch: production framework／hosting、dependencies、管理画面、外部service。
