"""Check every mapped hook sound file exists with the exact name hooks.py looks up.

Run: python3 -m unittest .claude/hooks/scripts/test_hooks.py
The exact-case check matters on Linux, where Setup.wav and setup.wav differ.
"""

import importlib.util
import unittest
from pathlib import Path

SCRIPTS_DIR = Path(__file__).parent
SOUNDS_DIR = SCRIPTS_DIR.parent / "sounds"

spec = importlib.util.spec_from_file_location("hooks", SCRIPTS_DIR / "hooks.py")
hooks = importlib.util.module_from_spec(spec)
spec.loader.exec_module(hooks)


class HookSoundFilesTest(unittest.TestCase):
    def test_every_mapped_sound_file_exists(self):
        sounds = list(hooks.HOOK_SOUND_MAP.values())
        sounds += list(hooks.AGENT_HOOK_SOUND_MAP.values())
        sounds += [sound for _, sound in hooks.BASH_PATTERNS]
        for sound in sounds:
            folder = SOUNDS_DIR / sound.split("-")[0]
            for extension in (".wav", ".mp3"):
                path = folder / f"{sound}{extension}"
                with self.subTest(path=str(path)):
                    self.assertTrue(path.is_file(), f"missing sound file: {path}")


if __name__ == "__main__":
    unittest.main()
