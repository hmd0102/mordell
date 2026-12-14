"""Dẫn xuất đa thức f(x) từ khóa bí mật K.

Luồng bit giả ngẫu nhiên:  B_i = SHA-256(K || i)  (i: số nguyên 4 byte big-endian,
bắt đầu từ 0), luồng = B_0 || B_1 || ...  Trích lần lượt từng byte v, xét đa thức
monic bậc 8  x^8 + v  và dừng ở đa thức bất khả quy đầu tiên.
"""
from __future__ import annotations

import hashlib
from typing import Iterator

from .gf2n import is_irreducible

KEY_SIZE = 32


def normalize_key(key: bytes | str) -> bytes:
    """Quy khóa về đúng 32 byte."""
    if isinstance(key, str):
        key = key.encode("utf-8")
    if len(key) != KEY_SIZE:
        key = hashlib.sha256(key).digest()
    return key


def hash_stream(key: bytes) -> Iterator[int]:
    """Sinh vô hạn các byte của luồng B_0 || B_1 || ..."""
    i = 0
    while True:
        yield from hashlib.sha256(key + i.to_bytes(4, "big")).digest()
        i += 1


def key_to_polynomial(key: bytes | str, return_trace: bool = False):
    """Trả về đa thức bất khả quy f(x) bậc 8 dẫn xuất từ khóa.

    Lần lượt lấy từng byte v của luồng B_0 || B_1 || ..., dựng f(x) = x^8 + v
    và chạy hàm kiểm tra bất khả quy; byte đầu tiên đạt yêu cầu cho f(x).
    """
    key = normalize_key(key)
    tried = []
    for v in hash_stream(key):
        tried.append(v)
        f = 0x100 | v              # f(x) = x^8 + v
        if is_irreducible(f):      # kiểm tra bằng phép chia thử
            return (f, tried) if return_trace else f
    raise AssertionError("unreachable")
