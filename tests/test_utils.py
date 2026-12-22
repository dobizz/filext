from pathlib import Path

import pytest

from filext.utils import get_bytes


@pytest.mark.parametrize(
    "file",
    [
        "tests/files/image.png",
        Path("tests/files/image.png"),
        Path("tests/files/image.png").read_bytes(),
    ],
)
def test_get_bytes_valid(file):
    assert isinstance(get_bytes(file), bytes)


def test_lookup_file_type_returns_first_match_and_reads_once(monkeypatch):
    from filext import utils

    reads = []
    checked = []
    second_calls = []

    def fake_get_bytes(file):
        reads.append(file)
        return b"content"

    def match(data):
        checked.append(data)
        return True

    monkeypatch.setattr(utils, "get_bytes", fake_get_bytes)

    result = utils.lookup_file_type(
        "sample", {"first": match, "second": lambda data: second_calls.append(data)}
    )

    assert result == "first"
    assert reads == ["sample"]
    assert checked == [b"content"]
    assert second_calls == []


@pytest.mark.parametrize(
    "file",
    [
        0,
        None,
        [],
        {},
        int,
        len,
    ],
)
def test_get_bytes_invalid(file):
    with pytest.raises(TypeError):
        get_bytes(file)
