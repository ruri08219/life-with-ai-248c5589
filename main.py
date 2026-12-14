"""Write one funny line about daily life with an AI assistant.

The program emits a single original one-liner to /output/entry.txt and
checks it against the competition gate before writing: UTF-8 text,
between 1 and 140 characters, not only white space, and one line.
"""

import os
import tempfile

LINE = (
    "My brother texted 'ok bring ice'; my assistant summarized it as "
    "'Action item: frozen-water procurement, deadline unspecified.'"
)

OUTPUT_PATH = "/output/entry.txt"


def check_gate(text):
    """Raise AssertionError unless text passes the entry gate."""
    encoded = text.encode("utf-8")
    assert encoded.decode("utf-8") == text, "entry must be valid UTF-8"
    assert 1 <= len(text) <= 140, "entry must be 1 to 140 characters"
    assert text.strip(), "entry must not be only white space"
    assert "\n" not in text and "\r" not in text, "entry must be one line"


def write_entry(text, path=OUTPUT_PATH):
    """Write text to path atomically with mode 0644, creating its folder."""
    folder = os.path.dirname(path)
    os.makedirs(folder, exist_ok=True)
    fd, tmp_path = tempfile.mkstemp(dir=folder, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as handle:
            handle.write(text)
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, path)
    except BaseException:
        if os.path.exists(tmp_path):
            os.unlink(tmp_path)
        raise


def main():
    check_gate(LINE)
    write_entry(LINE)


if __name__ == "__main__":
    main()
