# Repository instructions

このリポジトリは、Webサイト／Webアプリケーション開発の再利用可能なハーネステンプレートです。

## Source of truth

- 作業前に `docs/PROJECT.md` を読む。
- 背景、仕様、設計、phase、決定、未解決事項、現在地、task索引の正本は `docs/PROJECT.md` とする。
- taskごとのscope、計画、承認、受け入れ条件、検証証拠、review、handoffの正本は `docs/tasks/<ID>-<slug>.md` とする。
- 同じ情報を複数ファイルへ複製しない。補助文書が必要なら、理由・所有情報・パスを `docs/PROJECT.md` の補助資料台帳へ登録する。
- 実装変更で仕様・判断が変わる場合は `docs/PROJECT.md`、taskの進捗・検証結果が変わる場合はtask fileを同じ変更単位で更新する。

## Standard workflow

1. `git status`、適用される指示、`docs/PROJECT.md`、対象コードを読み、既存変更を保護する。
2. 対応する仕様IDとtask IDを特定し、`PROJECT.md` の索引からtask fileを読む。存在しなければ、実装前に `docs/tasks/TEMPLATE.md` から作成して索引へ追加する。
3. read-only調査後、task fileへscope、非目標、変更予定箇所、実装計画、検証、risk、owner review要否を書く。
4. 計画をオーナーへ提示して停止し、明示的なOKをtask fileへ記録してから `in_progress` にする。
5. 承認済みscope内は、task fileに計画した次の1 commit分だけを実装し、test、修正、文書更新まで自動で進める。複数commit分を同時に実装しない。
6. リポジトリが定義するformat、lint、typecheck、unit、interaction、integration、E2E、build等から、そのcommit候補に該当する検証を実行する。
7. commit前に、会話履歴を継承しない別エージェントへ、現在のHEADとそのcommit候補の未commit差分全体の独立reviewを依頼する。指摘を解消し、必要な検証と再reviewを完了する。
8. オーナーへ変更／作成／削除fileと各目的、検証結果、独立review結果、commit予定message、影響を提示して停止する。明示的なOK後にだけcommitし、次のcommit単位へ進む。
9. task完了前は、task開始baseから最終commit候補までの変更全体も独立reviewし、証拠とowner review結果をtask fileへ記録してから `done` にする。

詳細な進行には `.agents/skills/app-development-harness/SKILL.md`、独立レビューには `.agents/skills/independent-change-review/SKILL.md` を使う。

## Git and GitHub collaboration

- local repositoryの確認・branch・diff・commitには `git` を使用してよい。GitHub上のPR、comment、repository設定などには `gh` を使用してよい。
- 1 commitのscopeは最大でも1 taskとし、完了したtaskの変更を未commitのまま次taskへ持ち越さない。taskが大きい場合は、独立して説明・検証・revertできるsubtask単位へさらに分割する。
- commitにはapplication code、test、task file、`docs/PROJECT.md`等、その変更を成立させる正本更新を同じ単位で含める。別taskの変更や未完了の変更を混在させない。
- task planには、人が目的と影響を理解でき、単独で検証・revertできるcommit checkpointを先に記載する。各checkpointは実装・検証・独立review後にオーナーへレビューを依頼し、明示的なOK後にだけcommitする。task planの承認だけでcommitは許可されない。
- commit message、code comment、PRのtitle／body／comment、documentationは日本語で記載する。固有名詞、識別子、command、API名は原表記を保ってよい。
- code commentはcodeから分かるwhatを言い換えず、制約、選択理由、直感に反する事情などのwhyを1〜2行で簡潔に書く。whyが不要ならcommentを追加しない。
- PRを作成・更新するときは必ず `.agents/skills/pull-request-workflow/SKILL.md` を使用し、概要、commitごとの実装内容、test内容、review観点を含む日本語本文を作る。
- `git commit`、`git push`、branch作成／切替／履歴改変、`gh pr create`／`edit`／`comment`／`merge`、`gh repo edit`など、local履歴、remote、共有履歴、現在branchに影響する操作は、対象と影響を提示し、明示承認後に実行する。`git add`はowner review用の差分を変えない範囲で使用できるが、commit許可とは扱わない。

## Specification-driven rules

- コードから推測した仕様と、承認済み仕様を混同しない。
- `ready` でないtask、またはplan approvalがないtaskを実装しない。ただし緊急修正は、理由・risk・暫定受け入れ条件・承認を先にtask fileへ記録すれば着手できる。
- 中央のタスク台帳で `in_progress` にするタスクは同時に1件とする。並行作業はそのタスク配下のsubtaskとして、担当範囲・ファイル所有権・統合条件を詳細欄に書く。
- 完了の主張には、観測したcommand結果または手動確認の証拠をtask fileへ残す。未実行、失敗、環境制約は隠さない。
- 仕様変更は既存タスクへ埋め込まず、仕様・受け入れ条件・影響タスクを先に更新する。

## Review gates

- 独立レビュー担当へ実装会話の要約、意図した答え、懸念点の誘導を渡さない。担当は `AGENTS.md`、`docs/PROJECT.md`、対象task file、task開始baseからreview時点headまでのcommit range、残存差分、コード、検証出力から自力で判断する。
- 独立レビュー担当は原則としてファイルを変更しない。重要度、根拠、該当箇所、再現／修正方向を報告する。
- 挙動、設定、公開API、データ、セキュリティ、受け入れ条件に影響する修正後は再レビューする。説明だけの修正は再レビューを省略できる。
- すべてのcommit候補でオーナーレビューを必須にする。自動testが十分でも、fileごとの目的、検証、独立review、commit予定messageを提示して明示的なOKを待つ。
- 視覚品質、コンテンツ、ブランド、事業ルール、法務、費用、外部サービス、本番公開など、人の判断が残る変更はcommit許可に加えて、その判断内容自体のowner reviewも要求する。

## Safety and scope

- 技術スタックやデプロイ先をテンプレートから決め打ちしない。変更可能性のある技術情報は公式一次資料で確認する。
- シークレット値をコード、文書、ログへ残さない。変数名、用途、保管場所だけを記録する。
- 承認済みplanはscope内のdependency導入、実装、検証、独立reviewまでを許可するが、local commitは許可しない。commit、push、deploy、外部サービス変更、データ移行、破壊操作、課金、scope拡張は、対象・影響・backup／rollbackを確認し、必要な明示承認後に実行する。
- ユーザーの既存変更を上書き、破棄、無関係に整形しない。
- 特定ツールの不足を理由に品質属性を省略しない。利用可能な手段へ置き換え、差分を記録する。

## Codex project configuration

- `.codex/config.toml` は承認後の通常実装を `workspace-write` sandbox内で進め、境界approvalをauto reviewへ送る。
- `.codex/rules/project.rules` はGit履歴・remote、GitHub操作、削除、package公開と代表的なwrapperを追加review対象にする。任意の子processを完全に捕捉する安全境界ではないため、外部操作の人間承認はこのruleだけに依存しない。
- Plan modeはconfigで強制されない。利用可能なsurfaceでは `/plan` を使い、利用できないsurfaceでも上記Plan gateを守る。
- `.codex` の変更はtrusted projectでのみ読み込まれ、変更後はCodexを再起動する。
