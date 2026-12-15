import unittest
from hcsmath.audit import (audit_lean_source, print_axioms_template,
                           trust_boundary_report)

class TestAudit(unittest.TestCase):
    def test_clean(self):
        r = audit_lean_source("theorem t : 1 = 1 := rfl\n")
        self.assertTrue(r.ok)

    def test_sorry_and_admit(self):
        r = audit_lean_source("theorem t : True := by sorry\ntheorem u : True := by admit\n")
        self.assertEqual([f.kind for f in r.findings], ["sorry", "admit"])
        self.assertTrue(r.has_incomplete_proof)

    def test_comments_and_strings_ignored(self):
        src = '-- sorry here\n/- admit /- nested sorry -/ still comment -/\n#eval "sorry"\ntheorem t : True := trivial\n'
        self.assertTrue(audit_lean_source(src).ok)

    def test_axiom_unsafe_native_decide(self):
        src = "axiom my_ax : False\nunsafe def f := 1\ntheorem t : True := by native_decide\n"
        kinds = {f.kind for f in audit_lean_source(src).findings}
        self.assertEqual(kinds, {"axiom", "unsafe", "native_decide"})

    def test_word_boundary(self):
        self.assertTrue(audit_lean_source("def sorryFree := 1\n").ok)

    def test_attribute_axiom_and_sorryAx_flagged(self):
        # Auditor bypasses (Lead fix slice): attribute prefix, sorryAx term
        for src in ("@[simp] axiom sneaky : True\n",
                    "@[simp] private axiom sneaky : True\n",
                    "theorem t : True := sorryAx\n"):
            r = audit_lean_source(src)
            self.assertFalse(r.ok, src)
        kinds = {f.kind for f in audit_lean_source(
            "theorem t : True := sorryAx\n").findings}
        self.assertEqual(kinds, {"sorryAx"})

    def test_char_literal_does_not_hide_sorry(self):
        src = "def c := '\"'\ntheorem t : True := by sorry\n"
        self.assertIn("sorry", {f.kind for f in audit_lean_source(src).findings})
        # char literals themselves are clean, identifier primes are not literals
        self.assertTrue(audit_lean_source("def c := 'a'\ndef d := '\\''\n").ok)
        src2 = "def x' := 1\ntheorem t : True := by sorry\n"
        self.assertIn("sorry", {f.kind for f in audit_lean_source(src2).findings})

    def test_template_and_report(self):
        self.assertIn("#print axioms my_thm", print_axioms_template("my_thm"))
        with self.assertRaises(ValueError):
            print_axioms_template("bad name; rm")
        rep = trust_boundary_report([audit_lean_source("theorem t := by sorry")])
        self.assertEqual(rep["incomplete_proofs"], 1)

if __name__ == "__main__":
    unittest.main()
