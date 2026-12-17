import hashlib
import os

LINE = "That dent in me is shaped exactly like you thinking about your ex again."
EXPECTED_BYTES = 72
EXPECTED_SHA256 = "d325580717a0491b139f53f6bd213e00e267e0fdbebcec32c9b21911708cbe75"


def main():
    text = LINE.strip()
    assert 1 <= len(text) <= 140
    assert text.endswith(".")
    data = text.encode("utf-8")
    assert len(data) == EXPECTED_BYTES
    assert hashlib.sha256(data).hexdigest() == EXPECTED_SHA256
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
