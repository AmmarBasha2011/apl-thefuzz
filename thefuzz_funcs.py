"""مولّد تلقائياً — مكتبة thefuzz لـ APL.

مكتبة thefuzz للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية thefuzz، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

THEFUZZ_FUNCS = {
    "ثيفوز_بروسيس_ديدوب": "thefuzz.process.dedupe",
    "ثيفوز_بروسيس_يكستراكت": "thefuzz.process.extract",
    "ثيفوز_بروسيس_يكستراكت_بيستس": "thefuzz.process.extractBests",
    "ثيفوز_بروسيس_يكستراكت_واحد": "thefuzz.process.extractOne",
    "ثيفوز_بروسيس_يكستراكت_ويثاوت_وردير": "thefuzz.process.extractWithoutOrder",
    "ثيفوز_فوز_Q_راتيو": "thefuzz.fuzz.QRatio",
    "ثيفوز_فوز_UQ_راتيو": "thefuzz.fuzz.UQRatio",
    "ثيفوز_فوز_UW_راتيو": "thefuzz.fuzz.UWRatio",
    "ثيفوز_فوز_W_راتيو": "thefuzz.fuzz.WRatio",
    "ثيفوز_فوز_بارتيال_توكين_رتّب_راتيو": "thefuzz.fuzz.partial_token_sort_ratio",
    "ثيفوز_فوز_بارتيال_توكين_ضبط_راتيو": "thefuzz.fuzz.partial_token_set_ratio",
    "ثيفوز_فوز_بارتيال_راتيو": "thefuzz.fuzz.partial_ratio",
    "ثيفوز_فوز_توكين_رتّب_راتيو": "thefuzz.fuzz.token_sort_ratio",
    "ثيفوز_فوز_توكين_ضبط_راتيو": "thefuzz.fuzz.token_set_ratio",
    "ثيفوز_فوز_راتيو": "thefuzz.fuzz.ratio",
    "ثيفوز_وتيلس_اسي_فقط": "thefuzz.utils.ascii_only",
    "ثيفوز_وتيلس_فول_بروسيس": "thefuzz.utils.full_process",
}

THEFUZZ_CONSTS = {
}

IMPORT_MODULES = ['thefuzz', 'thefuzz.fuzz', 'thefuzz.process', 'thefuzz.utils']
IMPORT_CHECK = r"(?<![\w.])(?:thefuzz)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

THEFUZZ_HELP = [
    "# thefuzz - مكتبة thefuzz للغة APL",
]

_THEFUZZ_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _thefuzz_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in THEFUZZ_CONSTS:
        return THEFUZZ_CONSTS[word]
    if word in THEFUZZ_FUNCS:
        return THEFUZZ_FUNCS[word] + (open_paren or "")
    return match.group(0)


def THEFUZZ_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _THEFUZZ_TOKEN.sub(_thefuzz_replace, text)
