from __future__ import annotations

import os
from typing import IO, Optional, Tuple, Union

__all__ = ["FileContent"]

FileContent = Union[bytes, IO[bytes], Tuple[str, bytes]]
"""File contents for a multipart field: bytes, a file opened in binary mode, or `(filename, bytes)`."""


def to_file(value: object, field: str) -> Optional[Tuple[str, bytes]]:
    """The `(filename, bytes)` of an upload, or None when the value isn't a file."""
    if isinstance(value, (bytes, bytearray, memoryview)):
        return field, bytes(value)
    if isinstance(value, tuple) and len(value) == 2 and isinstance(value[0], str) and isinstance(value[1], (bytes, bytearray)):
        return value[0], bytes(value[1])
    read = getattr(value, "read", None)
    if callable(read):
        # Read now, so a retry sends the same bytes instead of an exhausted stream.
        content = read()
        if isinstance(content, str):
            content = content.encode()
        name = getattr(value, "name", None)
        return (os.path.basename(name) if isinstance(name, str) and name else field), bytes(content)
    return None
