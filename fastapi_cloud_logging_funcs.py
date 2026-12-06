"""مولّد تلقائياً — مكتبة fastapi_cloud_logging لـ APL.

مكتبة fastapi_cloud_logging للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية fastapi_cloud_logging، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FASTAPI_CLOUD_LOGGING_FUNCS = {
    "فاستابي_كلاود_تسجيل_ريكويست_تسجيل_ميدليوار_ريكويست_تسجيل_ميدليوار": "fastapi_cloud_logging.request_logging_middleware.RequestLoggingMiddleware",
    "فاستابي_كلاود_تسجيل_ريكويست_تسجيل_ميدليوار_ريكويست_تسجيل_ميدليوار_ديسباتش": "fastapi_cloud_logging.request_logging_middleware.RequestLoggingMiddleware.dispatch",
    "فاستابي_كلاود_تسجيل_ريكويست_تسجيل_ميدليوار_ريكويست_تسجيل_ميدليوار_ضبط_ريكويست_كونتيكست": "fastapi_cloud_logging.request_logging_middleware.RequestLoggingMiddleware.set_request_context",
    "فاستابي_كلاود_تسجيل_ريكويست_تسجيل_ميدليوار_فاست_API_ريكويست_كونتيكست": "fastapi_cloud_logging.request_logging_middleware.FastAPIRequestContext",
    "فاستابي_كلاود_تسجيل_فاستابي_كلاود_تسجيل_هاندلير_فاست_API_تسجيل_صفّي": "fastapi_cloud_logging.fastapi_cloud_logging_handler.FastAPILoggingFilter",
    "فاستابي_كلاود_تسجيل_فاستابي_كلاود_تسجيل_هاندلير_فاست_API_تسجيل_صفّي_جلب_ريكويست_بيانات": "fastapi_cloud_logging.fastapi_cloud_logging_handler.FastAPILoggingFilter.get_request_data",
    "فاستابي_كلاود_تسجيل_فاستابي_كلاود_تسجيل_هاندلير_فاست_API_تسجيل_صفّي_صفّي": "fastapi_cloud_logging.fastapi_cloud_logging_handler.FastAPILoggingFilter.filter",
    "فاستابي_كلاود_تسجيل_فاستابي_كلاود_تسجيل_هاندلير_فاست_API_تسجيل_هاندلير": "fastapi_cloud_logging.fastapi_cloud_logging_handler.FastAPILoggingHandler",
    "فاستابي_كلاود_تسجيل_وتيلس_سيرياليز_جسون": "fastapi_cloud_logging.utils.serialize_json",
}

FASTAPI_CLOUD_LOGGING_CONSTS = {
    "فاستابي_كلاود_تسجيل_فاستابي_كلاود_تسجيل_هاندلير_افتراضي_لوجير_NAME": "fastapi_cloud_logging.fastapi_cloud_logging_handler.DEFAULT_LOGGER_NAME",
}

IMPORT_MODULES = ['fastapi_cloud_logging', 'fastapi_cloud_logging.fastapi_cloud_logging_handler', 'fastapi_cloud_logging.request_logging_middleware', 'fastapi_cloud_logging.utils']
IMPORT_CHECK = r"(?<![\w.])(?:fastapi_cloud_logging)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FASTAPI_CLOUD_LOGGING_HELP = [
    "# fastapi_cloud_logging - مكتبة fastapi_cloud_logging للغة APL",
]

_FASTAPI_CLOUD_LOGGING_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _fastapi_cloud_logging_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FASTAPI_CLOUD_LOGGING_CONSTS:
        return FASTAPI_CLOUD_LOGGING_CONSTS[word]
    if word in FASTAPI_CLOUD_LOGGING_FUNCS:
        return FASTAPI_CLOUD_LOGGING_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FASTAPI_CLOUD_LOGGING_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FASTAPI_CLOUD_LOGGING_TOKEN.sub(_fastapi_cloud_logging_replace, text)
