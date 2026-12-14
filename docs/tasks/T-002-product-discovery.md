# T-002: 要件と移行対象を確定する

| 項目 | 内容 |
| --- | --- |
| Status | done |
| Phase | P1 |
| Linked specs | `G-001`〜`G-003`, `FR-001`〜`FR-011`, `QR-001`〜`QR-006`, `M-001`〜`M-009`, `W-001`〜`W-006` |
| Depends on | `T-001` |
| Template role | project |
| Owner review | required — portfolioの目的、閲覧者、公開content、成功条件を確定するため |
| Plan approval | approved |
| Review base | legacy-unrecorded |
| Review head | legacy-unrecorded |

## 目的

portfolio renewalの優先利用者、期待行動、content、情報設計、品質基準、現行資産の保持／変更／廃止方針を、技術選定に使える粒度で確定する。

## Source context

- `docs/PROJECT.md`の`G-*`、`K-*`、`U-*`、`J-*`、`FR-*`、`QR-*`、`M-*`、open questions
- `main`と`refactor/renewal`のGit履歴
- ownerが提供する現在の経歴、実績、公開目的、運用条件

## Scope

### In scope

- 優先利用者、利用状況、主要journey、期待する次の行動の決定。
- 公開するprofile、skills、works、contactと、既存assets／URLの保持方針決定。
- route／screen候補、初期viewport要件、responsive／motion方針の要件化。
- accessibility、performance、compatibility、privacy、更新頻度、費用の判断基準作成。
- technology／hosting選定taskへ渡す評価軸と検証可能なacceptance criteriaの確定。

### Non-goals

- framework、CMS、hosting製品の最終選定。
- visual design、design tokens、production UI、application codeの実装。
- production、DNS、Netlify、GitHub設定の変更。

## Implementation plan

1. 現行contentとassetsをGit履歴から構造化して棚卸しする。
2. ownerへ、目的、優先利用者、公開情報、更新運用、費用／privacy制約を確認する。
3. journeys、requirements、quality attributes、success measuresを観測可能な条件へ更新する。
4. 各既存資産をpreserve／change／retireへ分類し、未確認事項を残す。
5. 技術選定taskのscope、候補比較軸、必要なspikeを作成する。
6. PROJECT、task、validatorを検証し、独立reviewとowner reviewを行う。

### Expected changes

- `docs/PROJECT.md`
- `docs/tasks/T-002-product-discovery.md`
- 後続のtechnology selection task file

### Red / Green / Refactor / Verify

- Red: 現状は利用者、success、公開content、品質予算が仮説／未決定である。
- Green: ownerが判断できる選択肢と観測可能な要件を正本へ記録する。
- Refactor: content詳細と永続仕様の重複を除き、必要なら登録済み補助文書へ分離する。
- Verify: project mode、requirements traceability review、independent review、owner approval。

### Risks and recovery

- Risk: 古いcontentを現在の事実として扱う。
- Recovery / rollback: Git履歴は証拠候補に限定し、owner未確認情報は公開仕様へ昇格しない。
- Risk: 技術やvisualの好みが利用者outcomeより先行する。
- Recovery / rollback: requirement IDとjourneyに紐付かない決定を後続taskへ送らない。

## Approval gate

- Plan presented: yes
- Approved by: owner
- Approved at: 2026-11-18 JST
- Approval covers: 現行contentとassetsの棚卸し、product requirements、品質基準、移行方針、後続technology task、検証、独立review
- Separate approval still required for: application実装、dependency導入、外部service操作、commit、push、deploy、scope拡張

承認前はproduct仕様を確定せず、read-only inventoryと質問設計までに留める。

## Acceptance criteria

- [x] 優先利用者、主要journey、期待する次の行動がowner承認済みである。
- [x] 公開contentと既存資産のpreserve／change／retireが分類される。
- [x] success measuresとquality attributesに検証方法がある。
- [x] 初期viewport構成の目的とresponsive条件が要件化される。
- [x] technology／hosting比較に必要な評価軸と後続taskが定義される。
- [x] 独立reviewとowner reviewが完了する。

## Verification

| command / review | result | evidence / limitations |
| --- | --- | --- |
| `python3 -m unittest scripts/test_check_harness.py` | pass | 2026-11-19、23 tests成功。task追加に追従するfixtureとindexed taskのwhitespace検査を追加 |
| `python3 scripts/check_harness.py --mode project` | pass | 2026-11-19、project mode成功 |
| `python3 -m py_compile scripts/check_harness.py scripts/test_check_harness.py` | pass | 2026-11-19、構文検証成功 |
| `git diff --check` | pass | 2026-11-19、tracked差分のwhitespace errorなし。未追跡のrequired／indexed task filesはproject validatorが直接検査する |
| requirements traceability review | pass | `G-*`→`J-*`→`FR-*`／`QR-*`→検証方針と、`T-003`の評価軸を確認 |
| independent review | pass | 2026-11-19、初回4件を修正し、fresh context re-reviewで残存findingなし |

## Independent review

- Reviewer context: fresh / no implementation conversation
- Review range: legacy-unrecorded — immutable range導入前にreview済みのため正確なcommit境界は推測しない
- Verdict: pass
- Findings: 初回のmedium 2件、low 2件を修正。re-reviewで残存findingなし。
- Re-review: pass — 23 tests、project mode、Python compile、diff checkと正本／task整合を再確認。

## Owner review

- Required: yes
- Reason: portfolioの目的、対象者、公開content、brand、successはowner判断である。
- Result: approved

## Decisions and discoveries

- `refactor/renewal`の初期viewport構成は、採用済みUIではなく要件候補として評価する。
- technologyとhostingはこのtaskの承認済み要件を入力に選定する。
- 最優先の閲覧者は、採用・協業等の文脈を問わず成果を評価するエンジニアとする。
- portfolio自体を一つの代表作品とし、デザイン力と開発力の双方を具体的な品質から判断できることを成功条件にする。
- 最優先の行動は応募やcontactではなくサイト内の巡回と発見とし、継続する個人開発・制作物だと感じられる体験にする。
- AboutとWorksは主要contentとして残す。独立Skillsと星評価は廃止し、使用技術を各Worksの背景、役割、判断、成果へ統合する。
- 独立Contactとメールアドレス直書きは廃止する。GitHubをicon導線として保持し、Zenn／Qiita等の外部発信先を将来追加できるcontractにする。
- WorksはFreestyle 栁屋商会、my-ramen、envsample、app-design-harness-templateの4件とし、BUYMA自動出品ツールと旧portfolioは掲載対象から外す。
- Worksの表示優先順位はFreestyle 栁屋商会、app-design-harness-template、envsample、my-ramenの順とする。
- Aboutは現職のWebフロントエンド業務、Web application／site開発、個人開発、関心領域を中心にし、学生時代は高専電子制御専攻と深層学習研究の短い背景に留める。
- 過去の制作経験にはWeb application、Web site、LPを含める。
- smartphone／tablet／PCの最新主要browserを対象とする。motionは作品性のため積極的に使えるが、reduced motion、同等の情報／操作、非阻害性を必須にする。
- 旧profile画像、作品screenshot、OGP、faviconは流用せず刷新する。画像はdesign／content上の必要性が確定した時点で、用途、枚数、具体的なpixel寸法または比率、format、crop等を明示してownerへ依頼する。
- CMSは導入せず、ownerがsource codeを直接編集してcontentを更新する。profile／Works等のデータはcomponentへ埋め込まず、JSON、Markdown、TypeScript等の独立した構造化fileとして管理し、具体的な形式はtechnology taskで決定する。
- hostingは通常運用を無料枠内で成立させ、deploy serverへ費用をかけないことを必須条件にする。独自domainは初回releaseの必須条件にせず、必要性が生じた場合に取得を検討する。
- access analytics、分析用Cookie、tracking scriptは導入しない。
- 公開pageはWCAG 2.2 AAをaccessibility基準とする。
- performance budgetは主要pageのmobile Lighthouse Performance 90以上、LCP 2.5秒以下、INP 200ms以下、CLS 0.1以下とし、motion／演出も予算内に収める。

## Handoff

- Completed: product要件、移行対象、品質基準、後続technology task、機械検証、独立review、owner final approval。
- Remaining: なし。
- Next action: `T-003`のplanをownerへ提示する。
- Do not touch: application code、dependencies、production／hosting設定。
