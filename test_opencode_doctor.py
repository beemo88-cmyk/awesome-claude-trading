import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch
import opencode_doctor as doctor

class DoctorTests(unittest.TestCase):
    def test_exact_profile_copy(self):
        spec = doctor.load_manifest()
        with TemporaryDirectory() as d:
            target = Path(d)
            doctor.copy_profiles(target)
            expected = set(spec.get("root_files", []))
            expected |= {f".opencode/agents/{x}.md" for x in spec["agents"]}
            expected |= {f".opencode/commands/{x}.md" for x in spec["commands"]}
            expected |= {f".opencode/skills/{x}/SKILL.md" for x in spec["skills"]}
            self.assertEqual(expected, {p.relative_to(target).as_posix() for p in target.rglob("*") if p.is_file()})

    def test_deny_override(self):
        rules = [{"permission":"*", "pattern":"*", "action":"allow"},
                 {"permission":"bash", "pattern":"*", "action":"deny"}]
        self.assertEqual(doctor.effective_permission(rules, "bash"), "deny")

    def test_missing_registration_fails(self):
        checks = doctor.evaluate([], [], [], doctor.load_manifest())
        self.assertTrue(checks)
        self.assertFalse(any(checks.values()))

    def test_no_inherited_keys(self):
        with patch.dict("os.environ", {"OPENAI_API_KEY":"test", "ALPACA_API_KEY":"test"}):
            env = doctor.isolated_env("/tmp/doctor", "password")
        self.assertNotIn("OPENAI_API_KEY", env)
        self.assertNotIn("ALPACA_API_KEY", env)

if __name__ == "__main__":
    unittest.main()
