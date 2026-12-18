#
# This file is part of pyasn1 software.
#
# Copyright (c) 2005-2020, Ilya Etingof <etingof@gmail.com>
# License: https://pyasn1.readthedocs.io/en/latest/license.html
#
def to_bytes(value, signed=False, length=0):
    if signed:
        # A signed value needs one sign bit beyond its magnitude, and a
        # negative value's magnitude is the bitwise complement of ~value.
        # Counting the bits of value itself would add a redundant leading
        # 0xff octet to exact powers of 256, such as -128 or -32768.
        length = max((~value if value < 0 else value).bit_length() + 1, length)
    else:
        length = max(value.bit_length(), length)

    return value.to_bytes(length // 8 + (length % 8 and 1 or 0), 'big', signed=signed)
