# Tasks

`docs/PROJECT.md` に定義された仕様とroadmapを、実装・検証できる単位へ分割して管理します。

## Ownership

- `docs/PROJECT.md`: 背景、目標、要件、設計、phase、意思決定、task索引の正本。
- `docs/tasks/<ID>-<slug>.md`: 1タスクのscope、計画、承認、受け入れ条件、検証証拠、review、handoffの正本。
- `docs/tasks/TEMPLATE.md`: 新規taskを作るときの雛形。実行対象ではありません。

タスク内容を `PROJECT.md` へ複製しません。`PROJECT.md` の索引行とtask fileのID、status、owner review区分は一致させます。

## Lifecycle

`planned → ready → in_progress → in_review → done`

- `planned`: 仕様または依存関係が未確定。
- `ready`: scope、非目標、計画、受け入れ条件、検証、必要権限が明確。
- `in_progress`: 計画がオーナー承認され、次の1 commit候補を実装・検証中、またはcommit前review待ち。
- `in_review`: 全checkpointの実装とcommit前reviewが完了し、task全体の独立review中。
- `blocked`: 理由と解除条件をtask fileへ記録する。
- `done`: 受け入れ条件、検証、独立review、必要なowner判断、正本更新が完了。

中央索引で `in_progress` にするtaskは1件だけです。並行作業は同じtask内のsubtaskとして、担当範囲と統合条件を記録します。

## Plan → Commit candidate → Review

1. Codexはread-onlyの事前調査を行い、task fileへ実装計画を記載する。
2. scope、変更予定ファイル、検証、risk、外部操作をオーナーへ提示して停止する。
3. オーナーの明示的なOKをtask fileのApproval gateへ記録し、summaryの`Plan approval`とstatusを更新する。承認者・日時・scopeはApproval gateだけを正本とし、summaryへ複製しない。
4. 承認されたscope内で、計画した次の1 commit分だけを実装、test、修正し、fresh contextの独立reviewまで自動で進める。
5. 独立review後、変更／作成／削除fileと各目的、検証、review結果、commit予定message、影響をオーナーへ提示して停止する。
6. オーナーの明示的なOK後にだけcommitし、task fileのCommit review logを更新して次のcommit単位へ進む。
7. scope拡張、仕様判断、資格情報、破壊操作、課金、外部状態変更も停止条件とし、task plan承認をcommit承認へ読み替えない。

CodexのUIでPlan modeを使える場合は `/plan` で開始します。`.codex/config.toml` はPlan modeを切り替えるものではなく、承認後のtool実行境界を設定します。

`Plan approval` は機械検証のため `pending`、`approved`、`rejected` のいずれかを使用します。`in_progress`、`in_review`、`done` は `approved` の場合だけ有効です。

## Template role

task summaryの`Template role`は、配布元だけに必要なtaskと利用プロジェクトに残すtaskを区別します。

- `maintenance`: ハーネステンプレート自体の保守task。Template Repositoryから生成したプロジェクトでは`T-001`でfileと索引行を削除します。
- `project`: 利用プロジェクトで実行・保持するtask。`T-001`自身と、初期化後に作るtaskはこちらを使います。

`docs/PROJECT.md`のdecision logも同様に`scope`を持ち、`template`のdecisionは`T-001`で削除し、`project`のdecisionだけを利用プロジェクトへ残します。project modeのvalidatorは`maintenance` taskとtemplate scopeのdecisionが残っている場合に失敗します。

`done` にする場合は、acceptance criteriaをすべてcheckし、Verificationのresultを `pass`、`passed`、`success`、`not_applicable` のいずれかにします。全checkpointのCommit review logはcandidate base、独立review、owner approval、commitを完了させ、task全体の独立reviewも `pass` または `pass_with_non_blocking_findings`、owner reviewのResultは `approved` とします。

Commit review logの最後のcommitとtask全体のReview headは、同じcommit内で自身のhashを事前に書けない場合だけ`self`を使用できます。次のcommit候補を作る際は、前checkpointの`self`を実hashへ置き換えます。
