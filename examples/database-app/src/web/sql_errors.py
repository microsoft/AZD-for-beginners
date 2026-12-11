"""Extract only SQLSTATE and native numeric codes; never return driver messages."""

import re

_STATE = re.compile(r"[A-Z0-9]{5}\Z")
_NATIVE_CODE = re.compile(
    r"\((-?\d{1,10})\)(?:\s+\([A-Za-z][A-Za-z0-9_]*\))?(?=;|$)"
)
_SUMMARY = re.compile(
    r"\bSQLSTATE=([A-Z0-9]{5}|unknown); "
    r"SQLCODES=(none|-?\d{1,10}(?:,-?\d{1,10})*)(?=\r?\n|$)"
)


def _format(state, codes):
    numbers = sorted({int(code) for code in codes if -(2**31) <= int(code) < 2**31})
    return f"SQLSTATE={state}; SQLCODES={','.join(map(str, numbers)) or 'none'}"


def sql_error_summary(error):
    args = error.args
    if not args or not isinstance(args[0], str) or not _STATE.fullmatch(args[0]):
        return _format("unknown", [])
    codes = [
        code
        for record in args[1:]
        if isinstance(record, str)
        for code in _NATIVE_CODE.findall(record)
    ]
    return _format(args[0], codes)


def extract_sql_error_summary(stderr):
    matches = _SUMMARY.findall(stderr or "")
    if not matches:
        return ""
    state, codes = matches[-1]
    return _format(state, [] if codes == "none" else codes.split(","))
