# T-007: 開発serverをlocal networkへ公開する

| 項目 | 内容 |
| --- | --- |
| Status | done |
| Phase | P4 |
| Linked specs | `G-002`, `K-004`, `HR-003`〜`HR-005`, `HR-008` |
| Depends on | `T-005`, `T-006` |
| Template role | project |
| Owner review | required — 全commit候補でowner approvalを得る |
| Plan approval | approved |
| Review base | `b689d83` |
| Review head | `cb7d860` |

## 目的

`npm run dev`をlocalhost以外のlocal network端末からも利用できる設定としてrepositoryへ記録し、smartphone等でのlocal表示確認を追加optionなしで再現できるようにする。

## Source context

- `docs/PROJECT.md`の`G-002`、`K-004`、`HR-003`〜`HR-005`、`HR-008`
- 関連task: `T-005`のdevelopment foundation、`T-006`中にownerが追加した`package.json`の`--host`変更

## Scope

### In scope

- `package.json`の`dev` scriptへ追加済みの`astro dev --host`を、local network端末から確認するための正式な開発commandとして記録する。
- 再生成可能な`.astro/`を`.gitignore`へ追加し、通常のstatusとcommit候補から除外する。
- 通常の軽量品質gateとharness validationを実行し、T-006の`self`参照を実commit hashへ確定する。

### Non-goals

- port固定、HTTPS、router／firewall／tunnel／deploy設定を追加しない。`--host`自体は全interfaceへbindするため、network境界による到達制御は行わない。
- Astroが再生成する`.astro/`、`dist/`、local logやcacheをsource artifactとしてcommitしない。
- `/works`のproduction実装やUI変更へ着手しない。

## Implementation plan

1. `package.json`の`--host`を開発設定として保持し、`.astro/`を生成物としてignoreする。
2. format、lint、Astro／TypeScript、production build、harness validationを実行する。
3. commit候補を独立reviewし、owner review後に選択的にcommitする。

### Commit checkpoints

1. `chore: local開発環境の設定を整理` — `npm run dev`のhost bindingと`.astro/`の生成物除外、その判断・検証証拠を独立して記録する。

### Expected changes

- `package.json`
- `.gitignore`
- `docs/PROJECT.md`
- `docs/tasks/T-006-home-page-vertical-slice.md`
- `docs/tasks/T-007-local-network-dev-server.md`

### Red / Green / Refactor / Verify

- Red: `npm run dev`はloopbackだけへbindし、smartphone等の別端末から確認するには毎回option指定が必要である。
- Green: `dev` scriptを`astro dev --host`として記録し、`.astro/`をignoreする。
- Refactor: 追加wrapperや環境変数を設けず、Astro CLIの標準optionだけを使う。
- Verify: `npm run check`、`python3 scripts/check_harness.py --mode project`、`git diff --check`、独立review。

### Risks and recovery

- Risk: `--host`はLAN限定ではなく`0.0.0.0`で全interfaceへbindする。routerのport forwardingを変更しなくても、共有network、VPN、container等の構成によっては想定外の端末からdevelopment serverへ到達できる。
- Recovery / rollback: trustedなnetworkでだけ起動し、不要ならこのcommitをrevertしてloopback bindingへ戻す。router／firewall／tunnelは変更しない。

## Approval gate

- Plan presented: yes
- Approved by: owner
- Approved at: 2026-12-09 JST
- Approval covers: `--host`による全interface bind、trusted networkでの利用、`.astro/`のignore、task正本更新、検証、独立review
- Separate approval still required for: commit、push、deploy、外部サービス変更、破壊操作、scope拡張

承認済みscope内を実装・検証・独立reviewまで進め、commit前にfileごとの目的と証拠をownerへ提示する。

## Acceptance criteria

- [x] `npm run dev`がAstro CLIの`--host` optionを使用する。
- [x] `.astro/`がignoreされ、生成物やT-007外の変更がcommit候補へ混入しない。
- [x] `npm run check`、harness validation、diff checkが成功する。
- [x] commit候補が独立reviewとowner reviewを通過する。

## Verification

| command / review | result | evidence / limitations |
| --- | --- | --- |
| `npm run dev` | pass | 2026-12-09: commandが`astro dev --host`として実行され、既存dev serverのlocalhost URLとlocal network URL `192.168.0.28:4321`を案内した。server process自体は既存processを再利用 |
| `npm run check` | pass | 2026-12-09: Prettier、ESLint、`astro check` 17 files・0 diagnostics、3 routeのproduction buildが成功 |
| `python3 scripts/check_harness.py --mode project` | pass | 2026-12-09: task索引と正本contractを含むproject modeが成功 |
| `git diff --check` | pass | 2026-12-09: whitespace errorなし |
| `git check-ignore -v .astro/types.d.ts` | pass | 2026-12-09: `.gitignore`の`.astro/`規則に一致し、`git status --short`から生成物が除外された |

`done`ではresultを`pass`、`passed`、`success`、`not_applicable`のいずれかにする。

## Independent review

- Reviewer context: fresh / no implementation conversation
- Review range: `b689d83..cb7d860` + remaining uncommitted diff
- Verdict: pass_with_non_blocking_findings
- 完了値: `pass` または `pass_with_non_blocking_findings`
- Findings: 初回のmedium 1件（全interface bindのrisk説明不足）とlow 1件（`.astro/`除外証拠不足）は解消。再reviewのlow 1件（plan approvalとcommit approvalの記録矛盾）は文書上の明確化で解消
- Re-review: 2026-12-09 pass_with_non_blocking_findings — configuration、生成物除外、T-006の実hash確定を確認。blocking findingなし

## Owner review

- Required: yes
- Reason: 全commit候補でfileごとの目的、検証、独立review、commit予定message、影響を確認する
- Result: approved
- 完了値: 全checkpointが承認済みなら`approved`

### Commit review log

| checkpoint | candidate base | independent review | owner result | commit |
| --- | --- | --- | --- | --- |
| `chore: local開発環境の設定を整理` | `b689d83` | pass_with_non_blocking_findings | approved | `cb7d860` |

## Decisions and discoveries

- `.astro/`はschema、content data store、型定義、preview log等の再生成可能かつ変動するlocal artifactを含む。2026-12-09のowner指示で従来方針を更新し、`.gitignore`へ追加してstatusとcommit候補から除外する。
- `--host`はproduction artifactやhosting contractを変更しないが、development serverをLAN限定ではなく全interfaceへbindする。CLI helpと実processの`*:4321`で確認した。

## Handoff

- Completed: scope、全interface bindのowner判断、`.astro/`除外、dev server起動確認、機械検証、独立再review、owner reviewを完了。
- Remaining: なし。
- Next action: Works一覧のproduction実装taskを定義する。
- Do not touch: `.astro/`、port／HTTPS／tunnel／firewall、deploy、Works UI。
