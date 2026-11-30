# T-001: ハーネス導入とプロジェクト初期化

| 項目 | 内容 |
| --- | --- |
| Status | done |
| Phase | P0 |
| Linked specs | `G-001`, `G-002`, `HR-001`〜`HR-013`, `M-001`〜`M-007` |
| Depends on | none |
| Template role | project |
| Owner review | required — 旧applicationの撤去、刷新scope、既知の背景を確認するため |
| Plan approval | approved |
| Review base | legacy-unrecorded |
| Review head | legacy-unrecorded |

## 目的

既存portfolio repositoryへ開発ハーネスを安全に統合し、旧application codeを撤去して、要件定義から全面刷新を開始できるproject正本を成立させる。

## Source context

- `main`のtracked files、manifest、Astro config、公開contentとassets
- `refactor/renewal`のトップ画面構成
- `app-design-harness-template`のREADME、`T-001`、`T-003`、validator、repo-local Skills
- 2026-11-18のowner指示とplan approval

## Scope

### In scope

- `feature/site-renewal`上で、既存のAstro application、dependencies、assets、configを削除する。
- `AGENTS.md`、`.agents/skills/`、`.codex/`、`.github/`、`docs/`、validatorをファイル単位で統合する。
- `README.md`と`docs/PROJECT.md`をportfolio renewal用に初期化する。
- 既存content、assets、hosting候補、`refactor/renewal`の参考要素を移行対象一覧へ記録する。
- 次の要件定義taskを作成し、project mode、unit test、diff、独立reviewで検証する。

### Non-goals

- 新しいframework、package manager、CMS、test製品、hostingの決定または導入。
- 新しいUI、content、application codeの実装。
- commit、push、PR、deploy、repository／Netlify設定などの外部変更。

## Implementation plan

1. branch、working tree、remote、既存資産、導入元ハーネスをread-onlyで調査する。
2. ハーネス共通ファイルを統合し、テンプレート保守taskは持ち込まない。
3. ownerが破棄を承認した旧application filesを削除し、復旧元をGit履歴として記録する。
4. project正本を確認済み、仮説、未決定、要確認に分けて初期化する。
5. portfolio用README、移行inventory、decision、phase、次のready taskを整備する。
6. validator unit test、project mode、Python compile、whitespace／diffを検証する。
7. taskを`in_review`へ進め、fresh contextの独立agent reviewを実施する。
8. 妥当な指摘を修正して再検証し、ownerの承認済み範囲と照合して`done`にする。

### Expected changes

- `AGENTS.md`、`.agents/skills/`、`.codex/`、`.github/pull_request_template.md`
- `README.md`、`.gitignore`
- `docs/PROJECT.md`、`docs/tasks/`
- `scripts/check_harness.py`、`scripts/test_check_harness.py`
- 旧`src/`、`public/`、package／Astro config（削除）

### Red / Green / Refactor / Verify

- Red: template用placeholderとproject化前の文書はproject modeを満たさない。
- Green: project固有の正本、task索引、承認情報、次のready taskを成立させる。
- Refactor: 重複情報をtaskからPROJECTへ集約し、taskには実行計画と証拠だけを残す。
- Verify: validator unit test、project mode、Python compile、`git diff --check`、独立review。

### Risks and recovery

- Risk: 旧contentとassetsの再利用候補を失う。
- Recovery / rollback: `main`と`refactor/renewal`のGit履歴から個別に参照・復元する。
- Risk: template保守情報またはplaceholderが利用projectへ残る。
- Recovery / rollback: validator結果に従い、project固有の事実または明示した未決定へ置き換える。
- Risk: `.codex/config.toml`が現在のsessionへ即時反映されない。
- Recovery / rollback: 導入後にtrusted projectとして開き直し、Codexを再起動する。

## Approval gate

- Plan presented: yes
- Approved by: owner
- Approved at: 2026-11-18 JST
- Approval covers: 既存project向け導入手順、旧application filesの削除、ハーネス統合、project正本初期化、検証、独立review
- Separate approval still required for: dependency導入、commit、push、PR、deploy、GitHub／hosting設定変更、scope拡張

承認は2026-11-18の「ok。その手順で進めよう」により記録した。

## Acceptance criteria

- [x] project modeで必須のハーネスfilesが統合され、template保守taskが残らない。
- [x] 旧application code、assets、dependencies、framework configが新branchのtracked treeから削除される。
- [x] `docs/PROJECT.md`と実行taskに未解決placeholderが残らない。
- [x] 確認済み事実、仮説、未決定、要確認が区別される。
- [x] 既存content、assets、公開環境候補、参考構成が移行inventoryへ記録される。
- [x] 技術スタックとhostingが未決定のまま、評価基準と次のtaskが定義される。
- [x] validator unit test、project mode、Python compile、diff checkが成功する。
- [x] fresh contextの独立reviewが完了する。

## Verification

| command / review | result | evidence / limitations |
| --- | --- | --- |
| `python3 -m unittest scripts/test_check_harness.py` | pass | project mode用の22 testsが成功 |
| `python3 scripts/check_harness.py --mode project` | pass | `Harness validation passed (project mode).` |
| `python3 -m py_compile scripts/check_harness.py scripts/test_check_harness.py` | pass | exit 0 |
| `git diff --cached --check` | pass | stage済み差分にwhitespace errorなし |
| independent review | pass | 複数回の指摘修正後、22 testsとdone状態fixtureを含む再reviewでfindingなし |

## Independent review

- Reviewer context: fresh / no implementation conversation
- Review range: legacy-unrecorded — immutable range導入前にreview済みのため正確なcommit境界は推測しない
- Verdict: pass
- Findings: 初回のtest fixture依存、owner review混同、done gate不足、snapshot status依存を順次修正。最終reviewはfindingなし。
- Re-review: 2026-11-18 pass。T-001をdoneへ移行したfixtureでも22 tests成功を確認。

## Owner review

- Required: yes
- Reason: 旧applicationの撤去、全面刷新scope、保持する事実を含む。
- Result: approved
- Evidence: 2026-11-18、ownerが`.astro/`を不要と判断し、ignore指定の削除を依頼したうえで残る最終差分と移行inventoryを承認した。

## Decisions and discoveries

- 既存repository向け導入手順を採用し、Git履歴とremoteを維持する。
- ownerは旧application filesの全削除を許可し、`refactor/renewal`は構成の参考だけに限定した。
- frameworkとhostingは`T-002`以降で要件から比較する。
- 初回独立reviewで、template maintenance artifactsへ依存するvalidator testsと、plan approvalをowner reviewへ流用した点が指摘された。testsをproject fixtureへ移行し、owner reviewをpendingへ戻した。
- 再reviewで`done`完了gateの回帰test不足を指摘された。acceptance、verification、independent review、owner reviewを個別に壊すnegative testを追加した。
- 追加reviewでsnapshot mismatch testの`in_review`状態依存を指摘された。現在statusを動的に検出し、異なるstatusへ変更するtestへ修正した。
- owner判断により、技術選定前のbranchでは`.astro/`を保持せず、`.gitignore`にも登録しない。

## Handoff

- Completed: read-only inventory、branch作成、plan／owner approval、ハーネス統合、旧application撤去、project検証、独立review。
- Remaining: none。
- Next action: `T-002`のplanをownerへ提示する。
- Do not touch: `main`、`refactor/renewal`、Git remote、GitHub／Netlify設定、commit、push。
