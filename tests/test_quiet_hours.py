"""The Settings "Quiet now" hint agrees with the real sound helper (#8).

Settings' sound tests ignore quiet hours, so a lock that is silent at night
looked like a fault. Settings now says when quiet hours are in force, using
settings/QuietHours.js. This checks that file against bin/hello-sound for
every hour and several windows, in a disposable config root with stand-in
`date`, `wpctl` and `pw-play`; no real sound, settings or session lock.
"""
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

ROOT = Path(os.environ.get("HELLO_LOCK_TEST_ROOT", Path(__file__).resolve().parents[1]))
WINDOWS = ((23, 7), (9, 17), (12, 12), (0, 23), (22, 0), (0, 1))


@unittest.skipUnless(shutil.which("node"), "node is needed to run QuietHours.js")
class QuietNow(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.directory = Path(self.temp.name)
        self.conf = self.directory / "config/hello-lock"
        self.conf.mkdir(parents=True)
        bindir = self.directory / "bin"
        bindir.mkdir()
        for name, script in {
            "date": 'printf "%s\\n" "$HELLO_TEST_HOUR"',
            "wpctl": 'printf "Volume: 0.95\\n"',
            "pw-play": 'touch "$HELLO_TEST_PLAYER"',
        }.items():
            path = bindir / name
            path.write_text("#!/bin/sh\n" + script + "\n")
            path.chmod(0o700)
        self.env = dict(os.environ, XDG_CONFIG_HOME=str(self.directory / "config"),
                        PATH=str(bindir) + ":" + os.environ["PATH"],
                        HELLO_TEST_PLAYER=str(self.directory / "player"))
        self.env.pop("HELLO_LOCK_CONFIG_DIR", None)

    def js(self, cases):
        source = (ROOT / "settings/QuietHours.js").read_text(encoding="utf-8")
        self.assertTrue(source.startswith(".pragma library\n"))
        program = source.split("\n", 1)[1] + (
            "\nprocess.stdout.write(JSON.stringify(JSON.parse(process.argv[1])"
            ".map(function(c) { return active(c[0], c[1], c[2]) })))\n")
        result = subprocess.run(["node", "-e", program, json.dumps(cases)],
                                capture_output=True, text=True, timeout=10, check=True)
        return json.loads(result.stdout)

    def helper_quiet(self, hour, start, end):
        (self.conf / "sound.conf").write_text("QUIET_START=%s\nQUIET_END=%s\n" % (start, end))
        env = dict(self.env, HELLO_TEST_HOUR="%02d" % hour)
        result = subprocess.run([str(ROOT / "bin/hello-sound"), "--policy"], env=env,
                                capture_output=True, text=True, timeout=5, check=True)
        self.assertFalse((self.directory / "player").exists())
        return not json.loads(result.stdout)["enabled"]

    def test_settings_rule_matches_the_sound_helper_every_hour(self):
        cases = [[hour, start, end] for start, end in WINDOWS for hour in range(24)]
        answers = self.js(cases)
        self.assertEqual(len(answers), len(cases))
        for (hour, start, end), answer in zip(cases, answers):
            with self.subTest(start=start, end=end, hour=hour):
                self.assertIs(answer, self.helper_quiet(hour, start, end))

    def test_the_reported_case_and_bad_values(self):
        # #8: 23:34 with the default 23-7 window is quiet; 22:59 and 7:00 are not.
        self.assertEqual(self.js([[23, 23, 7], [22, 23, 7], [6, 23, 7], [7, 23, 7]]),
                         [True, False, True, False])
        self.assertEqual(self.js([[None, 23, 7], [3, None, 7], [3, 23, 24], [3.5, 23, 7], [-1, 23, 7]]),
                         [False] * 5)

    def test_settings_shows_the_hint_and_tests_still_ignore_quiet_hours(self):
        settings = (ROOT / "Settings.qml").read_text(encoding="utf-8")
        self.assertIn('import "settings/QuietHours.js" as QuietHours', settings)
        self.assertIn("quietHours && QuietHours.active(nowHour, quietStart, quietEnd)", settings)
        self.assertIn('tag: root.quietNow ? "QUIET NOW" : ""', settings)
        self.assertIn('"--test", String(name)', settings)
        self.assertIn("stage.s.quietNow", (ROOT / "settings/StageSound.qml").read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
