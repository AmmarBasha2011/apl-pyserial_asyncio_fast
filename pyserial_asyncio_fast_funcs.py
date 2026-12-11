"""مولّد تلقائياً — مكتبة pyserial_asyncio_fast لـ APL.

مكتبة serial_asyncio_fast للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية serial_asyncio_fast، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYSERIAL_ASYNCIO_FAST_FUNCS = {
    "سيريال_اسينسيو_فاست_إنشاء_سيريال_كونيكتيون": "serial_asyncio_fast.create_serial_connection",
    "سيريال_اسينسيو_فاست_افتح_سيريال_كونيكتيون": "serial_asyncio_fast.open_serial_connection",
    "سيريال_اسينسيو_فاست_سيريال_ترانسبورت": "serial_asyncio_fast.SerialTransport",
    "سيريال_اسينسيو_فاست_سيريال_ترانسبورت_أغلق": "serial_asyncio_fast.SerialTransport.close",
    "سيريال_اسينسيو_فاست_سيريال_ترانسبورت_ابورت": "serial_asyncio_fast.SerialTransport.abort",
    "سيريال_اسينسيو_فاست_سيريال_ترانسبورت_اكتب": "serial_asyncio_fast.SerialTransport.write",
    "سيريال_اسينسيو_فاست_سيريال_ترانسبورت_اكتب_يوف": "serial_asyncio_fast.SerialTransport.write_eof",
    "سيريال_اسينسيو_فاست_سيريال_ترانسبورت_باوس_ريدينج": "serial_asyncio_fast.SerialTransport.pause_reading",
    "سيريال_اسينسيو_فاست_سيريال_ترانسبورت_جلب_اكتب_بوفير_حجم": "serial_asyncio_fast.SerialTransport.get_write_buffer_size",
    "سيريال_اسينسيو_فاست_سيريال_ترانسبورت_جلب_بروتوكول": "serial_asyncio_fast.SerialTransport.get_protocol",
    "سيريال_اسينسيو_فاست_سيريال_ترانسبورت_جلب_يكسترا_معلومات": "serial_asyncio_fast.SerialTransport.get_extra_info",
    "سيريال_اسينسيو_فاست_سيريال_ترانسبورت_ريسوم_ريدينج": "serial_asyncio_fast.SerialTransport.resume_reading",
    "سيريال_اسينسيو_فاست_سيريال_ترانسبورت_ضبط_اكتب_بوفير_ليميتس": "serial_asyncio_fast.SerialTransport.set_write_buffer_limits",
    "سيريال_اسينسيو_فاست_سيريال_ترانسبورت_ضبط_بروتوكول": "serial_asyncio_fast.SerialTransport.set_protocol",
    "سيريال_اسينسيو_فاست_سيريال_ترانسبورت_فلوش": "serial_asyncio_fast.SerialTransport.flush",
    "سيريال_اسينسيو_فاست_سيريال_ترانسبورت_كان_اكتب_يوف": "serial_asyncio_fast.SerialTransport.can_write_eof",
    "سيريال_اسينسيو_فاست_سيريال_ترانسبورت_هل_كلوسينج": "serial_asyncio_fast.SerialTransport.is_closing",
    "سيريال_اسينسيو_فاست_كونيكتيون_فور_سيريال": "serial_asyncio_fast.connection_for_serial",
}

PYSERIAL_ASYNCIO_FAST_CONSTS = {
}

IMPORT_MODULES = ['serial_asyncio_fast']
IMPORT_CHECK = r"(?<![\w.])(?:serial_asyncio_fast)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYSERIAL_ASYNCIO_FAST_HELP = [
    "# pyserial_asyncio_fast - مكتبة serial_asyncio_fast للغة APL",
]

_PYSERIAL_ASYNCIO_FAST_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyserial_asyncio_fast_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYSERIAL_ASYNCIO_FAST_CONSTS:
        return PYSERIAL_ASYNCIO_FAST_CONSTS[word]
    if word in PYSERIAL_ASYNCIO_FAST_FUNCS:
        return PYSERIAL_ASYNCIO_FAST_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYSERIAL_ASYNCIO_FAST_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYSERIAL_ASYNCIO_FAST_TOKEN.sub(_pyserial_asyncio_fast_replace, text)
