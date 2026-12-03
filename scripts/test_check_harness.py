#!/usr/bin/env python3
"""利用projectとしてのcheck_harness.py回帰test。"""

from __future__ import annotations

import re
import subprocess
import tempfile
import unittest
from pathlib import Path

from scripts.check_harness import (
    COMMON_REQUIRED_FILES,
    LEGACY_REVIEW_RANGE_TASK_IDS,
    REQUIRED_HARNESS_REQUIREMENT_IDS,
    REQUIRED_HEADINGS,
    REQUIRED_PR_HEADINGS,
    REQUIRED_TASK_HEADINGS,
    legacy_review_range_allowed,
)


REPOSITORY_ROOT = Path(__file__).resolve().parents[1]
CHECKER = REPOSITORY_ROOT / "scripts/check_harness.py"
PROJECT_TASK_FILES = tuple(
    str(path.relative_to(REPOSITORY_ROOT))
    for path in sorted((REPOSITORY_ROOT / "docs/tasks").glob("T-[0-9]*-*.md"))
)
PROJECT_FILES = tuple(dict.fromkeys((*COMMON_REQUIRED_FILES, *PROJECT_TASK_FILES)))
T005_INITIAL_COMMIT_REVIEW_LOG = """| checkpoint | candidate base | independent review | owner result | commit |
| --- | --- | --- | --- | --- |
| `chore: commit前のreview workflowを整備` | `107f6e6` | not_run | pending | pending |
| `chore: Astro application foundationを初期化` | pending | not_run | pending | pending |
| `feat: schema付きcontentとstatic routeの基盤を追加` | pending | not_run | pending | pending |
| `test: component interaction test基盤を追加` | pending | not_run | pending | pending |
| `test: browserと品質検証の基盤を追加` | pending | not_run | pending | pending |
| `docs: application foundationの検証結果を記録` | pending | not_run | pending | pending |"""


class HarnessCheckTests(unittest.TestCase):
    def run_check(self, root: Path) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            ["python3", str(CHECKER), "--root", str(root), "--mode", "project"],
            check=False,
            capture_output=True,
            text=True,
        )

    def copy_project(self, destination: Path) -> None:
        for relative in PROJECT_FILES:
            source = REPOSITORY_ROOT / relative
            target = destination / relative
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(source.read_text(encoding="utf-8"), encoding="utf-8")

        self.normalize_t005_fixture(destination)

    def normalize_t005_fixture(self, destination: Path) -> None:
        project = destination / "docs/PROJECT.md"
        project.write_text(
            re.sub(
                r"`T-005`（(?:in_progress|in_review|done)）",
                "`T-005`（in_progress）",
                re.sub(
                    r"(\| T-005 \|[^\n]+\| )(?:in_progress|in_review|done)( \| required \|)",
                    r"\1in_progress\2",
                    project.read_text(encoding="utf-8"),
                    count=1,
                ),
                count=1,
            ),
            encoding="utf-8",
        )

        task = destination / "docs/tasks/T-005-application-foundation.md"
        task_text = re.sub(
            r"^\| Status \| (?:in_progress|in_review|done) \|$",
            "| Status | in_progress |",
            task.read_text(encoding="utf-8"),
            count=1,
            flags=re.MULTILINE,
        )
        task_text = re.sub(
            r"^\| Review head \|.*\|$",
            "| Review head | pending |",
            task_text,
            count=1,
            flags=re.MULTILINE,
        )
        task_text = re.sub(
            r"^- Review range: .*$",
            "- Review range: pending",
            task_text,
            count=1,
            flags=re.MULTILINE,
        )
        task.write_text(
            re.sub(
                r"\| checkpoint \| candidate base \| independent review \| owner result \| commit \|\n"
                r"\| --- \| --- \| --- \| --- \| --- \|\n"
                r"(?:\|.*\n){6}",
                f"{T005_INITIAL_COMMIT_REVIEW_LOG}\n",
                task_text,
                count=1,
            ),
            encoding="utf-8",
        )

    def test_t005_fixture_normalization_is_independent_of_live_status(self) -> None:
        for status in ("in_progress", "in_review", "done"):
            with self.subTest(status=status), tempfile.TemporaryDirectory() as temp_dir:
                root = Path(temp_dir)
                self.copy_project(root)

                project = root / "docs/PROJECT.md"
                project.write_text(
                    project.read_text(encoding="utf-8")
                    .replace("`T-005`（in_progress）", f"`T-005`（{status}）", 1)
                    .replace(
                        "| T-005 | P4 | application foundationを構築する | `docs/tasks/T-005-application-foundation.md` | in_progress | required |",
                        f"| T-005 | P4 | application foundationを構築する | `docs/tasks/T-005-application-foundation.md` | {status} | required |",
                        1,
                    ),
                    encoding="utf-8",
                )
                task = root / "docs/tasks/T-005-application-foundation.md"
                task.write_text(
                    task.read_text(encoding="utf-8")
                    .replace("| Status | in_progress |", f"| Status | {status} |", 1)
                    .replace("| Review head | pending |", "| Review head | self |", 1)
                    .replace(
                        "- Review range: pending",
                        "- Review range: `107f6e6..self` + remaining uncommitted diff",
                        1,
                    ),
                    encoding="utf-8",
                )

                self.normalize_t005_fixture(root)
                result = self.run_check(root)
                self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def complete_t001(self, root: Path) -> None:
        project = root / "docs/PROJECT.md"
        project.write_text(
            project.read_text(encoding="utf-8")
            .replace("`T-001`（in_review）", "`T-001`（done）", 1)
            .replace(
                "| T-001 | P0 | ハーネス導入とプロジェクト初期化 | `docs/tasks/T-001-project-initialization.md` | in_review | required |",
                "| T-001 | P0 | ハーネス導入とプロジェクト初期化 | `docs/tasks/T-001-project-initialization.md` | done | required |",
                1,
            ),
            encoding="utf-8",
        )
        task = root / "docs/tasks/T-001-project-initialization.md"
        task.write_text(
            task.read_text(encoding="utf-8")
            .replace("| Status | in_review |", "| Status | done |", 1)
            .replace(
                "- [ ] fresh contextの独立reviewが完了する。",
                "- [x] fresh contextの独立reviewが完了する。",
                1,
            )
            .replace(
                "| independent review | not_run | fresh contextで実施 |",
                "| independent review | pass | fresh contextで実施 |",
                1,
            )
            .replace("- Verdict: changes_required", "- Verdict: pass", 1)
            .replace("- Result: pending", "- Result: approved", 1),
            encoding="utf-8",
        )

    def test_project_mode_accepts_repository(self) -> None:
        result = self.run_check(REPOSITORY_ROOT)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_legacy_review_range_is_limited_to_migrated_tasks(self) -> None:
        for task_id in LEGACY_REVIEW_RANGE_TASK_IDS:
            with self.subTest(task_id=task_id):
                self.assertTrue(
                    legacy_review_range_allowed(
                        task_id,
                        "done",
                        "legacy-unrecorded",
                        "legacy-unrecorded",
                    )
                )
        self.assertFalse(
            legacy_review_range_allowed(
                "T-005",
                "done",
                "legacy-unrecorded",
                "legacy-unrecorded",
            )
        )

    def test_project_mode_rejects_project_placeholder(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            self.copy_project(root)
            project = root / "docs/PROJECT.md"
            project.write_text(
                project.read_text(encoding="utf-8") + "\n{{UNRESOLVED}}\n",
                encoding="utf-8",
            )
            result = self.run_check(root)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("unresolved project placeholders", result.stdout)

    def test_project_mode_rejects_task_placeholder(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            self.copy_project(root)
            task = root / "docs/tasks/T-002-product-discovery.md"
            task.write_text(
                task.read_text(encoding="utf-8") + "\n{{UNRESOLVED}}\n",
                encoding="utf-8",
            )
            result = self.run_check(root)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("unresolved task placeholders", result.stdout)

    def test_each_required_heading_is_enforced(self) -> None:
        for heading in REQUIRED_HEADINGS:
            with self.subTest(heading=heading), tempfile.TemporaryDirectory() as temp_dir:
                root = Path(temp_dir)
                self.copy_project(root)
                project = root / "docs/PROJECT.md"
                project.write_text(
                    project.read_text(encoding="utf-8").replace(
                        heading, f"{heading} removed", 1
                    ),
                    encoding="utf-8",
                )
                result = self.run_check(root)
                self.assertNotEqual(result.returncode, 0)
                self.assertIn(f"missing PROJECT heading: {heading}", result.stdout)

    def test_each_required_file_is_enforced(self) -> None:
        for relative in COMMON_REQUIRED_FILES:
            with self.subTest(relative=relative), tempfile.TemporaryDirectory() as temp_dir:
                root = Path(temp_dir)
                self.copy_project(root)
                (root / relative).unlink()
                result = self.run_check(root)
                self.assertNotEqual(result.returncode, 0)
                self.assertIn(f"missing required file: {relative}", result.stdout)

    def test_each_harness_requirement_is_enforced(self) -> None:
        for requirement_id in REQUIRED_HARNESS_REQUIREMENT_IDS:
            with self.subTest(requirement_id=requirement_id), tempfile.TemporaryDirectory() as temp_dir:
                root = Path(temp_dir)
                self.copy_project(root)
                project = root / "docs/PROJECT.md"
                project.write_text(
                    "\n".join(
                        line
                        for line in project.read_text(encoding="utf-8").splitlines()
                        if not line.startswith(f"| {requirement_id} |")
                    )
                    + "\n",
                    encoding="utf-8",
                )
                result = self.run_check(root)
                self.assertNotEqual(result.returncode, 0)
                self.assertIn(f"missing harness requirement: {requirement_id}", result.stdout)

    def test_each_required_task_heading_is_enforced(self) -> None:
        for heading in REQUIRED_TASK_HEADINGS:
            with self.subTest(heading=heading), tempfile.TemporaryDirectory() as temp_dir:
                root = Path(temp_dir)
                self.copy_project(root)
                task = root / "docs/tasks/T-002-product-discovery.md"
                task.write_text(
                    task.read_text(encoding="utf-8").replace(
                        heading, f"{heading} removed", 1
                    ),
                    encoding="utf-8",
                )
                result = self.run_check(root)
                self.assertNotEqual(result.returncode, 0)
                self.assertIn("missing task heading in docs/tasks/T-002", result.stdout)

    def test_each_required_pr_heading_is_enforced(self) -> None:
        for heading in REQUIRED_PR_HEADINGS:
            with self.subTest(heading=heading), tempfile.TemporaryDirectory() as temp_dir:
                root = Path(temp_dir)
                self.copy_project(root)
                template = root / ".github/pull_request_template.md"
                template.write_text(
                    template.read_text(encoding="utf-8").replace(
                        heading, f"{heading} removed", 1
                    ),
                    encoding="utf-8",
                )
                result = self.run_check(root)
                self.assertNotEqual(result.returncode, 0)
                self.assertIn(f"missing PR template heading: {heading}", result.stdout)

    def test_index_and_task_status_must_match(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            self.copy_project(root)
            task = root / "docs/tasks/T-002-product-discovery.md"
            task.write_text(
                re.sub(
                    r"^\| Status \| [^|]+ \|$",
                    "| Status | blocked |",
                    task.read_text(encoding="utf-8"),
                    count=1,
                    flags=re.MULTILINE,
                ),
                encoding="utf-8",
            )
            result = self.run_check(root)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("task status mismatch for T-002", result.stdout)

    def test_owner_review_classification_must_match(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            self.copy_project(root)
            task = root / "docs/tasks/T-002-product-discovery.md"
            task.write_text(
                task.read_text(encoding="utf-8").replace(
                    "| Owner review | required —", "| Owner review | not_required —", 1
                ),
                encoding="utf-8",
            )
            result = self.run_check(root)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("owner review mismatch for T-002", result.stdout)

    def test_active_task_must_require_owner_review(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            self.copy_project(root)
            project = root / "docs/PROJECT.md"
            project.write_text(
                project.read_text(encoding="utf-8").replace(
                    "| T-005 | P4 | application foundationを構築する | `docs/tasks/T-005-application-foundation.md` | in_progress | required |",
                    "| T-005 | P4 | application foundationを構築する | `docs/tasks/T-005-application-foundation.md` | in_progress | not_required |",
                    1,
                ),
                encoding="utf-8",
            )
            task = root / "docs/tasks/T-005-application-foundation.md"
            task.write_text(
                task.read_text(encoding="utf-8").replace(
                    "| Owner review | required —",
                    "| Owner review | not_required —",
                    1,
                ),
                encoding="utf-8",
            )
            result = self.run_check(root)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn(
                "active task must require owner review before commit", result.stdout
            )

    def test_project_mode_rejects_maintenance_task(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            self.copy_project(root)
            task = root / "docs/tasks/T-002-product-discovery.md"
            task.write_text(
                task.read_text(encoding="utf-8").replace(
                    "| Template role | project |", "| Template role | maintenance |", 1
                ),
                encoding="utf-8",
            )
            result = self.run_check(root)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("template maintenance task remains", result.stdout)

    def test_project_mode_rejects_template_decision(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            self.copy_project(root)
            project = root / "docs/PROJECT.md"
            project.write_text(
                project.read_text(encoding="utf-8").replace(
                    "\n## 14. Open questions and risks",
                    "\n| ADR-999 | template | legacy | legacy | 2026-11-18 | approved |\n\n## 14. Open questions and risks",
                    1,
                ),
                encoding="utf-8",
            )
            result = self.run_check(root)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("template decision remains: ADR-999", result.stdout)

    def test_active_task_requires_approved_plan(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            self.copy_project(root)
            task = root / "docs/tasks/T-001-project-initialization.md"
            task.write_text(
                task.read_text(encoding="utf-8").replace(
                    "| Plan approval | approved |", "| Plan approval | pending |", 1
                ),
                encoding="utf-8",
            )
            result = self.run_check(root)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("active task lacks approved plan", result.stdout)

    def test_active_task_requires_complete_approval_evidence(self) -> None:
        mutations = {
            "- Plan presented: yes": ("- Plan presented: no", "plan was not presented"),
            "- Approved by: owner": ("- Approved by: pending", "lacks approved by metadata"),
            "- Approved at: 2026-11-18 JST": ("- Approved at: pending", "lacks approved at metadata"),
            "- Approval covers: 既存project向け導入手順、旧application filesの削除、ハーネス統合、project正本初期化、検証、独立review": (
                "- Approval covers: pending",
                "lacks approval covers metadata",
            ),
        }
        for original, (replacement, expected) in mutations.items():
            with self.subTest(original=original), tempfile.TemporaryDirectory() as temp_dir:
                root = Path(temp_dir)
                self.copy_project(root)
                task = root / "docs/tasks/T-001-project-initialization.md"
                task.write_text(
                    task.read_text(encoding="utf-8").replace(original, replacement, 1),
                    encoding="utf-8",
                )
                result = self.run_check(root)
                self.assertNotEqual(result.returncode, 0)
                self.assertIn(expected, result.stdout)

    def test_active_task_requires_review_base(self) -> None:
        mutations = (
            (
                "| Review base | `107f6e6` |",
                "| Review base | pending |",
                "active task lacks review base",
            ),
            (
                "| Review base | `107f6e6` |",
                "| Review base | `not-a-commit` |",
                "invalid review base",
            ),
        )
        for original, replacement, expected in mutations:
            with self.subTest(replacement=replacement), tempfile.TemporaryDirectory() as temp_dir:
                root = Path(temp_dir)
                self.copy_project(root)
                task = root / "docs/tasks/T-005-application-foundation.md"
                task.write_text(
                    task.read_text(encoding="utf-8").replace(
                        original, replacement, 1
                    ),
                    encoding="utf-8",
                )
                result = self.run_check(root)
                self.assertNotEqual(result.returncode, 0)
                self.assertIn(expected, result.stdout)

    def test_active_task_review_range_must_match_base(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            self.copy_project(root)
            project = root / "docs/PROJECT.md"
            project.write_text(
                project.read_text(encoding="utf-8")
                .replace("`T-005`（in_progress）", "`T-005`（in_review）", 1)
                .replace(
                    "| T-005 | P4 | application foundationを構築する | `docs/tasks/T-005-application-foundation.md` | in_progress | required |",
                    "| T-005 | P4 | application foundationを構築する | `docs/tasks/T-005-application-foundation.md` | in_review | required |",
                    1,
                ),
                encoding="utf-8",
            )
            task = root / "docs/tasks/T-005-application-foundation.md"
            task.write_text(
                task.read_text(encoding="utf-8")
                .replace("| Status | in_progress |", "| Status | in_review |", 1)
                .replace("| Review head | pending |", "| Review head | `107f6e6` |", 1)
                .replace(
                    "- Review range: pending",
                    "- Review range: `6beaa41..107f6e6` + remaining uncommitted diff",
                    1,
                ),
                encoding="utf-8",
            )
            result = self.run_check(root)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("review range mismatch", result.stdout)

    def test_review_head_must_match_current_head(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            self.copy_project(root)
            subprocess.run(["git", "init"], cwd=root, check=True, capture_output=True)
            subprocess.run(
                ["git", "config", "user.name", "Harness Test"],
                cwd=root,
                check=True,
            )
            subprocess.run(
                ["git", "config", "user.email", "harness@example.invalid"],
                cwd=root,
                check=True,
            )
            subprocess.run(["git", "add", "."], cwd=root, check=True)
            subprocess.run(
                ["git", "commit", "-m", "base"],
                cwd=root,
                check=True,
                capture_output=True,
            )
            base = subprocess.run(
                ["git", "rev-parse", "--short", "HEAD"],
                cwd=root,
                check=True,
                capture_output=True,
                text=True,
            ).stdout.strip()
            marker = root / "review-marker.txt"
            marker.write_text("new head\n", encoding="utf-8")
            subprocess.run(["git", "add", marker.name], cwd=root, check=True)
            subprocess.run(
                ["git", "commit", "-m", "new head"],
                cwd=root,
                check=True,
                capture_output=True,
            )
            project = root / "docs/PROJECT.md"
            project.write_text(
                project.read_text(encoding="utf-8")
                .replace("`T-005`（in_progress）", "`T-005`（in_review）", 1)
                .replace(
                    "| T-005 | P4 | application foundationを構築する | `docs/tasks/T-005-application-foundation.md` | in_progress | required |",
                    "| T-005 | P4 | application foundationを構築する | `docs/tasks/T-005-application-foundation.md` | in_review | required |",
                    1,
                ),
                encoding="utf-8",
            )
            task = root / "docs/tasks/T-005-application-foundation.md"
            task.write_text(
                task.read_text(encoding="utf-8")
                .replace("| Status | in_progress |", "| Status | in_review |", 1)
                .replace("`107f6e6`", f"`{base}`")
                .replace("| Review head | pending |", f"| Review head | `{base}` |", 1)
                .replace(
                    "- Review range: pending",
                    f"- Review range: `{base}..{base}` + remaining uncommitted diff",
                    1,
                ),
                encoding="utf-8",
            )
            result = self.run_check(root)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("review head is stale", result.stdout)

    def test_commit_review_log_must_follow_checkpoint_order(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            self.copy_project(root)
            task = root / "docs/tasks/T-005-application-foundation.md"
            task.write_text(
                task.read_text(encoding="utf-8").replace(
                    "| `chore: Astro application foundationを初期化` | pending | not_run | pending | pending |",
                    "| `chore: Astro application foundationを初期化` | `107f6e6` | not_run | pending | pending |",
                    1,
                ),
                encoding="utf-8",
            )
            result = self.run_check(root)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("commit review checkpoints are out of order", result.stdout)

    def test_current_commit_candidate_base_must_be_head(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            self.copy_project(root)
            subprocess.run(["git", "init"], cwd=root, check=True, capture_output=True)
            subprocess.run(
                ["git", "config", "user.name", "Harness Test"], cwd=root, check=True
            )
            subprocess.run(
                ["git", "config", "user.email", "harness@example.invalid"],
                cwd=root,
                check=True,
            )
            subprocess.run(["git", "add", "."], cwd=root, check=True)
            subprocess.run(
                ["git", "commit", "-m", "base"],
                cwd=root,
                check=True,
                capture_output=True,
            )
            base = subprocess.run(
                ["git", "rev-parse", "--short", "HEAD"],
                cwd=root,
                check=True,
                capture_output=True,
                text=True,
            ).stdout.strip()
            marker = root / "candidate-marker.txt"
            marker.write_text("head\n", encoding="utf-8")
            subprocess.run(["git", "add", marker.name], cwd=root, check=True)
            subprocess.run(
                ["git", "commit", "-m", "head"],
                cwd=root,
                check=True,
                capture_output=True,
            )
            task = root / "docs/tasks/T-005-application-foundation.md"
            task.write_text(
                task.read_text(encoding="utf-8").replace("`107f6e6`", f"`{base}`"),
                encoding="utf-8",
            )
            result = self.run_check(root)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("current commit candidate base is not HEAD", result.stdout)

    def test_commit_review_history_must_be_contiguous(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            self.copy_project(root)
            subprocess.run(["git", "init"], cwd=root, check=True, capture_output=True)
            subprocess.run(
                ["git", "config", "user.name", "Harness Test"], cwd=root, check=True
            )
            subprocess.run(
                ["git", "config", "user.email", "harness@example.invalid"],
                cwd=root,
                check=True,
            )
            subprocess.run(["git", "add", "."], cwd=root, check=True)
            subprocess.run(
                ["git", "commit", "-m", "base"],
                cwd=root,
                check=True,
                capture_output=True,
            )
            base = subprocess.run(
                ["git", "rev-parse", "--short", "HEAD"],
                cwd=root,
                check=True,
                capture_output=True,
                text=True,
            ).stdout.strip()
            first_marker = root / "first.txt"
            first_marker.write_text("first\n", encoding="utf-8")
            subprocess.run(["git", "add", first_marker.name], cwd=root, check=True)
            subprocess.run(
                ["git", "commit", "-m", "first"],
                cwd=root,
                check=True,
                capture_output=True,
            )
            first = subprocess.run(
                ["git", "rev-parse", "--short", "HEAD"],
                cwd=root,
                check=True,
                capture_output=True,
                text=True,
            ).stdout.strip()
            second_marker = root / "second.txt"
            second_marker.write_text("second\n", encoding="utf-8")
            subprocess.run(["git", "add", second_marker.name], cwd=root, check=True)
            subprocess.run(
                ["git", "commit", "-m", "second"],
                cwd=root,
                check=True,
                capture_output=True,
            )
            head = subprocess.run(
                ["git", "rev-parse", "--short", "HEAD"],
                cwd=root,
                check=True,
                capture_output=True,
                text=True,
            ).stdout.strip()
            task = root / "docs/tasks/T-005-application-foundation.md"
            task.write_text(
                task.read_text(encoding="utf-8")
                .replace("`107f6e6`", f"`{base}`")
                .replace(
                    f"| `chore: commit前のreview workflowを整備` | `{base}` | not_run | pending | pending |",
                    f"| `chore: commit前のreview workflowを整備` | `{base}` | pass | approved | `{first}` |",
                    1,
                )
                .replace(
                    "| `chore: Astro application foundationを初期化` | pending | not_run | pending | pending |",
                    f"| `chore: Astro application foundationを初期化` | `{head}` | not_run | pending | pending |",
                    1,
                ),
                encoding="utf-8",
            )
            result = self.run_check(root)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("commit review history is not contiguous", result.stdout)

    def test_reviewed_commit_must_be_ancestor_of_head(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            self.copy_project(root)
            subprocess.run(["git", "init"], cwd=root, check=True, capture_output=True)
            subprocess.run(
                ["git", "config", "user.name", "Harness Test"], cwd=root, check=True
            )
            subprocess.run(
                ["git", "config", "user.email", "harness@example.invalid"],
                cwd=root,
                check=True,
            )
            subprocess.run(["git", "add", "."], cwd=root, check=True)
            subprocess.run(
                ["git", "commit", "-m", "base"],
                cwd=root,
                check=True,
                capture_output=True,
            )
            base = subprocess.run(
                ["git", "rev-parse", "--short", "HEAD"],
                cwd=root,
                check=True,
                capture_output=True,
                text=True,
            ).stdout.strip()
            tree = subprocess.run(
                ["git", "write-tree"],
                cwd=root,
                check=True,
                capture_output=True,
                text=True,
            ).stdout.strip()
            side_commit = subprocess.run(
                ["git", "commit-tree", tree, "-p", base, "-m", "side"],
                cwd=root,
                check=True,
                capture_output=True,
                text=True,
            ).stdout.strip()[:7]
            marker = root / "main.txt"
            marker.write_text("main\n", encoding="utf-8")
            subprocess.run(["git", "add", marker.name], cwd=root, check=True)
            subprocess.run(
                ["git", "commit", "-m", "main"],
                cwd=root,
                check=True,
                capture_output=True,
            )
            task = root / "docs/tasks/T-005-application-foundation.md"
            task.write_text(
                task.read_text(encoding="utf-8")
                .replace("`107f6e6`", f"`{base}`")
                .replace(
                    f"| `chore: commit前のreview workflowを整備` | `{base}` | not_run | pending | pending |",
                    f"| `chore: commit前のreview workflowを整備` | `{base}` | pass | approved | `{side_commit}` |",
                    1,
                ),
                encoding="utf-8",
            )
            result = self.run_check(root)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("reviewed commit is not an ancestor of HEAD", result.stdout)

    def test_contiguous_commit_review_history_is_accepted(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            self.copy_project(root)
            subprocess.run(["git", "init"], cwd=root, check=True, capture_output=True)
            subprocess.run(
                ["git", "config", "user.name", "Harness Test"], cwd=root, check=True
            )
            subprocess.run(
                ["git", "config", "user.email", "harness@example.invalid"],
                cwd=root,
                check=True,
            )
            subprocess.run(["git", "add", "."], cwd=root, check=True)
            subprocess.run(
                ["git", "commit", "-m", "base"],
                cwd=root,
                check=True,
                capture_output=True,
            )
            base = subprocess.run(
                ["git", "rev-parse", "--short", "HEAD"],
                cwd=root,
                check=True,
                capture_output=True,
                text=True,
            ).stdout.strip()
            marker = root / "first.txt"
            marker.write_text("first\n", encoding="utf-8")
            subprocess.run(["git", "add", marker.name], cwd=root, check=True)
            subprocess.run(
                ["git", "commit", "-m", "first"],
                cwd=root,
                check=True,
                capture_output=True,
            )
            first = subprocess.run(
                ["git", "rev-parse", "--short", "HEAD"],
                cwd=root,
                check=True,
                capture_output=True,
                text=True,
            ).stdout.strip()
            task = root / "docs/tasks/T-005-application-foundation.md"
            task.write_text(
                task.read_text(encoding="utf-8")
                .replace("`107f6e6`", f"`{base}`")
                .replace(
                    f"| `chore: commit前のreview workflowを整備` | `{base}` | not_run | pending | pending |",
                    f"| `chore: commit前のreview workflowを整備` | `{base}` | pass | approved | `{first}` |",
                    1,
                )
                .replace(
                    "| `chore: Astro application foundationを初期化` | pending | not_run | pending | pending |",
                    f"| `chore: Astro application foundationを初期化` | `{first}` | not_run | pending | pending |",
                    1,
                ),
                encoding="utf-8",
            )
            result = self.run_check(root)
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_self_commit_must_be_last_completed_checkpoint(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            self.copy_project(root)
            task = root / "docs/tasks/T-005-application-foundation.md"
            task.write_text(
                task.read_text(encoding="utf-8")
                .replace(
                    "| `chore: commit前のreview workflowを整備` | `107f6e6` | not_run | pending | pending |",
                    "| `chore: commit前のreview workflowを整備` | `107f6e6` | pass | approved | self |",
                    1,
                )
                .replace(
                    "| `chore: Astro application foundationを初期化` | pending | not_run | pending | pending |",
                    "| `chore: Astro application foundationを初期化` | `107f6e6` | not_run | pending | pending |",
                    1,
                ),
                encoding="utf-8",
            )
            result = self.run_check(root)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("self commit must be the last completed checkpoint", result.stdout)

    def test_done_task_requires_all_commit_reviews(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            self.copy_project(root)
            project = root / "docs/PROJECT.md"
            project.write_text(
                project.read_text(encoding="utf-8")
                .replace("`T-005`（in_progress）", "`T-005`（done）", 1)
                .replace(
                    "| T-005 | P4 | application foundationを構築する | `docs/tasks/T-005-application-foundation.md` | in_progress | required |",
                    "| T-005 | P4 | application foundationを構築する | `docs/tasks/T-005-application-foundation.md` | done | required |",
                    1,
                ),
                encoding="utf-8",
            )
            task = root / "docs/tasks/T-005-application-foundation.md"
            task.write_text(
                task.read_text(encoding="utf-8").replace(
                    "| Status | in_progress |", "| Status | done |", 1
                ),
                encoding="utf-8",
            )
            result = self.run_check(root)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("done task has incomplete commit reviews", result.stdout)

    def test_review_base_must_be_ancestor_of_head(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            self.copy_project(root)
            subprocess.run(["git", "init"], cwd=root, check=True, capture_output=True)
            subprocess.run(
                ["git", "config", "user.name", "Harness Test"],
                cwd=root,
                check=True,
            )
            subprocess.run(
                ["git", "config", "user.email", "harness@example.invalid"],
                cwd=root,
                check=True,
            )
            subprocess.run(["git", "add", "."], cwd=root, check=True)
            subprocess.run(
                ["git", "commit", "-m", "main"],
                cwd=root,
                check=True,
                capture_output=True,
            )
            tree = subprocess.run(
                ["git", "write-tree"],
                cwd=root,
                check=True,
                capture_output=True,
                text=True,
            ).stdout.strip()
            unrelated = subprocess.run(
                ["git", "commit-tree", tree, "-m", "unrelated"],
                cwd=root,
                check=True,
                capture_output=True,
                text=True,
            ).stdout.strip()
            task = root / "docs/tasks/T-005-application-foundation.md"
            task.write_text(
                task.read_text(encoding="utf-8").replace(
                    "| Review base | `107f6e6` |",
                    f"| Review base | `{unrelated}` |",
                    1,
                ),
                encoding="utf-8",
            )
            result = self.run_check(root)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("review base is not an ancestor of HEAD", result.stdout)

    def test_current_snapshot_status_must_match_ledger_when_task_is_listed(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            self.copy_project(root)
            project = root / "docs/PROJECT.md"
            project_text = project.read_text(encoding="utf-8")
            snapshot_status = re.search(
                r"`(T-\d{3,})`（(planned|ready|in_progress|in_review|blocked|done)）",
                project_text,
            )
            if snapshot_status:
                task_id = snapshot_status.group(1)
                current_status = snapshot_status.group(2)
                invalid_status = "blocked" if current_status != "blocked" else "ready"
                mutated_text = (
                    project_text[: snapshot_status.start(2)]
                    + invalid_status
                    + project_text[snapshot_status.end(2) :]
                )
            else:
                ledger_status = re.search(
                    r"^\| (T-\d{3,}) \| [^|]+ \| [^|]+ \| `[^`]+` \| "
                    r"(planned|ready|in_progress|in_review|blocked|done) \|",
                    project_text,
                    re.MULTILINE,
                )
                self.assertIsNotNone(ledger_status)
                assert ledger_status is not None
                task_id = ledger_status.group(1)
                current_status = ledger_status.group(2)
                invalid_status = "blocked" if current_status != "blocked" else "ready"
                mutated_text = project_text.replace(
                    "| 実行中タスク | なし |",
                    f"| 実行中タスク | `{task_id}`（{invalid_status}） |",
                    1,
                )
            project.write_text(
                mutated_text,
                encoding="utf-8",
            )
            result = self.run_check(root)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn(
                f"current snapshot status mismatch for {task_id}",
                result.stdout,
            )

    def test_unindexed_task_file_is_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            self.copy_project(root)
            (root / "docs/tasks/T-999-unindexed.md").write_text(
                "# T-999: Unindexed\n", encoding="utf-8"
            )
            result = self.run_check(root)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("unindexed task files", result.stdout)

    def test_unregistered_supplementary_file_is_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            self.copy_project(root)
            extra = root / "docs/research/result.txt"
            extra.parent.mkdir(parents=True)
            extra.write_text("Unregistered\n", encoding="utf-8")
            result = self.run_check(root)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("unregistered supplementary files", result.stdout)

    def test_legacy_root_task_directory_is_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            self.copy_project(root)
            legacy = root / "tasks/T-999-legacy.md"
            legacy.parent.mkdir(parents=True)
            legacy.write_text("# legacy\n", encoding="utf-8")
            result = self.run_check(root)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("legacy task directory remains", result.stdout)

    def test_trailing_whitespace_is_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            self.copy_project(root)
            readme = root / "README.md"
            readme.write_text(
                readme.read_text(encoding="utf-8") + "trailing space \n",
                encoding="utf-8",
            )
            result = self.run_check(root)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("trailing whitespace: README.md", result.stdout)

    def test_trailing_whitespace_in_indexed_task_is_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            self.copy_project(root)
            task = root / "docs/tasks/T-003-technology-selection.md"
            task.write_text(
                task.read_text(encoding="utf-8") + "trailing space \n",
                encoding="utf-8",
            )
            result = self.run_check(root)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn(
                "trailing whitespace: docs/tasks/T-003-technology-selection.md",
                result.stdout,
            )

    def test_duplicate_task_ids_are_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            self.copy_project(root)
            project = root / "docs/PROJECT.md"
            project_text = project.read_text(encoding="utf-8")
            row = next(
                line for line in project_text.splitlines() if line.startswith("| T-002 |")
            )
            project.write_text(
                project_text.replace(row, f"{row}\n{row}", 1),
                encoding="utf-8",
            )
            result = self.run_check(root)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("duplicate task IDs: T-002", result.stdout)

    def test_done_task_accepts_completed_gates(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            self.copy_project(root)
            self.complete_t001(root)
            result = self.run_check(root)
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_done_task_rejects_incomplete_gates(self) -> None:
        mutations = {
            "- [x] project modeで必須のハーネスfilesが統合され、template保守taskが残らない。": (
                "- [ ] project modeで必須のハーネスfilesが統合され、template保守taskが残らない。",
                "done task has unchecked acceptance criteria",
            ),
            "| independent review | pass | 複数回の指摘修正後、22 testsとdone状態fixtureを含む再reviewでfindingなし |": (
                "| independent review | not_run | 複数回の指摘修正後、22 testsとdone状態fixtureを含む再reviewでfindingなし |",
                "done task has incomplete verification",
            ),
            "- Verdict: pass": (
                "- Verdict: pending",
                "done task lacks completed independent review",
            ),
            "- Result: approved": (
                "- Result: pending",
                "done task lacks completed owner review",
            ),
        }
        for original, (replacement, expected) in mutations.items():
            with self.subTest(original=original), tempfile.TemporaryDirectory() as temp_dir:
                root = Path(temp_dir)
                self.copy_project(root)
                self.complete_t001(root)
                task = root / "docs/tasks/T-001-project-initialization.md"
                task.write_text(
                    task.read_text(encoding="utf-8").replace(
                        original, replacement, 1
                    ),
                    encoding="utf-8",
                )
                result = self.run_check(root)
                self.assertNotEqual(result.returncode, 0)
                self.assertIn(expected, result.stdout)


if __name__ == "__main__":
    unittest.main()
