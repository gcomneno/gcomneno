from __future__ import annotations

import importlib.util
import re
import sys
import unittest
from pathlib import Path


README_PATHS = (Path("README.md"), Path("README.it.md"))

PROFILE_REPOSITORY_LINK_PATTERN = re.compile(
    r"https://github\.com/gcomneno/([A-Za-z0-9_.-]+)"
)
CURATED_SECTION_RANGES = (
    ("01", "02"),
    ("03", "04"),
    ("04", "05"),
)

ATELIER_KIT_DEMO_URL = "https://atelier-kit-public-demo.vercel.app/"
ATELIER_KIT_SOURCE_URL = "https://github.com/gcomneno/atelier-kit"
GIADAWARE_CONTACT_URL = (
    "https://giadaware-portal.giancarlo-cicellyn.workers.dev/contatti/"
)

FEATURED_LINK_LABELS = {
    "README.md": ("Try Atelier-Kit", "Source code", "Contact me at GiadaWare"),
    "README.it.md": ("Prova Atelier-Kit", "Codice sorgente", "Scrivimi su GiadaWare"),
}

SELECTED_PROJECTS = (
    "janus",
    "atelier-kit",
    "cashflow-studio",
    "smart-file-organizer",
    "lele-manager",
    "giadaware-ui-components",
    "gyte",
    "ubuntu-system-tools",
    "giadaware-ai",
    "gyte-ai-learning-pipeline",
)

PRIMARY_RESEARCH = (
    "janus",
    "agnostic-shapes-core",
    "digit-probe",
    "midas",
    "lotto-digit-coverage-dynamics",
    "oeis-probe",
)

SECONDARY_RESEARCH = (
    "turbo-bucketizer",
)

LEARNING = (
    "yocto-qemu-mini-lab",
    "kleis-corso-sviluppo-software",
    "oop-in-c-lab",
    "js-lab-didattico",
    "laravel-postgres-docker-baseline",
    "boardlands",
)

UPDATE_GENERATOR_PATH = (
    Path(__file__).parents[1]
    / "scripts"
    / "update_latest_updates.py"
)
UPDATE_GENERATOR_SPEC = importlib.util.spec_from_file_location(
    "profile_update_latest_updates_contract",
    UPDATE_GENERATOR_PATH,
)
assert (
    UPDATE_GENERATOR_SPEC is not None
    and UPDATE_GENERATOR_SPEC.loader is not None
)
UPDATE_GENERATOR = importlib.util.module_from_spec(UPDATE_GENERATOR_SPEC)
sys.modules[UPDATE_GENERATOR_SPEC.name] = UPDATE_GENERATOR
UPDATE_GENERATOR_SPEC.loader.exec_module(UPDATE_GENERATOR)

GYTE_AI_LEARNING_PIPELINE_URL = (
    "https://github.com/gcomneno/gyte-ai-learning-pipeline"
)
LEGACY_GYTE_STUDY_TOOLS_URL = "https://github.com/gcomneno/gyte-study-tools"

FORBIDDEN_PROFILE_LINKS = (
    "https://github.com/gcomneno/reference-engine",
    "https://github.com/gcomneno/cyse-lab",
    "https://github.com/gcomneno/lasagna-v2",
    "https://github.com/gcomneno/semantic-mail-archivist",
    "https://github.com/gcomneno/grocery-deal-intelligence",
    "https://github.com/gcomneno/testflinger",
    "https://github.com/canonical/testflinger",
)

YOCTO_PULL_REQUESTS = (
    546,
    538,
    543,
    545,
    544,
    513,
    518,
    510,
    533,
    532,
    535,
    524,
    526,
)

CANONICAL_CRAFT_PULL_REQUESTS = (
    ("craft-parts", 1523),
    ("craft-parts", 1485),
    ("craft-parts", 1600),
    ("craft-parts", 1598),
    ("craft-parts", 1562),
    ("craft-parts", 1533),
    ("craft-application", 1068),
    ("craft-providers", 966),
    ("craft-cli", 444),
    ("snapcraft", 6216),
    ("craft-cli", 425),
    ("rockcraft", 1148),
)

CANONICAL_OPERATOR_PULL_REQUESTS = (
    ("operator", 2454),
)

LEGACY_FORK_HEADINGS = {
    "README.md": (
        "Previously contributed — Canonical Craft ecosystem",
        "Other public upstream forks",
    ),
    "README.it.md": (
        "Contributi precedenti — ecosistema Canonical Craft",
        "Altri fork upstream pubblici",
    ),
}


def extract_manual_curated_repositories(text: str) -> set[str]:
    repositories: set[str] = set()

    for start_number, end_number in CURATED_SECTION_RANGES:
        start_marker = f"## <code>{start_number} · "
        end_marker = f"## <code>{end_number} · "

        start = text.find(start_marker)
        if start == -1:
            raise ValueError(
                f"missing curated section start marker: {start_number}"
            )

        end = text.find(end_marker, start + len(start_marker))
        if end == -1:
            raise ValueError(
                f"missing curated section end marker: {end_number}"
            )

        section = text[start:end]
        repositories.update(
            f"gcomneno/{repository}"
            for repository in PROFILE_REPOSITORY_LINK_PATTERN.findall(section)
        )

    return repositories


def assert_tokens_in_order(
    testcase: unittest.TestCase,
    text: str,
    tokens: tuple[str, ...],
    *,
    label: str,
) -> None:
    positions = []
    for token in tokens:
        position = text.find(token)
        testcase.assertNotEqual(position, -1, f"{label}: missing {token}")
        positions.append(position)

    testcase.assertEqual(
        positions,
        sorted(positions),
        f"{label}: entries are not ordered by descending portfolio priority",
    )


class ProfilePriorityOrderingTests(unittest.TestCase):
    def test_atelier_kit_featured_demo_is_prominent_and_bilingual(self) -> None:
        for path in README_PATHS:
            with self.subTest(path=path):
                text = path.read_text(encoding="utf-8")
                intro, marker, _ = text.partition("## <code>01 · ")
                self.assertTrue(marker, f"{path}: Selected Projects section missing")
                demo_label, source_label, contact_label = FEATURED_LINK_LABELS[path.name]
                demo_link = f'<a href="{ATELIER_KIT_DEMO_URL}"><strong>{demo_label}</strong></a>'
                contact_link = f'<a href="{GIADAWARE_CONTACT_URL}"><strong>{contact_label}</strong></a>'
                source_link = f"[{source_label}]({ATELIER_KIT_SOURCE_URL})"

                self.assertEqual(text.count(ATELIER_KIT_DEMO_URL), 1)
                assert_tokens_in_order(
                    self,
                    intro,
                    (demo_link, contact_link, source_link),
                    label=f"{path}: featured links before Selected Projects",
                )

    def test_curated_repository_lists_follow_priority_order(self) -> None:
        for path in README_PATHS:
            text = path.read_text(encoding="utf-8")

            with self.subTest(path=path, section="selected"):
                assert_tokens_in_order(
                    self,
                    text,
                    tuple(
                        f"https://github.com/gcomneno/{repo}) |"
                        for repo in SELECTED_PROJECTS
                    ),
                    label=f"{path}: Selected Projects",
                )

            with self.subTest(path=path, section="primary-research"):
                assert_tokens_in_order(
                    self,
                    text,
                    tuple(
                        f"https://github.com/gcomneno/{repo}) |"
                        for repo in PRIMARY_RESEARCH
                    ),
                    label=f"{path}: primary research",
                )

            with self.subTest(path=path, section="secondary-research"):
                assert_tokens_in_order(
                    self,
                    text,
                    tuple(
                        f"https://github.com/gcomneno/{repo}) |"
                        for repo in SECONDARY_RESEARCH
                    ),
                    label=f"{path}: secondary research",
                )

            with self.subTest(path=path, section="learning"):
                assert_tokens_in_order(
                    self,
                    text,
                    tuple(
                        f"https://github.com/gcomneno/{repo}) |"
                        for repo in LEARNING
                    ),
                    label=f"{path}: learning",
                )

    def test_manual_curation_matches_latest_updates_allowlist(self) -> None:
        curated_repositories = {
            f"gcomneno/{repo}"
            for repo in (
                *SELECTED_PROJECTS,
                *PRIMARY_RESEARCH,
                *SECONDARY_RESEARCH,
                *LEARNING,
            )
        }

        for path in README_PATHS:
            observed_repositories = extract_manual_curated_repositories(
                path.read_text(encoding="utf-8")
            )
            self.assertEqual(
                observed_repositories,
                curated_repositories,
                (
                    f"{path}: actual repositories in manual Sections "
                    "01/03/04 drifted from the curation contract"
                ),
            )

        self.assertEqual(
            UPDATE_GENERATOR.CURATED_REPOSITORIES,
            curated_repositories,
            "manual Sections 01/03/04 and Latest Updates curated allowlist drifted",
        )

    def test_feed_only_repositories_are_explicit(self) -> None:
        self.assertEqual(
            UPDATE_GENERATOR.FEED_ONLY_REPOSITORIES,
            {"gcomneno/giadaware-engineering-workflow"},
        )
        self.assertTrue(
            UPDATE_GENERATOR.FEED_ONLY_REPOSITORIES
            <= UPDATE_GENERATOR.ALLOWED_REPOSITORIES
        )
        self.assertTrue(
            UPDATE_GENERATOR.FEED_ONLY_REPOSITORIES.isdisjoint(
                UPDATE_GENERATOR.CURATED_REPOSITORIES
            )
        )
        for path in README_PATHS:
            self.assertTrue(
                UPDATE_GENERATOR.FEED_ONLY_REPOSITORIES.isdisjoint(
                    extract_manual_curated_repositories(
                        path.read_text(encoding="utf-8")
                    )
                )
            )

    def test_gyte_ai_learning_pipeline_uses_canonical_identity(self) -> None:
        for path in README_PATHS:
            text = path.read_text(encoding="utf-8")

            curated_text, marker, _generated_text = text.partition(
                "<!-- updates:start -->"
            )
            self.assertTrue(
                marker,
                f"{path}: Latest Updates start marker missing",
            )
            self.assertIn(
                (
                    "[GYTE AI Learning Pipeline]"
                    f"({GYTE_AI_LEARNING_PIPELINE_URL}) |"
                ),
                curated_text,
                (
                    f"{path}: canonical GYTE AI Learning Pipeline must "
                    "appear in the Selected Projects table"
                ),
            )
            self.assertNotIn(
                LEGACY_GYTE_STUDY_TOOLS_URL,
                text,
                f"{path}: legacy GYTE Study Tools URL must be absent",
            )
            self.assertIn(
                "GYTE AI Learning Pipeline",
                text,
                f"{path}: canonical GYTE AI Learning Pipeline name missing",
            )
            self.assertNotIn(
                "GYTE Study Tools",
                text,
                f"{path}: legacy GYTE Study Tools name must be absent",
            )

    def test_boardlands_uses_canonical_repository_identity(self) -> None:
        self.assertIn("gcomneno/boardlands", UPDATE_GENERATOR.CURATED_REPOSITORIES)
        self.assertNotIn("gcomneno/boardlab", UPDATE_GENERATOR.CURATED_REPOSITORIES)
        for path in README_PATHS:
            with self.subTest(path=path):
                text = path.read_text(encoding="utf-8")
                self.assertIn("[BoardLands](https://github.com/gcomneno/boardlands)", text)
                self.assertIn("https://gcomneno.github.io/boardlands/dado-goal/", text)
                self.assertNotIn("https://github.com/gcomneno/boardlab", text)
                self.assertNotIn("https://gcomneno.github.io/boardlab/", text)
                self.assertNotIn("`boardlab`", text)

    def test_forbidden_showcase_links_are_absent(self) -> None:
        for path in README_PATHS:
            text = path.read_text(encoding="utf-8")
            for link in FORBIDDEN_PROFILE_LINKS:
                self.assertNotIn(
                    link,
                    text,
                    f"{path}: forbidden showcase link still present: {link}",
                )

    def test_legacy_fork_sections_are_absent(self) -> None:
        for path in README_PATHS:
            text = path.read_text(encoding="utf-8")
            for heading in LEGACY_FORK_HEADINGS[path.name]:
                self.assertNotIn(
                    heading,
                    text,
                    f"{path}: legacy fork-centric heading still present",
                )

    def test_selected_yocto_prs_follow_signal_priority(self) -> None:
        for path in README_PATHS:
            text = path.read_text(encoding="utf-8")
            assert_tokens_in_order(
                self,
                text,
                tuple(
                    "https://github.com/yoctoproject/"
                    f"vscode-bitbake/pull/{number})"
                    for number in YOCTO_PULL_REQUESTS
                ),
                label=f"{path}: selected Yocto pull requests",
            )

    def test_selected_canonical_prs_follow_signal_priority(self) -> None:
        for path in README_PATHS:
            text = path.read_text(encoding="utf-8")

            assert_tokens_in_order(
                self,
                text,
                tuple(
                    f"https://github.com/canonical/{repo}/pull/{number})"
                    for repo, number in CANONICAL_CRAFT_PULL_REQUESTS
                ),
                label=f"{path}: selected Canonical Craft pull requests",
            )

            assert_tokens_in_order(
                self,
                text,
                tuple(
                    f"https://github.com/canonical/{repo}/pull/{number})"
                    for repo, number in CANONICAL_OPERATOR_PULL_REQUESTS
                ),
                label=f"{path}: selected Canonical Operator pull requests",
            )


if __name__ == "__main__":
    unittest.main()
