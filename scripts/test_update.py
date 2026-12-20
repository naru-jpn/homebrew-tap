import hashlib
import unittest

from update_rein import generate


class FormulaTest(unittest.TestCase):
    def test_archives(self):
        items = [f"rein_0.1.0_{os}_{cpu}.tar.gz" for os in ("linux", "darwin") for cpu in ("arm64", "amd64")]
        sums = "\n".join(f"{hashlib.sha256(n.encode()).hexdigest()}  {n}" for n in items)
        result = generate("0.1.0", sums, lambda url: url.split("/")[-1].encode())
        self.assertEqual(result.count("sha256 "), 4)
        self.assertNotIn('  version "', result)
        for name in items:
            self.assertIn(f"/v0.1.0/{name}", result)
        with self.assertRaises(ValueError):
            generate("0.1.0", sums, lambda url: b"changed")
        with self.assertRaises(ValueError):
            generate("dev", sums, lambda url: b"")
