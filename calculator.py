"""Programmer Calculator - supports hex/bin/oct/dec parsing and bitwise operations."""


def parse_number(value):
    """
    Parse a number from various formats:
    - Hex: 0xAB, 0XAB
    - Binary: 0b1010, 0B1010
    - Octal: 0o77, 0O77
    - Decimal: 123
    
    Returns an integer.
    """
    if isinstance(value, int):
        return value
    
    if isinstance(value, str):
        value = value.strip()
        # int() with base 0 automatically handles 0x, 0b, 0o prefixes
        return int(value, 0)
    
    raise ValueError(f"Cannot parse number from type {type(value)}")


def add(a, b):
    """Add two numbers."""
    return parse_number(a) + parse_number(b)


def sub(a, b):
    """Subtract b from a."""
    return parse_number(a) - parse_number(b)


def bitwise_and(a, b):
    """Bitwise AND of two numbers."""
    return parse_number(a) & parse_number(b)


def bitwise_or(a, b):
    """Bitwise OR of two numbers."""
    return parse_number(a) | parse_number(b)


def bitwise_xor(a, b):
    """Bitwise XOR of two numbers."""
    return parse_number(a) ^ parse_number(b)


def bitwise_not(a):
    """Bitwise NOT of a number."""
    return ~parse_number(a)


def shift_left(a, bits):
    """Left shift a by bits positions."""
    return parse_number(a) << parse_number(bits)


def shift_right(a, bits):
    """Right shift a by bits positions."""
    return parse_number(a) >> parse_number(bits)
