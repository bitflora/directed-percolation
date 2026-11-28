"""Exact fixture checks for executable modes; no timing assertions."""
import json
import os
from pathlib import Path
import subprocess
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]


class EngineTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.builds = []
        for features in ("", "u32", "u16", "u32,wide"):
            target = ROOT / "enum/target/fixture-tests" / (features.replace(",", "-") or "default")
            cmd = ["cargo", "build", "--quiet", "--manifest-path", str(ROOT / "enum/Cargo.toml"),
                   "--target-dir", str(target)]
            if features:
                cmd += ["--features", features]
            result = subprocess.run(cmd, capture_output=True, text=True)
            if result.returncode:
                raise RuntimeError(result.stderr)
            cls.builds.append((features, target / "debug"))
        cls.bulk = json.loads((ROOT / "analysis/m0_order15.json").read_text())
        cls.wall = json.loads((ROOT / "analysis/wall_order30.json").read_text())

    def run_engine(self, directory, binary, args, ref, profile=False):
        env = {k: v for k, v in os.environ.items() if not k.startswith("DP_")}
        if profile:
            env["DP_PROFILE"] = "1"
        exe = directory / (binary + (".exe" if os.name == "nt" else ""))
        result = subprocess.run([str(exe)] + args, env=env, capture_output=True, text=True, check=True)
        if binary == "dpenum":
            self.assertEqual("profile:" in result.stderr, profile)
            if profile:
                lines = [line for line in result.stderr.splitlines() if line.startswith("profile:")]
                # Counters reset between primes, and worker-local contributions
                # are merged. The two primes have identical state structure here.
                self.assertEqual(len(lines), 2)
                counts = [line.split("bound calls ")[1] for line in lines]
                self.assertEqual(counts[0], counts[1])
                self.assertGreater(int(counts[0].split()[0]), 0)
        records = [json.loads(line) for line in result.stdout.splitlines()]
        self.assertEqual(len(records), 2)
        self.assertEqual(len({rec["prime"] for rec in records}), 2)
        for rec in records:
            self.assertEqual(rec["n"], len(ref["S"])-1)
            for name, values in ref.items():
                if isinstance(values, list) and not (name == "mu20" and "--no-x" in args):
                    self.assertEqual(rec[name], [x % rec["prime"] for x in values], name)

    def test_resume_validates_identity_and_repairs_only_incomplete_tail(self):
        directory = self.builds[0][1]
        with tempfile.TemporaryDirectory() as tmp:
            output = Path(tmp) / "mixed.jsonl"

            def run(binary, *extra, check=True):
                exe = directory / (binary + (".exe" if os.name == "nt" else ""))
                return subprocess.run([str(exe), "-n", "8", "--threads", "1", "--primes", "1",
                                       "-o", str(output), *extra], capture_output=True, check=check)

            run("dpenum")
            bulk = output.read_bytes().rstrip()
            output.write_bytes(bulk)  # complete record, missing delimiter
            run("dpwall")
            wall = output.read_bytes().splitlines()[1]
            self.assertEqual(json.loads(wall)["model"], "bond_wall")
            for binary, prefix, args in (("dpwall", bulk, []),
                                         ("dpenum", wall, ["--spill", tmp])):
                damaged = wall if binary == "dpwall" else bulk
                output.write_bytes(prefix + b"\n" + damaged[:damaged.index(b"[") + 2])
                run(binary, *args)
                rows = [json.loads(line) for line in output.read_bytes().splitlines()]
                self.assertEqual({r["model"] for r in rows}, {"bond", "bond_wall"})
                expected = json.loads(damaged)
                for k, v in expected.items():
                    if k != "seconds":
                        self.assertEqual(rows[1][k], v)
                before = output.read_bytes()
                run(binary, *args)
                self.assertEqual(output.read_bytes(), before)
            invalid = json.loads(wall)
            invalid["T"].pop()
            for bad in (json.dumps(invalid).encode(), b'{"n":'):
                before = bad + b"\n" + bulk + b"\n"
                output.write_bytes(before)
                self.assertNotEqual(run("dpwall", check=False).returncode, 0)
                self.assertEqual(output.read_bytes(), before)

    def test_bulk_coefficients_across_execution_and_diagnostic_modes(self):
        modes = ((["--threads", "1"], False),
                 (["--threads", "1", "--park", "-v"], True),
                 (["--threads", "3", "--block", "3"], False),
                 (["--threads", "3", "--block", "3", "-v"], False),
                 (["--threads", "3", "--block", "3", "-v"], True),
                 (["--threads", "2", "--no-mirror"], False),
                 (["--threads", "2", "--loose", "--no-x"], False))
        for features, directory in self.builds:
            for model in ("bond", "site"):
                for args, profile in modes:
                    with self.subTest(features=features, model=model, args=args, profile=profile):
                        self.run_engine(directory, "dpenum", ["-n", "15", "--"+model,
                                        "--primes", "2"] + args, self.bulk[model], profile)

    def test_wall_coefficients_in_memory_and_on_disk(self):
        for features, directory in self.builds:
            with tempfile.TemporaryDirectory() as td:
                for args in (["--threads", "1"], ["--threads", "3", "--block", "2", "-v"],
                             ["--threads", "3", "--block", "3", "--spill", td,
                              "--spill-above", "0", "--shards", "8"]):
                    with self.subTest(features=features, args=args):
                        self.run_engine(directory, "dpwall", ["-n", "30", "--primes", "2"]+args, self.wall)
                self.assertEqual(list(Path(td).iterdir()), [])


if __name__ == "__main__":
    unittest.main()
