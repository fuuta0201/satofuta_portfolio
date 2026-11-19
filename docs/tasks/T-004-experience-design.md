# T-004: 情報設計とvisual directionを確定する

| 項目 | 内容 |
| --- | --- |
| Status | in_progress |
| Phase | P3 |
| Linked specs | `G-001`, `G-003`, `K-001`, `K-002`, `K-005`, `FR-001`, `FR-002`, `FR-004`〜`FR-011`, `QR-001`, `QR-002`, `QR-005`, `QR-006`, `IA-001`〜`IA-004` |
| Depends on | `T-002` |
| Template role | project |
| Owner review | required — 情報設計、visual、motion、ブランド表現はownerの判断が必要なため |
| Plan approval | approved |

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

- [ ] About、Works、外部profile、探索導線、direct accessを含むIAとroute構成がowner承認される。
- [ ] visual directionが複数案から比較され、選択理由と非採用理由が記録される。
- [ ] hero、navigation、Works探索の代表画面がmobile／tablet／desktopで確認できる。
- [ ] motion／transition、keyboard、focus、reduced motion、loading／emptyのcontractが定義される。
- [ ] design tokens候補、主要component contract、content hierarchy、必要画像briefが記録される。
- [ ] `K-001`、`K-002`、`K-005`の質問票と記録様式が再現可能になる。
- [ ] framework／hosting選定へ渡す技術要件と必要spikeが明記される。
- [ ] 独立reviewとowner final reviewが完了する。

## Verification

| command / review | result | evidence / limitations |
| --- | --- | --- |
| `python3 scripts/check_harness.py --mode project` | not_run | task／正本更新後に実行する |
| `python3 -m unittest scripts/test_check_harness.py` | not_run | validator regressionを確認する |
| responsive visual review | not_run | representative mobile／tablet／desktopで確認する |
| keyboard／focus／reduced-motion contract review | not_run | prototypeがある場合は操作し、ない場合はcontractをreviewする |
| independent review | not_run | fresh contextで実施する |

## Independent review

- Reviewer context: fresh / no implementation conversation
- Verdict: not_run
- 完了値: `pass` または `pass_with_non_blocking_findings`
- Findings: pending
- Re-review: pending

## Owner review

- Required: yes
- Reason: IA、visual、motion、brand expression、画像要否は自動testで決められないため。
- Result: pending
- 完了値: `approved`

## Decisions and discoveries

- technologyを先に固定せず、承認済みexperience要件からframeworkとhostingを選ぶ。
- 初回releaseは公開portfolioの見た目と探索体験を優先し、管理画面は後続候補にする。
- 対話は一問ずつ進め、owner判断前に一つの案を既成事実化しない。

## Handoff

- Completed: task plan draft、依存task `T-002`、technology先行proposalの撤回。
- Remaining: plan approval、IA／visual exploration、prototype、review。
- Next action: planをownerへ提示し、承認後に最初のIA質問から開始する。
- Do not touch: production framework／hosting、dependencies、管理画面、外部service。
