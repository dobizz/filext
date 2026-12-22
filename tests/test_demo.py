import pathlib

from filext import whatdoc, whatfile, whatimage
from filext import functions


def test_whatfile(all_files):
    file_ext = pathlib.Path(all_files).suffix.strip(".")
    image_type = whatfile(all_files)
    assert file_ext == image_type


def test_whatfile_reads_path_once(monkeypatch):
    data = pathlib.Path("tests/files/image.png").read_bytes()
    reads = []

    def read_once(file):
        reads.append(file)
        return data

    monkeypatch.setattr(functions, "get_bytes", read_once)

    assert whatfile("tests/files/image.png") == "png"
    assert reads == ["tests/files/image.png"]


def test_whatfile_accepts_bytes():
    data = pathlib.Path("tests/files/image.png").read_bytes()
    assert whatfile(data) == "png"


def test_documents(document_files):
    file_ext = pathlib.Path(document_files).suffix.strip(".")
    image_type = whatdoc(document_files)
    assert file_ext == image_type


def test_images(image_files):
    file_ext = pathlib.Path(image_files).suffix.strip(".")
    image_type = whatimage(image_files)
    assert file_ext == image_type
