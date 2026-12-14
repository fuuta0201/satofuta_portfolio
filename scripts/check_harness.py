#!/usr/bin/env python3
"""repository harnessを変更せず検証する。"""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path


COMMON_REQUIRED_FILES = (
    ".gitignore",
    ".codex/config.toml",
    ".codex/rules/project.rules",
    "README.md",
    "AGENTS.md",
    "docs/PROJECT.md",
    "docs/tasks/README.md",
    "docs/tasks/TEMPLATE.md",
    "docs/tasks/T-001-project-initialization.md",
    ".agents/skills/app-development-harness/SKILL.md",
    ".agents/skills/app-development-harness/agents/openai.yaml",
    ".agents/skills/independent-change-review/SKILL.md",
    ".agents/skills/independent-change-review/agents/openai.yaml",
    ".agents/skills/pull-request-workflow/SKILL.md",
    ".agents/skills/pull-request-workflow/agents/openai.yaml",
    ".github/pull_request_template.md",
    "scripts/check_harness.py",
)

TEMPLATE_REQUIRED_FILES = (
    "docs/tasks/T-000-harness-template.md",
    "docs/tasks/T-002-repository-collaboration-rules.md",
    "docs/tasks/T-003-harness-adoption.md",
)

REQUIRED_FILES = COMMON_REQUIRED_FILES + TEMPLATE_REQUIRED_FILES

REQUIRED_HEADINGS = (
    "## 0. Current snapshot",
    "## 1. Background and problem",
    "## 2. Outcomes, scope, and success",
    "## 3. Users and journeys",
    "## 4. Requirements",
    "## 5. Constraints and external dependencies",
    "## 6. Existing-state inventory and preservation",
    "## 7. Technology decisions",
    "## 8. Architecture and contracts",
    "## 9. Experience and design system",
    "## 10. Verification strategy",
    "## 11. Delivery and operations",
    "## 12. Roadmap and task ledger",
    "## 13. Decision log",
    "## 14. Open questions and risks",
    "## 15. Task evidence and handoff",
    "## 16. Supplementary document registry",
)

REQUIRED_HARNESS_REQUIREMENT_IDS = tuple(
    f"HR-{number:03d}" for number in range(1, 14)
)

VALID_TASK_STATUSES = {
    "planned",
    "ready",
    "in_progress",
    "in_review",
    "blocked",
    "done",
}

COMPLETE_VERIFICATION_RESULTS = {"pass", "passed", "success", "not_applicable"}
COMPLETE_REVIEW_VERDICTS = {"pass", "pass_with_non_blocking_findings"}
COMPLETE_COMMIT_REVIEW_VERDICTS = COMPLETE_REVIEW_VERDICTS | {"not_applicable"}
LEGACY_REVIEW_RANGE_TASK_IDS = {"T-001", "T-002", "T-003", "T-004"}

REQUIRED_PR_HEADINGS = (
    "## 概要",
    "## 実装内容",
    "## テスト内容",
    "## レビュー観点",
)

REQUIRED_TASK_HEADINGS = (
    "## 目的",
    "## Source context",
    "## Scope",
    "## Implementation plan",
    "## Approval gate",
    "## Acceptance criteria",
    "## Verification",
    "## Independent review",
    "## Owner review",
    "## Decisions and discoveries",
    "## Handoff",
)

TEMPLATE_README_SNIPPETS = (
    "## 新規プロジェクトへ導入する",
    "gh repo create OWNER/REPOSITORY",
    "--template fuuta0201/app-design-harness-template",
    "## 既存プロジェクトへ導入する",
    "Template role: maintenance",
    "python3 scripts/check_harness.py --mode project",
)


def legacy_review_range_allowed(
    task_id: str, status: str, review_base: str, review_head: str
) -> bool:
    return (
        task_id in LEGACY_REVIEW_RANGE_TASK_IDS
        and status == "done"
        and review_base == "legacy-unrecorded"
        and review_head == "legacy-unrecorded"
    )


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--root",
        type=Path,
        default=Path.cwd(),
        help="Repository root (default: current directory)",
    )
    parser.add_argument(
        "--mode",
        choices=("template", "project"),
        default="project",
        help="Template permits placeholders; project rejects them.",
    )
    return parser.parse_args()


def section(project_text: str, start: str, end: str) -> str:
    lines = project_text.splitlines()
    try:
        start_index = lines.index(start) + 1
    except ValueError:
        return ""
    try:
        end_index = lines.index(end, start_index)
    except ValueError:
        end_index = len(lines)
    return "\n".join(lines[start_index:end_index])


def task_rows(project_text: str) -> list[tuple[str, str, str, str]]:
    rows: list[tuple[str, str, str, str]] = []
    ledger = section(project_text, "### 12.3 Tasks", "## 13. Decision log")
    in_index_table = False
    for line in ledger.splitlines():
        stripped = line.strip()
        if not in_index_table:
            if re.fullmatch(r"\|\s*ID\s*\|.*", stripped):
                in_index_table = True
            continue
        if not stripped.startswith("|"):
            break
        if re.fullmatch(r"\|(?:\s*:?-+:?\s*\|)+", stripped):
            continue
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if len(cells) >= 6 and re.fullmatch(r"T-\d{3,}", cells[0]):
            task_path = cells[3].strip("`")
            rows.append((cells[0], cells[4], task_path, cells[5]))
    return rows


def registered_supplementary_files(project_text: str) -> set[str]:
    registry = project_text.split("## 16. Supplementary document registry", 1)
    if len(registry) != 2:
        return set()
    registered: set[str] = set()
    for line in registry[1].splitlines():
        if not line.lstrip().startswith("|"):
            continue
        first_cell = line.strip().strip("|").split("|", 1)[0].strip()
        match = re.fullmatch(r"`(docs/[^`|]+)`", first_cell)
        if match:
            registered.add(match.group(1))
    return registered


def table_data_rows(markdown: str) -> list[list[str]]:
    """Markdown tableからheaderとseparatorを除いたdata rowを返す。"""
    rows: list[list[str]] = []
    for line in markdown.splitlines():
        stripped = line.strip()
        if not stripped.startswith("|"):
            continue
        if re.fullmatch(r"\|(?:\s*:?-+:?\s*\|)+", stripped):
            continue
        cells = [cell.strip() for cell in stripped.strip("|").split("|")]
        if cells and cells[0].lower() not in {"command / review", "項目"}:
            rows.append(cells)
    return rows


def commit_checkpoint_messages(task_text: str) -> list[str]:
    plan = section(task_text, "### Commit checkpoints", "### Expected changes")
    return re.findall(r"^\d+\. `([^`]+)` — ", plan, re.MULTILINE)


def commit_review_rows(task_text: str) -> list[list[str]]:
    owner_review = section(
        task_text, "## Owner review", "## Decisions and discoveries"
    )
    review_log = section(owner_review, "### Commit review log", "## End")
    return [
        row
        for row in table_data_rows(review_log)
        if row and row[0].lower() != "checkpoint"
    ]


def decision_rows(project_text: str) -> list[list[str]]:
    decisions = section(
        project_text, "## 13. Decision log", "## 14. Open questions and risks"
    )
    return [
        row
        for row in table_data_rows(decisions)
        if row and re.fullmatch(r"ADR-\d{3,}", row[0])
    ]


def main() -> int:
    args = parse_args()
    root = args.root.resolve()
    errors: list[str] = []
    warnings: list[str] = []
    whitespace_checked: set[str] = set()

    required_files = (
        REQUIRED_FILES if args.mode == "template" else COMMON_REQUIRED_FILES
    )
    for relative in required_files:
        path = root / relative
        if not path.is_file():
            errors.append(f"missing required file: {relative}")
            continue
        for line_number, line in enumerate(
            path.read_text(encoding="utf-8").splitlines(), start=1
        ):
            if line.endswith((" ", "\t")):
                errors.append(f"trailing whitespace: {relative}:{line_number}")
        whitespace_checked.add(relative)

    project_path = root / "docs/PROJECT.md"
    if project_path.is_file():
        project_text = project_path.read_text(encoding="utf-8")

        for heading in REQUIRED_HEADINGS:
            if not re.search(rf"^{re.escape(heading)}$", project_text, re.MULTILINE):
                errors.append(f"missing PROJECT heading: {heading}")

        for requirement_id in REQUIRED_HARNESS_REQUIREMENT_IDS:
            if not re.search(
                rf"^\| {re.escape(requirement_id)} \|",
                project_text,
                re.MULTILINE,
            ):
                errors.append(f"missing harness requirement: {requirement_id}")

        placeholders = sorted(set(re.findall(r"\{\{[^{}]+\}\}", project_text)))
        if args.mode == "project" and placeholders:
            preview = ", ".join(placeholders[:5])
            suffix = " ..." if len(placeholders) > 5 else ""
            errors.append(f"unresolved project placeholders: {preview}{suffix}")
        if args.mode == "template" and not placeholders:
            warnings.append("template mode found no {{...}} placeholders")

        rows = task_rows(project_text)
        if not rows:
            errors.append("no task rows found in section 12.3")
        ids = [task_id for task_id, _, _, _ in rows]
        duplicate_ids = sorted({task_id for task_id in ids if ids.count(task_id) > 1})
        if duplicate_ids:
            errors.append(f"duplicate task IDs: {', '.join(duplicate_ids)}")

        invalid_statuses = sorted(
            {status for _, status, _, _ in rows if status not in VALID_TASK_STATUSES}
        )
        if invalid_statuses:
            errors.append(f"invalid task statuses: {', '.join(invalid_statuses)}")

        active = [task_id for task_id, status, _, _ in rows if status == "in_progress"]
        if len(active) > 1:
            errors.append(
                "multiple in_progress tasks without machine-verifiable ownership: "
                + ", ".join(active)
            )

        indexed_task_paths: set[str] = set()
        indexed_statuses = {task_id: status for task_id, status, _, _ in rows}
        for task_id, status, relative, index_owner in rows:
            path_match = re.fullmatch(
                r"docs/tasks/(T-\d{3,})-[a-z0-9-]+\.md", relative
            )
            if not path_match:
                errors.append(f"invalid task path for {task_id}: {relative}")
                continue
            if path_match.group(1) != task_id:
                errors.append(
                    f"task filename ID mismatch for {task_id}: {relative}"
                )
            indexed_task_paths.add(relative)
            task_path = root / relative
            if not task_path.is_file():
                errors.append(f"missing indexed task file: {relative}")
                continue
            task_text = task_path.read_text(encoding="utf-8")
            if relative not in whitespace_checked:
                for line_number, line in enumerate(
                    task_text.splitlines(), start=1
                ):
                    if line.endswith((" ", "\t")):
                        errors.append(
                            f"trailing whitespace: {relative}:{line_number}"
                        )
                whitespace_checked.add(relative)
            if not re.search(rf"^# {re.escape(task_id)}:", task_text, re.MULTILINE):
                errors.append(f"task heading ID mismatch: {relative}")
            for heading in REQUIRED_TASK_HEADINGS:
                if not re.search(rf"^{re.escape(heading)}$", task_text, re.MULTILINE):
                    errors.append(f"missing task heading in {relative}: {heading}")
            status_match = re.search(r"^\| Status \| ([^|]+) \|$", task_text, re.MULTILINE)
            if not status_match:
                errors.append(f"missing task status row: {relative}")
            elif status_match.group(1).strip() != status:
                errors.append(
                    f"task status mismatch for {task_id}: index={status}, "
                    f"file={status_match.group(1).strip()}"
                )
            owner_match = re.search(
                r"^\| Owner review \| (required|not_required)(?:\s|—|\|)",
                task_text,
                re.MULTILINE,
            )
            if not owner_match:
                errors.append(f"missing owner review classification: {relative}")
            elif owner_match.group(1) != index_owner:
                errors.append(
                    f"owner review mismatch for {task_id}: "
                    f"index={index_owner}, file={owner_match.group(1)}"
                )
            elif status != "done" and index_owner != "required":
                errors.append(
                    f"active task must require owner review before commit: {relative}"
                )
            if task_id not in LEGACY_REVIEW_RANGE_TASK_IDS:
                checkpoints = commit_checkpoint_messages(task_text)
                commit_reviews = commit_review_rows(task_text)
                if not checkpoints:
                    errors.append(f"task lacks commit checkpoints: {relative}")
                if len(commit_reviews) != len(checkpoints):
                    errors.append(
                        f"commit review log count mismatch in {relative}: "
                        f"checkpoints={len(checkpoints)}, reviews={len(commit_reviews)}"
                    )
                review_sequence_open = False
                incomplete_commit_reviews = False
                self_commits = 0
                previous_completed_commit = ""
                self_commit_index: int | None = None
                last_nonfuture_index = -1
                repository_head = ""
                if (root / ".git").exists():
                    repository_head_result = subprocess.run(
                        ["git", "-C", str(root), "rev-parse", "HEAD"],
                        check=False,
                        capture_output=True,
                        text=True,
                    )
                    if repository_head_result.returncode == 0:
                        repository_head = repository_head_result.stdout.strip()
                task_review_base_match = re.search(
                    r"^\| Review base \| `?([^`|]+)`? \|$",
                    task_text,
                    re.MULTILINE,
                )
                task_review_base = (
                    task_review_base_match.group(1).strip()
                    if task_review_base_match
                    else ""
                )
                for review_index, (checkpoint, review_row) in enumerate(
                    zip(checkpoints, commit_reviews)
                ):
                    if len(review_row) != 5:
                        errors.append(
                            f"invalid commit review row in {relative}: {checkpoint}"
                        )
                        continue
                    label, candidate_base, verdict, owner_result, commit = review_row
                    label = label.strip("`")
                    candidate_base = candidate_base.strip("`")
                    commit = commit.strip("`")
                    if label != checkpoint:
                        errors.append(
                            f"commit review checkpoint mismatch in {relative}: "
                            f"plan={checkpoint}, log={label}"
                        )
                    is_future = (
                        candidate_base == "pending"
                        and verdict == "not_run"
                        and owner_result == "pending"
                        and commit == "pending"
                    )
                    if is_future:
                        review_sequence_open = True
                        incomplete_commit_reviews = True
                        continue
                    last_nonfuture_index = review_index
                    if review_sequence_open:
                        errors.append(
                            f"commit review checkpoints are out of order in {relative}: "
                            f"{checkpoint}"
                        )
                    if not re.fullmatch(r"[0-9a-f]{7,40}", candidate_base):
                        errors.append(
                            f"invalid commit candidate base in {relative}: {checkpoint}"
                        )
                    if verdict == "not_run":
                        if owner_result != "pending" or commit != "pending":
                            errors.append(
                                f"unreviewed commit candidate has advanced state in "
                                f"{relative}: {checkpoint}"
                            )
                        review_sequence_open = True
                        incomplete_commit_reviews = True
                    elif verdict in COMPLETE_COMMIT_REVIEW_VERDICTS:
                        waiver_pattern = (
                            r"^- Review waiver: owner approved — `"
                            + re.escape(checkpoint)
                            + r"` — .+$"
                        )
                        if verdict == "not_applicable" and not re.search(
                            waiver_pattern, task_text, re.MULTILINE
                        ):
                            errors.append(
                                f"waived commit review lacks explicit owner record in "
                                f"{relative}: {checkpoint}"
                            )
                        if owner_result == "pending" and commit == "pending":
                            review_sequence_open = True
                            incomplete_commit_reviews = True
                        elif owner_result != "approved" or not (
                            commit == "self"
                            or re.fullmatch(r"[0-9a-f]{7,40}", commit)
                        ):
                            errors.append(
                                f"reviewed commit lacks owner approval or commit reference "
                                f"in {relative}: {checkpoint}"
                            )
                    else:
                        errors.append(
                            f"invalid commit review verdict in {relative}: {checkpoint}"
                        )
                    if commit == "self":
                        self_commits += 1
                        self_commit_index = review_index
                    if (root / ".git").exists() and re.fullmatch(
                        r"[0-9a-f]{7,40}", candidate_base
                    ):
                        base_resolved = subprocess.run(
                            [
                                "git",
                                "-C",
                                str(root),
                                "rev-parse",
                                "--verify",
                                f"{candidate_base}^{{commit}}",
                            ],
                            check=False,
                            capture_output=True,
                            text=True,
                        )
                        if base_resolved.returncode != 0:
                            errors.append(
                                f"commit candidate base does not resolve in {relative}: "
                                f"{candidate_base}"
                            )
                            continue
                        base_sha = base_resolved.stdout.strip()
                        if review_index == 0 and re.fullmatch(
                            r"[0-9a-f]{7,40}", task_review_base
                        ):
                            task_base_resolved = subprocess.run(
                                [
                                    "git",
                                    "-C",
                                    str(root),
                                    "rev-parse",
                                    "--verify",
                                    f"{task_review_base}^{{commit}}",
                                ],
                                check=False,
                                capture_output=True,
                                text=True,
                            )
                            if (
                                task_base_resolved.returncode == 0
                                and task_base_resolved.stdout.strip() != base_sha
                            ):
                                errors.append(
                                    f"first commit candidate base does not match task "
                                    f"review base in {relative}"
                                )
                        if previous_completed_commit:
                            if previous_completed_commit == "self":
                                errors.append(
                                    f"self commit must be the last completed checkpoint "
                                    f"in {relative}"
                                )
                            elif previous_completed_commit != base_sha:
                                errors.append(
                                    f"commit review history is not contiguous in "
                                    f"{relative}: {checkpoint}"
                                )
                        candidate_is_open = commit == "pending"
                        if (
                            candidate_is_open
                            and repository_head
                            and base_sha != repository_head
                        ):
                            errors.append(
                                f"current commit candidate base is not HEAD in "
                                f"{relative}: {checkpoint}"
                            )
                        if commit == "self":
                            status_result = subprocess.run(
                                [
                                    "git",
                                    "-C",
                                    str(root),
                                    "status",
                                    "--porcelain",
                                    "--",
                                    relative,
                                ],
                                check=False,
                                capture_output=True,
                                text=True,
                            )
                            expected_base = subprocess.run(
                                [
                                    "git",
                                    "-C",
                                    str(root),
                                    "rev-parse",
                                    "HEAD" if status_result.stdout else "HEAD^",
                                ],
                                check=False,
                                capture_output=True,
                                text=True,
                            )
                            if (
                                expected_base.returncode != 0
                                or expected_base.stdout.strip()
                                != base_sha
                            ):
                                errors.append(
                                    f"self commit candidate base mismatch in {relative}: "
                                    f"{checkpoint}"
                                )
                            previous_completed_commit = "self"
                        elif re.fullmatch(r"[0-9a-f]{7,40}", commit):
                            commit_resolved = subprocess.run(
                                [
                                    "git",
                                    "-C",
                                    str(root),
                                    "rev-parse",
                                    "--verify",
                                    f"{commit}^{{commit}}",
                                ],
                                check=False,
                                capture_output=True,
                                text=True,
                            )
                            commit_parent = subprocess.run(
                                [
                                    "git",
                                    "-C",
                                    str(root),
                                    "rev-parse",
                                    "--verify",
                                    f"{commit}^",
                                ],
                                check=False,
                                capture_output=True,
                                text=True,
                            )
                            commit_ancestor = subprocess.run(
                                [
                                    "git",
                                    "-C",
                                    str(root),
                                    "merge-base",
                                    "--is-ancestor",
                                    commit,
                                    "HEAD",
                                ],
                                check=False,
                                capture_output=True,
                                text=True,
                            )
                            if commit_resolved.returncode != 0:
                                errors.append(
                                    f"commit review reference does not resolve in "
                                    f"{relative}: {checkpoint}"
                                )
                            elif (
                                commit_parent.returncode != 0
                                or commit_parent.stdout.strip() != base_sha
                            ):
                                errors.append(
                                    f"commit review base does not match commit parent in "
                                    f"{relative}: {checkpoint}"
                                )
                            elif commit_ancestor.returncode != 0:
                                errors.append(
                                    f"reviewed commit is not an ancestor of HEAD in "
                                    f"{relative}: {checkpoint}"
                                )
                            else:
                                previous_completed_commit = (
                                    commit_resolved.stdout.strip()
                                )
                if self_commits > 1:
                    errors.append(f"multiple self commit references in {relative}")
                if (
                    self_commit_index is not None
                    and self_commit_index != last_nonfuture_index
                ):
                    errors.append(
                        f"self commit must be the last completed checkpoint in {relative}"
                    )
                if status == "done" and incomplete_commit_reviews:
                    errors.append(f"done task has incomplete commit reviews: {relative}")
            template_role_match = re.search(
                r"^\| Template role \| (project|maintenance) \|$",
                task_text,
                re.MULTILINE,
            )
            if not template_role_match:
                errors.append(f"missing template role: {relative}")
            elif (
                args.mode == "project"
                and template_role_match.group(1) == "maintenance"
            ):
                errors.append(f"template maintenance task remains: {relative}")
            approval_match = re.search(
                r"^\| Plan approval \| ([^|]+) \|$", task_text, re.MULTILINE
            )
            if not approval_match:
                errors.append(f"missing plan approval row: {relative}")
            else:
                approval = approval_match.group(1).strip()
                if approval not in {"pending", "approved", "rejected"}:
                    errors.append(f"invalid plan approval state in {relative}: {approval}")
                elif status in {"in_progress", "in_review", "done"} and approval != "approved":
                    errors.append(f"active task lacks approved plan: {relative}")
            if status in {"in_progress", "in_review", "done"}:
                review_base_match = re.search(
                    r"^\| Review base \| `?([^`|]+)`? \|$",
                    task_text,
                    re.MULTILINE,
                )
                review_head_match = re.search(
                    r"^\| Review head \| `?([^`|]+)`? \|$",
                    task_text,
                    re.MULTILINE,
                )
                review_base = (
                    review_base_match.group(1).strip()
                    if review_base_match
                    else ""
                )
                review_head = (
                    review_head_match.group(1).strip()
                    if review_head_match
                    else ""
                )
                independent_contract = section(
                    task_text, "## Independent review", "## Owner review"
                )
                legacy_review = legacy_review_range_allowed(
                    task_id, status, review_base, review_head
                )
                if legacy_review:
                    if not re.search(
                        r"^- Review range: legacy-unrecorded — ",
                        independent_contract,
                        re.MULTILINE,
                    ):
                        errors.append(f"legacy task lacks review range note: {relative}")
                elif not review_base or review_base.lower() == "pending":
                    errors.append(f"active task lacks review base: {relative}")
                elif not re.fullmatch(r"[0-9a-f]{7,40}", review_base):
                    errors.append(f"invalid review base in {relative}: {review_base}")
                else:
                    if (root / ".git").exists():
                        resolved = subprocess.run(
                            [
                                "git",
                                "-C",
                                str(root),
                                "rev-parse",
                                "--verify",
                                f"{review_base}^{{commit}}",
                            ],
                            check=False,
                            capture_output=True,
                            text=True,
                        )
                        if resolved.returncode != 0:
                            errors.append(
                                f"review base does not resolve to a commit in {relative}: "
                                f"{review_base}"
                            )
                        ancestor = subprocess.run(
                            [
                                "git",
                                "-C",
                                str(root),
                                "merge-base",
                                "--is-ancestor",
                                review_base,
                                "HEAD",
                            ],
                            check=False,
                            capture_output=True,
                            text=True,
                        )
                        if resolved.returncode == 0 and ancestor.returncode != 0:
                            errors.append(
                                f"review base is not an ancestor of HEAD in {relative}: "
                                f"{review_base}"
                            )
                    if status == "in_progress":
                        if review_head.lower() != "pending":
                            errors.append(
                                f"in-progress task has premature review head: {relative}"
                            )
                        if not re.search(
                            r"^- Review range: pending$",
                            independent_contract,
                            re.MULTILINE,
                        ):
                            errors.append(
                                f"in-progress task review range is not pending: {relative}"
                            )
                    elif not review_head or review_head.lower() == "pending":
                        errors.append(f"reviewed task lacks review head: {relative}")
                    elif review_head != "self" and not re.fullmatch(
                        r"[0-9a-f]{7,40}", review_head
                    ):
                        errors.append(
                            f"invalid review head in {relative}: {review_head}"
                        )
                    else:
                        if (root / ".git").exists() and review_head != "self":
                            head_resolved = subprocess.run(
                                [
                                    "git",
                                    "-C",
                                    str(root),
                                    "rev-parse",
                                    "--verify",
                                    f"{review_head}^{{commit}}",
                                ],
                                check=False,
                                capture_output=True,
                                text=True,
                            )
                            base_to_head = subprocess.run(
                                [
                                    "git",
                                    "-C",
                                    str(root),
                                    "merge-base",
                                    "--is-ancestor",
                                    review_base,
                                    review_head,
                                ],
                                check=False,
                                capture_output=True,
                                text=True,
                            )
                            if head_resolved.returncode != 0:
                                errors.append(
                                    f"review head does not resolve to a commit in {relative}: "
                                    f"{review_head}"
                                )
                            elif base_to_head.returncode != 0:
                                errors.append(
                                    f"review base is not an ancestor of review head in "
                                    f"{relative}: {review_base}..{review_head}"
                                )
                            else:
                                current_head = subprocess.run(
                                    ["git", "-C", str(root), "rev-parse", "HEAD"],
                                    check=False,
                                    capture_output=True,
                                    text=True,
                                )
                                if (
                                    status == "in_review"
                                    and
                                    current_head.returncode == 0
                                    and current_head.stdout.strip()
                                    != head_resolved.stdout.strip()
                                ):
                                    errors.append(
                                        f"review head is stale in {relative}: "
                                        f"review={review_head}, current=HEAD"
                                    )
                        range_match = re.search(
                            r"^- Review range: `([0-9a-f]{7,40})\.\."
                            r"([0-9a-f]{7,40}|self)` \+ remaining uncommitted diff$",
                            independent_contract,
                            re.MULTILINE,
                        )
                        if not range_match:
                            errors.append(f"reviewed task lacks review range: {relative}")
                        elif (
                            range_match.group(1) != review_base
                            or range_match.group(2) != review_head
                        ):
                            errors.append(
                                f"review range mismatch in {relative}: "
                                f"metadata={review_base}..{review_head}, "
                                f"range={range_match.group(1)}..{range_match.group(2)}"
                            )
                approval_gate = section(
                    task_text, "## Approval gate", "## Acceptance criteria"
                )
                if not re.search(
                    r"^- Plan presented: yes$", approval_gate, re.MULTILINE
                ):
                    errors.append(f"active task plan was not presented: {relative}")
                for field in ("Approved by", "Approved at", "Approval covers"):
                    metadata_match = re.search(
                        rf"^- {re.escape(field)}: ([^\n]+)$",
                        approval_gate,
                        re.MULTILINE,
                    )
                    value = metadata_match.group(1).strip() if metadata_match else ""
                    if (
                        not value
                        or value.lower() in {"pending", "not_run", "no", "-"}
                        or "{{" in value
                    ):
                        errors.append(
                            f"active task lacks {field.lower()} metadata: {relative}"
                        )
            if status == "done":
                acceptance = section(
                    task_text, "## Acceptance criteria", "## Verification"
                )
                criteria = re.findall(r"^- \[([ xX])\] ", acceptance, re.MULTILINE)
                if not criteria:
                    errors.append(f"done task has no acceptance criteria: {relative}")
                elif any(mark == " " for mark in criteria):
                    errors.append(
                        f"done task has unchecked acceptance criteria: {relative}"
                    )

                verification = section(
                    task_text, "## Verification", "## Independent review"
                )
                verification_rows = table_data_rows(verification)
                if not verification_rows:
                    errors.append(f"done task has no verification evidence: {relative}")
                else:
                    incomplete_results = [
                        row
                        for row in verification_rows
                        if len(row) < 2
                        or row[1].strip().lower() not in COMPLETE_VERIFICATION_RESULTS
                    ]
                    if incomplete_results:
                        errors.append(
                            f"done task has incomplete verification: {relative}"
                        )

                independent = section(
                    task_text, "## Independent review", "## Owner review"
                )
                verdict_match = re.search(
                    r"^- Verdict: ([^\n]+)$", independent, re.MULTILINE
                )
                verdict = verdict_match.group(1).strip() if verdict_match else ""
                if verdict not in COMPLETE_REVIEW_VERDICTS:
                    errors.append(
                        f"done task lacks completed independent review: {relative}"
                    )

                owner_review = section(
                    task_text, "## Owner review", "## Decisions and discoveries"
                )
                owner_result_match = re.search(
                    r"^- Result: ([^\n]+)$", owner_review, re.MULTILINE
                )
                owner_result = (
                    owner_result_match.group(1).strip()
                    if owner_result_match
                    else ""
                )
                required_owner_result = (
                    "approved" if index_owner == "required" else "not_required"
                )
                if owner_result != required_owner_result:
                    errors.append(
                        f"done task lacks completed owner review: {relative}"
                    )
            if args.mode == "project":
                task_placeholders = sorted(
                    set(re.findall(r"\{\{[^{}]+\}\}", task_text))
                )
                if task_placeholders:
                    errors.append(f"unresolved task placeholders: {relative}")

        task_directory = root / "docs/tasks"
        task_files = {
            path.relative_to(root).as_posix()
            for path in task_directory.glob("T-*.md")
            if path.is_file() and re.fullmatch(r"T-\d{3,}-[a-z0-9-]+\.md", path.name)
        }
        unindexed_tasks = sorted(task_files - indexed_task_paths)
        if unindexed_tasks:
            errors.append("unindexed task files: " + ", ".join(unindexed_tasks))

        task_support_files = {"docs/tasks/README.md", "docs/tasks/TEMPLATE.md"}
        all_task_files = {
            path.relative_to(root).as_posix()
            for path in task_directory.rglob("*")
            if path.is_file()
        }
        unexpected_task_files = sorted(
            all_task_files - indexed_task_paths - task_support_files
        )
        if unexpected_task_files:
            errors.append(
                "unexpected files in docs/tasks: " + ", ".join(unexpected_task_files)
            )

        if (root / "tasks").exists():
            errors.append("legacy task directory remains: tasks")

        snapshot = section(
            project_text, "## 0. Current snapshot", "## 1. Background and problem"
        )
        for task_id, snapshot_status in re.findall(
            r"`(T-\d{3,})`（(planned|ready|in_progress|in_review|blocked|done)）",
            snapshot,
        ):
            indexed_status = indexed_statuses.get(task_id)
            if indexed_status is None:
                errors.append(f"current snapshot references unknown task: {task_id}")
            elif indexed_status != snapshot_status:
                errors.append(
                    f"current snapshot status mismatch for {task_id}: "
                    f"index={indexed_status}, snapshot={snapshot_status}"
                )

        if args.mode == "project":
            for row in decision_rows(project_text):
                if len(row) >= 2 and row[1] == "template":
                    errors.append(f"template decision remains: {row[0]}")

        supplementary_files = {
            path.relative_to(root).as_posix()
            for path in (root / "docs").rglob("*")
            if path.is_file()
            and path != project_path
            and task_directory not in path.parents
        }
        unregistered = sorted(
            supplementary_files - registered_supplementary_files(project_text)
        )
        if unregistered:
            errors.append("unregistered supplementary files: " + ", ".join(unregistered))

    pr_template = root / ".github/pull_request_template.md"
    if pr_template.is_file():
        pr_template_text = pr_template.read_text(encoding="utf-8")
        for heading in REQUIRED_PR_HEADINGS:
            if not re.search(
                rf"^{re.escape(heading)}$", pr_template_text, re.MULTILINE
            ):
                errors.append(f"missing PR template heading: {heading}")

    readme = root / "README.md"
    if args.mode == "template" and readme.is_file():
        readme_text = readme.read_text(encoding="utf-8")
        for snippet in TEMPLATE_README_SNIPPETS:
            if snippet not in readme_text:
                errors.append(f"missing template onboarding content: {snippet}")

    for relative in (
        ".agents/skills/app-development-harness/SKILL.md",
        ".agents/skills/independent-change-review/SKILL.md",
        ".agents/skills/pull-request-workflow/SKILL.md",
    ):
        path = root / relative
        if path.is_file() and "[TODO:" in path.read_text(encoding="utf-8"):
            errors.append(f"unfinished skill scaffold: {relative}")

    for warning in warnings:
        print(f"WARNING: {warning}")
    for error in errors:
        print(f"ERROR: {error}")

    if errors:
        print(f"Harness validation failed with {len(errors)} error(s).")
        return 1

    print(f"Harness validation passed ({args.mode} mode).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
