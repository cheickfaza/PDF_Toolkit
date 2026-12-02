"""Tests for the pdftoolkit unified CLI."""

import pytest

from pdftoolkit import __version__
from pdftoolkit.cli import build_parser, main


class TestParser:
    def test_version_flag(self, capsys):
        with pytest.raises(SystemExit) as exc:
            with capsys.disabled():
                build_parser().parse_args(["--version"])
        assert exc.value.code == 0

    def test_help(self, capsys):
        with pytest.raises(SystemExit) as exc:
            with capsys.disabled():
                main(["--help"])
        assert exc.value.code == 0

    def test_no_command_shows_help(self, capsys):
        assert main([]) == 1
        captured = capsys.readouterr()
        assert "usage" in captured.out.lower()


class TestInfoCommand:
    def test_info_runs(self, capsys):
        assert main(["info"]) == 0
        captured = capsys.readouterr()
        assert "dependency" in captured.out.lower()


class TestCleanCommand:
    def test_clean_end_to_end(self, tmp_path, capsys):
        src = tmp_path / "extracted.txt"
        src.write_text(
            "=== OCR TEXT ===\nCONFIDENTIEL\nKeep this sentence.\n",
            encoding="utf-8",
        )
        out_dir = tmp_path / "cleaned"
        code = main(
            ["clean", str(src), "-o", str(out_dir), "--formats", "txt"]
        )
        assert code == 0
        cleaned = (out_dir / "extracted_cleaned.txt").read_text(encoding="utf-8")
        assert "Keep this sentence." in cleaned
        assert "CONFIDENTIEL" not in cleaned


class TestVersion:
    def test_version_string(self):
        assert isinstance(__version__, str)
        assert len(__version__.split(".")) == 3
