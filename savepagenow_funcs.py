"""مولّد تلقائياً — مكتبة savepagenow لـ APL.

مكتبة savepagenow للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية savepagenow، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SAVEPAGENOW_FUNCS = {
    "سافيباجينو_ابي_كابتور": "savepagenow.api.capture",
    "سافيباجينو_ابي_كابتور_ور_ذاكرة_مؤقتة": "savepagenow.api.capture_or_cache",
    "سافيباجينو_يكسيبتيونس_باد_جاتيوي": "savepagenow.exceptions.BadGateway",
    "سافيباجينو_يكسيبتيونس_بلوكيد_حسب_روبوتس": "savepagenow.exceptions.BlockedByRobots",
    "سافيباجينو_يكسيبتيونس_تو_كثير_ريكويستس": "savepagenow.exceptions.TooManyRequests",
    "سافيباجينو_يكسيبتيونس_فوربيدين": "savepagenow.exceptions.Forbidden",
    "سافيباجينو_يكسيبتيونس_مخزّن_باج": "savepagenow.exceptions.CachedPage",
    "سافيباجينو_يكسيبتيونس_وناوثوريزيد": "savepagenow.exceptions.Unauthorized",
    "سافيباجينو_يكسيبتيونس_ونكنون_خطأ": "savepagenow.exceptions.UnknownError",
    "سافيباجينو_يكسيبتيونس_ويباك_رونتيم_خطأ": "savepagenow.exceptions.WaybackRuntimeError",
}

SAVEPAGENOW_CONSTS = {
    "سافيباجينو_ابي_افتراضي_USER_AGENT": "savepagenow.api.DEFAULT_USER_AGENT",
}

IMPORT_MODULES = ['savepagenow', 'savepagenow.api', 'savepagenow.exceptions']
IMPORT_CHECK = r"(?<![\w.])(?:savepagenow)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SAVEPAGENOW_HELP = [
    "# savepagenow - مكتبة savepagenow للغة APL",
]

_SAVEPAGENOW_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _savepagenow_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SAVEPAGENOW_CONSTS:
        return SAVEPAGENOW_CONSTS[word]
    if word in SAVEPAGENOW_FUNCS:
        return SAVEPAGENOW_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SAVEPAGENOW_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SAVEPAGENOW_TOKEN.sub(_savepagenow_replace, text)
