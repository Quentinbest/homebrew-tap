"""Run from the tap root with python3 -B -m unittest discover -s .github/scripts."""
import hashlib
from pathlib import Path
import re
import unittest
from unittest.mock import patch

import update_cask as updater


def checksum(url):
    return hashlib.sha256(url.encode()).hexdigest()


class UpdateTest(unittest.TestCase):
    def setUp(self):
        self.casks = {t: Path(f"Casks/{t}.rb").read_text() for t in updater.APPS}
        self.download = self.enter_patch(updater, "download_sha", side_effect=checksum)
        self.write = self.enter_patch(Path, "write_text")

    def enter_patch(self, obj, name, **kwargs):
        context = patch.object(obj, name, **kwargs)
        self.addCleanup(context.stop)
        return context.start()

    def run_update(self, token, text, release, event="workflow_dispatch"):
        with patch.object(Path, "read_text", return_value=text):
            updater.update(token, release, event)

    def test_configuration_before_schedule_skip(self):
        for token, text in self.casks.items():
            old = updater.validate(text, token)[0]
            release = dict(tag_name="v" + old, draft=False, prerelease=False)
            for bad in (text.replace("github.com/", "example.org/"),
                        text.replace('.dmg"', '_wrong.dmg"'),
                        text.replace('cask "', 'cask "wrong-')):
                with self.subTest(token=token, bad=bad), self.assertRaises(ValueError):
                    self.run_update(token, bad, release, "schedule")
            self.run_update(token, text, release, "schedule")
            self.run_update(token, text, dict(release, tag_name="v0.0.0"))
        self.download.assert_not_called()
        self.write.assert_not_called()

    def test_swapped_architecture(self):
        text = self.casks["linen"].replace('"aarch64", intel: "x64"', '"x64", intel: "aarch64"')
        with self.assertRaisesRegex(ValueError, "architecture mismatch"):
            self.run_update("linen", text, {})
        self.download.assert_not_called()
        self.write.assert_not_called()

    def test_upgrades_and_rejections(self):
        for token, text in self.casks.items():
            old = updater.validate(text, token)[0]
            new = str(int(old.split(".")[0]) + 1) + ".0.0"
            if token == "linen":
                repo = "Linen"
                names = [f"Linen_{new}_aarch64.dmg", f"Linen_{new}_x64.dmg"]
            else:
                repo = token
                names = [f"Grammatical.Analysis_{new}_universal.dmg"]
            base = f"https://github.com/Quentinbest/{repo}/releases/download/v{new}/"
            assets = [dict(name=n, digest="sha256:" + checksum(base + n)) for n in names]
            release = dict(tag_name="v" + new, draft=False, prerelease=False, assets=assets[::-1])
            hashes = iter(checksum(base + n) for n in names)
            expected = re.sub("[0-9a-f]{64}", lambda _: next(hashes), text.replace(old, new))
            self.run_update(token, text, release)
            self.write.assert_called_once_with(expected)
            self.write.reset_mock()
            self.run_update(token, expected, release)
            for changes in [dict(draft=True), dict(prerelease=True), dict(tag_name="v1.2-beta"),
                            dict(assets=assets[:-1]), dict(assets=assets * 2),
                            dict(assets=assets[:-1] + [dict(assets[-1], digest="sha256:" + "0"*64)])]:
                with self.subTest(token=token, changes=changes), self.assertRaises(ValueError):
                    self.run_update(token, text, dict(release, **changes))
            with self.assertRaisesRegex(ValueError, "Changed asset"):
                self.run_update(token, text.replace(old, new), release)
            self.write.assert_not_called()
