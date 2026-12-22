from pathlib import Path
from typing import Callable, Dict, Union


def get_bytes(file: Union[str, bytes, Path]) -> bytes:
    """
    Returns the raw bytes of a given file.

    Args:
        file (Union[str, bytes]): path to file or bytes of file

    Raises:
        TypeError: if file argument is not str or bytes

    Returns:
        bytes: bytes of file
    """
    if isinstance(file, str):
        with open(file, "rb") as fh:
            file_bytes = fh.read()
    elif isinstance(file, bytes):
        file_bytes = file
    elif isinstance(file, Path):
        file_bytes = file.read_bytes()
    else:
        raise TypeError
    return file_bytes


def validate_header(data: bytes, header: bytes, offset: int = 0) -> bool:
    """
    Validates file header by checking the header data from a given offset

    Args:
        data (bytes): bytes of file to check
        header (bytes): bytes of header
        offset (int, optional): byte offset position from start of file. Defaults to 0.

    Returns:
        bool: True if header is valid, else False if invalid
    """
    return data[offset : len(header) + offset] == header


def validate_trailer(data: bytes, trailer: bytes, offset: int = 0) -> bool:
    """
    Validates file trailer by checking the trailer from a given offset

    Args:
        data (bytes): bytes of file to check
        trailer (bytes): bytes of trailer
        offset (int, optional): byte offset position from end of file. Defaults to 0.

    Returns:
        bool: True if trailer is valid, else False if invalid
    """
    length = len(data)
    return data[length - len(trailer) - offset : length - offset] == trailer


def lookup_file_type(
    file: Union[str, bytes, Path], file_types: Dict[str, Callable]
) -> Union[str, None]:
    """Return the first matching type in the mapping's insertion order.

    The input is loaded once before checking classifiers. Ordered checks avoid
    thread-pool overhead and make ambiguous matches deterministic.
    """
    data = get_bytes(file)
    for file_type, checker in file_types.items():
        if checker(data):
            return file_type
    return None
