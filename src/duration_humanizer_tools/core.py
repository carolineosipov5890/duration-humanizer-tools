"""Convert a float number of seconds into a compact human-readable string.

Design decisions are documented in the README. The parser is deliberately
strict: only non-negative, finite seconds are accepted, because negative
durations have no obvious meaning in the compact format and silently
clamping them would hide bugs in callers.
"""

from __future__ import annotations

import math

__all__ = ["humanize_duration"]

# Units in descending order. Each tuple is (suffix, seconds per unit).
_UNITS = (
    ("d", 86400.0),
    ("h", 3600.0),
    ("m", 60.0),
    ("s", 1.0),
)


def humanize_duration(seconds: float) -> str:
    """Return a compact duration string for *seconds*.

    The result uses the suffixes ``d``, ``h``, ``m`` and ``s`` in that order
    and omits any unit whose value is zero. When every unit is zero the
    function returns ``"0s"`` so callers always get a non-empty string.

    Only the integer part of each unit is emitted; fractional seconds are
    truncated. This keeps the output short and predictable, which is the
    whole point of the compact format. Use :func:`round` on the input first
    if you need rounding rather than truncation.

    Args:
        seconds: A non-negative, finite number of seconds.

    Returns:
        A string such as ``"3h12m45s"``, ``"45s"`` or ``"0s"``.

    Raises:
        TypeError: If *seconds* is not an int or float.
        ValueError: If *seconds* is negative, NaN or infinite.
    """
    if isinstance(seconds, bool):
        # bool is a subclass of int; treating True as 1 second would be
        # surprising in a duration API, so reject it explicitly.
        raise TypeError("seconds must be a number, not a bool")
    if not isinstance(seconds, (int, float)):
        raise TypeError("seconds must be an int or float")

    value = float(seconds)
    if math.isnan(value) or math.isinf(value):
        raise ValueError("seconds must be finite")
    if value < 0:
        raise ValueError("seconds must be non-negative")

    # Truncate to whole seconds up front. Working in integers avoids the
    # floating point drift that repeated subtraction would introduce.
    total_seconds = int(value)

    if total_seconds == 0:
        return "0s"

    parts = []
    remainder = total_seconds
    for suffix, unit_seconds in _UNITS:
        unit_int = int(unit_seconds)
        amount, remainder = divmod(remainder, unit_int)
        if amount:
            parts.append(f"{amount}{suffix}")

    return "".join(parts)
