"""Day 8: file handling.

写一个文本文件，读回并统计行数、单词数和字符数。
"""

from pathlib import Path


def write_sample(path: Path, text: str) -> None:
    path.write_text(text, encoding="utf-8")


def count_stats(path: Path) -> dict[str, int]:
    text = path.read_text(encoding="utf-8")
    return {
        "lines": text.count("\n"),
        "words": len(text.split()),
        "chars": len(text),
    }


def main() -> None:
    path = Path("sample.txt")
    write_sample(path, "hello world\npython is fun\n")
    print("sample.txt stats:", count_stats(path))


if __name__ == "__main__":
    import tempfile

    with tempfile.TemporaryDirectory() as tmp:
        sample = Path(tmp) / "sample.txt"
        write_sample(sample, "hello world\npython is fun\n")
        assert count_stats(sample) == {
            "lines": 2,
            "words": 5,
            "chars": 26,
        }
        empty = Path(tmp) / "empty.txt"
        write_sample(empty, "")
        assert count_stats(empty) == {"lines": 0, "words": 0, "chars": 0}
    main()
