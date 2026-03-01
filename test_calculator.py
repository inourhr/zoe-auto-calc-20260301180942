"""Unit tests for programmer calculator."""

import unittest
from calculator import (
    parse_number,
    add,
    sub,
    bitwise_and,
    bitwise_or,
    bitwise_xor,
    bitwise_not,
    shift_left,
    shift_right,
)


class TestParseNumber(unittest.TestCase):
    """Test number parsing from different formats."""

    def test_parse_decimal(self):
        self.assertEqual(parse_number("42"), 42)
        self.assertEqual(parse_number("0"), 0)
        self.assertEqual(parse_number("123"), 123)

    def test_parse_hex(self):
        self.assertEqual(parse_number("0xA"), 10)
        self.assertEqual(parse_number("0xFF"), 255)
        self.assertEqual(parse_number("0x10"), 16)
        self.assertEqual(parse_number("0XAB"), 171)

    def test_parse_binary(self):
        self.assertEqual(parse_number("0b1010"), 10)
        self.assertEqual(parse_number("0b11111111"), 255)
        self.assertEqual(parse_number("0B101"), 5)

    def test_parse_octal(self):
        self.assertEqual(parse_number("0o10"), 8)
        self.assertEqual(parse_number("0o77"), 63)
        self.assertEqual(parse_number("0O12"), 10)

    def test_parse_integer(self):
        self.assertEqual(parse_number(42), 42)
        self.assertEqual(parse_number(0), 0)

    def test_parse_invalid(self):
        with self.assertRaises(ValueError):
            parse_number([])


class TestArithmeticOperations(unittest.TestCase):
    """Test add and subtract operations."""

    def test_add_decimal(self):
        self.assertEqual(add(5, 3), 8)
        self.assertEqual(add(10, 20), 30)

    def test_add_hex(self):
        self.assertEqual(add("0xA", "0x5"), 15)
        self.assertEqual(add("0xFF", 1), 256)

    def test_add_binary(self):
        self.assertEqual(add("0b1010", "0b0101"), 15)

    def test_add_mixed(self):
        self.assertEqual(add("0xA", 5), 15)
        self.assertEqual(add("0b1010", "0o12"), 20)

    def test_sub_decimal(self):
        self.assertEqual(sub(10, 3), 7)
        self.assertEqual(sub(20, 5), 15)

    def test_sub_hex(self):
        self.assertEqual(sub("0xFF", "0xF"), 240)

    def test_sub_binary(self):
        self.assertEqual(sub("0b1010", "0b0101"), 5)

    def test_sub_mixed(self):
        self.assertEqual(sub("0x10", 8), 8)


class TestBitwiseOperations(unittest.TestCase):
    """Test bitwise operations."""

    def test_and_decimal(self):
        self.assertEqual(bitwise_and(12, 10), 8)  # 1100 & 1010 = 1000
        self.assertEqual(bitwise_and(15, 7), 7)

    def test_and_hex(self):
        self.assertEqual(bitwise_and("0xFF", "0x0F"), 15)

    def test_and_binary(self):
        self.assertEqual(bitwise_and("0b1100", "0b1010"), 8)

    def test_or_decimal(self):
        self.assertEqual(bitwise_or(12, 10), 14)  # 1100 | 1010 = 1110
        self.assertEqual(bitwise_or(8, 4), 12)

    def test_or_hex(self):
        self.assertEqual(bitwise_or("0xF0", "0x0F"), 255)

    def test_or_binary(self):
        self.assertEqual(bitwise_or("0b1100", "0b0011"), 15)

    def test_xor_decimal(self):
        self.assertEqual(bitwise_xor(12, 10), 6)  # 1100 ^ 1010 = 0110
        self.assertEqual(bitwise_xor(15, 15), 0)

    def test_xor_hex(self):
        self.assertEqual(bitwise_xor("0xFF", "0xAA"), 85)

    def test_xor_binary(self):
        self.assertEqual(bitwise_xor("0b1100", "0b1010"), 6)

    def test_not_decimal(self):
        self.assertEqual(bitwise_not(0), -1)
        self.assertEqual(bitwise_not(5), -6)  # ~5 = -6 in two's complement

    def test_not_hex(self):
        self.assertEqual(bitwise_not("0x00"), -1)
        self.assertEqual(bitwise_not("0xFF"), -256)

    def test_not_binary(self):
        self.assertEqual(bitwise_not("0b0000"), -1)
        self.assertEqual(bitwise_not("0b1010"), -11)


class TestShiftOperations(unittest.TestCase):
    """Test shift operations."""

    def test_shift_left_decimal(self):
        self.assertEqual(shift_left(1, 3), 8)  # 1 << 3 = 8
        self.assertEqual(shift_left(5, 2), 20)  # 5 << 2 = 20

    def test_shift_left_hex(self):
        self.assertEqual(shift_left("0xF", 4), 240)  # 0xF << 4 = 0xF0

    def test_shift_left_binary(self):
        self.assertEqual(shift_left("0b1010", 2), 40)  # 1010 << 2 = 101000

    def test_shift_right_decimal(self):
        self.assertEqual(shift_right(8, 3), 1)  # 8 >> 3 = 1
        self.assertEqual(shift_right(20, 2), 5)  # 20 >> 2 = 5

    def test_shift_right_hex(self):
        self.assertEqual(shift_right("0xF0", 4), 15)  # 0xF0 >> 4 = 0xF

    def test_shift_right_binary(self):
        self.assertEqual(shift_right("0b101000", 2), 10)  # 101000 >> 2 = 1010


if __name__ == "__main__":
    unittest.main()
