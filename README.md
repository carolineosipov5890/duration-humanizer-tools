# duration-humanizer-tools

Turns a float of seconds into a compact string like `3h12m45s`, dropping any unit that is zero.

```python
from duration_humanizer_tools import humanize_duration

humanize_duration(11645)      # '3h14m5s'
humanize_duration(10800)      # '3h'      (zero minutes and seconds omitted)
humanize_duration(0)          # '0s'
humanize_duration(0.9)        # '0s'      (fractional seconds truncated)
```

## Why this exists

Log lines and CLI output need short durations. `datetime.timedelta` prints
`3:14:05`, which is fine for machines but reads poorly in a sentence, and
`str(timedelta)` grows unwieldy for multi-day spans. This library produces a
single token with explicit unit suffixes, so `1d1h1m1s` is unambiguous and
fits on one line.

The trade-off is precision. The output is truncated to whole seconds rather
than rounded, and only four units are supported (days through seconds).
Rounding was rejected because it can turn `59.9` into `1m`, which looks like
a bug in a log; truncation is monotonic and predictable. If you need rounded
output, call `round()` on the input yourself before passing it in.

## API

`humanize_duration(seconds: float) -> str`

- Accepts `int` or `float`.
- Returns a string using the suffixes `d`, `h`, `m`, `s`, in descending order.
- Zero-valued units are omitted. All-zero input returns `"0s"`.
- Fractional seconds are truncated toward zero.
- Raises `ValueError` for negative, `NaN` or infinite input.
- Raises `TypeError` for non-numeric input, including `bool` (because `True`
  would otherwise silently mean one second).

## Edge case to know about

Because `bool` is a subclass of `int` in Python, `humanize_duration(True)`
raises `TypeError` rather than returning `"1s"`. This is deliberate: a
duration API that accepts booleans is more likely to hide a caller bug than
to serve a real use case.
