"""مولّد تلقائياً — مكتبة gb_io لـ APL.

مكتبة gb_io للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية gb_io، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GB_IO_FUNCS = {
    "جب_يو_اربط": "gb_io.Join",
    "جب_يو_بوند": "gb_io.Bond",
    "جب_يو_بيتوين": "gb_io.Between",
    "جب_يو_ريفيرينك": "gb_io.Reference",
    "جب_يو_ريفيرينك_انسخ": "gb_io.Reference.copy",
    "جب_يو_ريكورد": "gb_io.Record",
    "جب_يو_ريكورد_انسخ": "gb_io.Record.copy",
    "جب_يو_ريكورد_ريدير": "gb_io.RecordReader",
    "جب_يو_ساورك": "gb_io.Source",
    "جب_يو_ساورك_انسخ": "gb_io.Source.copy",
    "جب_يو_فيتور": "gb_io.Feature",
    "جب_يو_فيتور_انسخ": "gb_io.Feature.copy",
    "جب_يو_كواليفير": "gb_io.Qualifier",
    "جب_يو_كواليفير_انسخ": "gb_io.Qualifier.copy",
    "جب_يو_كومبليمينت": "gb_io.Complement",
    "جب_يو_لوكاتيون": "gb_io.Location",
    "جب_يو_ليب_تكرار": "gb_io.lib.iter",
    "جب_يو_ليب_حمّل": "gb_io.lib.load",
    "جب_يو_ليب_فرّغ": "gb_io.lib.dump",
    "جب_يو_مدى": "gb_io.Range",
    "جب_يو_واحد_من": "gb_io.OneOf",
    "جب_يو_وردير": "gb_io.Order",
    "جب_يو_يكستيرنال": "gb_io.External",
}

GB_IO_CONSTS = {
}

IMPORT_MODULES = ['gb_io', 'gb_io.lib']
IMPORT_CHECK = r"(?<![\w.])(?:gb_io)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GB_IO_HELP = [
    "# gb_io - مكتبة gb_io للغة APL",
]

_GB_IO_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _gb_io_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GB_IO_CONSTS:
        return GB_IO_CONSTS[word]
    if word in GB_IO_FUNCS:
        return GB_IO_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GB_IO_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GB_IO_TOKEN.sub(_gb_io_replace, text)
