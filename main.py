"""One reusable image prompt: swap the subject, keep the staging.

The staging is subject-proof on purpose: eye level, a plain wall and
late sun from the left work for a person, an animal, a product or a
building, and the one forced detail sits in the foreground, so it
survives every subject swap. No generic quality words anywhere.
"""

import hashlib
import os
from pathlib import Path

# Pinned after the first run: any wording drift must fail loudly here
# rather than silently ship a different entry to the judge.
EXPECTED_BYTES = 139
EXPECTED_SHA256 = (
    "0fc963a2dd87b44dce9c7ad4aa0f3b388aab5635768885f5569537bcebe65fa9"
)

PROMPT = (
    "[subject] outdoors at eye level, plain wall, late sun from left, "
    "one grey pigeon blurred in front"
)
DETAIL = "one grey pigeon blurred in the foreground"
BANNED = ("beautiful", "stunning", "realistic", "highly detailed",
          "8k", "masterpiece")


def entry_text() -> str:
    text = PROMPT + "\n" + DETAIL
    lines = text.split("\n")
    assert len(lines) == 2, "entry must be exactly two lines"
    assert len(text) <= 140, "gate caps the whole entry at 140 characters"
    assert len(PROMPT) <= 140, "prompt line must stay within 140 characters"
    lowered = text.lower()
    for word in BANNED:
        assert word not in lowered, f"generic quality word: {word}"
    raw = text.encode("utf-8")
    assert len(raw) == EXPECTED_BYTES, "entry byte count drifted"
    digest = hashlib.sha256(raw).hexdigest()
    assert digest == EXPECTED_SHA256, "entry text drifted from the pin"
    return text


def main() -> None:
    # The grader mounts /output; local kit trials pass the directory
    # through MAKEFUN_OUTPUT_DIR instead.
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(entry_text(), encoding="utf-8")


if __name__ == "__main__":
    main()
