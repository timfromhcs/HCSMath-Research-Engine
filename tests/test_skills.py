import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EXPECTED = {
    "hcsmath-fidelity": ["verbatim", "date checked", "hash"],
    "hcsmath-prover": ["kernel", "#print axioms", "sorryAx", "oracle"],
    "hcsmath-counterprover": ["none_within_bound", "never", "proof"],
    "hcsmath-auditor": ["unittest discover", "sorry", "Never approve your own"],
    "hcsmath-literature": ["primary source", "date checked", "unverified"],
    "hcsmath-publisher": ["SHA-256", "approval", "MIT"],
}


class TestSkills(unittest.TestCase):
    def test_all_role_skills_exist_with_frontmatter(self):
        for name in EXPECTED:
            p = ROOT / "skills" / name / "SKILL.md"
            self.assertTrue(p.is_file(), f"missing skill {name}")
            text = p.read_text(encoding="utf-8")
            m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
            self.assertIsNotNone(m, f"{name}: missing frontmatter")
            fm = m.group(1)
            self.assertIn(f"name: {name}", fm)
            self.assertIn("description:", fm)

    def test_skills_encode_their_hard_gates(self):
        for name, needles in EXPECTED.items():
            text = (ROOT / "skills" / name / "SKILL.md").read_text(
                encoding="utf-8")
            for needle in needles:
                self.assertIn(needle, text, f"{name}: missing gate {needle!r}")


if __name__ == "__main__":
    unittest.main()
