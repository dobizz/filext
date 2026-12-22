from typing import Union

from filext.utils import get_bytes, validate_header, validate_trailer


def is_microsoft_openxml(file: Union[str, bytes]) -> bool:
    data = get_bytes(file)
    header = b"\x50\x4b\x03\x04\x14\x00\x06\x00"
    header_offset = 0
    trailer = b"\x50\x4b\x05\x06"
    trailer_offset = 18

    return validate_header(data, header, header_offset) and validate_trailer(
        data, trailer, trailer_offset
    )


def is_compound_file_binary_format(file: Union[str, bytes]) -> bool:
    data = get_bytes(file)
    header = b"\xd0\xcf\x11\xe0\xa1\xb1\x1a\xe1"
    header_offset = 0

    return validate_header(data, header, header_offset)


def is_doc(file: Union[str, bytes]) -> bool:
    data = get_bytes(file)
    header = b"\xec\xa5\xc1\x00"
    header_offset = 512
    return is_compound_file_binary_format(data) and validate_header(
        data, header, header_offset
    )


def is_docx(file: Union[str, bytes]) -> bool:
    data = get_bytes(file)
    return is_microsoft_openxml(data) and b"word/document.xml" in data


def is_xls(file: Union[str, bytes]) -> bool:
    data = get_bytes(file)
    header1 = b"\xfd\xff\xff\xffnn\x00"
    header2 = b"\xfd\xff\xff\xffnn\x02"
    header3 = b"\x09\x08\x10\x00\x00\x06\x05\x00"
    header_offset = 512
    return is_compound_file_binary_format(data) and any(
        (
            validate_header(data, header1, header_offset),
            validate_header(data, header2, header_offset),
            validate_header(data, header3, header_offset),
        )
    )


def is_xlsx(file: Union[str, bytes]) -> bool:
    data = get_bytes(file)
    return is_microsoft_openxml(data) and b"xl/workbook.xml" in data


def is_ppt(file: Union[str, bytes]) -> bool:
    data = get_bytes(file)
    header1 = b"\xa0\x46\x1d\xf0"
    header2 = b"\x00\x6e\x1e\xf0"
    header3 = b"\x0f\x00\xe8\x03"
    header4 = b"\xfd\xff\xff\xffnnnn\x00\x00"
    file_signature1 = b"\x50\x00\x6f\x00\x77\x00\x65\x00\x72\x00\x50\x00\x6f\x00\x69\x00\x6e\x00\x74\x00\x20\x00\x44\x00\x6f\x00\x63\x00\x75\x00\x6d\x00\x65\x00\x6e\x00\x74\x00"
    file_signature2 = b"\x5f\xc0\x91\xe3"
    header_offset = 512
    return is_compound_file_binary_format(data) and any(
        (
            validate_header(data, header1, header_offset),
            validate_header(data, header2, header_offset),
            validate_header(data, header3, header_offset),
            validate_header(data, header4, header_offset),
            (file_signature1 in data and file_signature2 in data),
        )
    )


def is_pptx(file: Union[str, bytes]) -> bool:
    data = get_bytes(file)
    return is_microsoft_openxml(data) and b"ppt/presentation.xml" in data


def is_pdf(file: Union[str, bytes]) -> bool:
    data = get_bytes(file)
    header = b"\x25\x50\x44\x46"
    return validate_header(data, header)


def is_png(file: Union[str, bytes]) -> bool:
    data = get_bytes(file)
    header = b"\x89\x50\x4e\x47\x0d\x0a\x1a\x0a"
    trailer = b"\x49\x45\x4e\x44\xae\x42\x60\x82"
    return validate_header(data, header) and validate_trailer(data, trailer)


def is_jpg(file: Union[str, bytes]) -> bool:
    data = get_bytes(file)
    header = b"\xff\xd8\xff"
    trailer = b"\xff\xd9"
    return validate_header(data, header) and validate_trailer(data, trailer)


def is_gif(file: Union[str, bytes]) -> bool:
    data = get_bytes(file)
    header1 = b"\x47\x49\x46\x38\x37\x61"
    header2 = b"\x47\x49\x46\x38\x39\x61"
    return validate_header(data, header1) or validate_header(data, header2)


def is_bmp(file: Union[str, bytes]) -> bool:
    data = get_bytes(file)
    header = b"\x42\x4d"
    return validate_header(data, header)


def is_tif(file: Union[str, bytes]) -> bool:
    data = get_bytes(file)
    header = b"\x49\x49\x2a\x00"
    return validate_header(data, header)


def is_heic(file: Union[str, bytes]) -> bool:
    data = get_bytes(file)
    header = b"ftypheic"
    offset = 4
    return validate_header(data, header, offset)
