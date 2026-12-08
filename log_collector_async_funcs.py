"""مولّد تلقائياً — مكتبة log_collector_async لـ APL.

مكتبة log_collector للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية log_collector، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LOG_COLLECTOR_ASYNC_FUNCS = {
    "سجل_كوليكتور_اسينك_كلينت_اسينك_سجل_كلينت": "log_collector.async_client.AsyncLogClient",
    "سجل_كوليكتور_اسينك_كلينت_اسينك_سجل_كلينت_أغلق": "log_collector.async_client.AsyncLogClient.close",
    "سجل_كوليكتور_اسينك_كلينت_اسينك_سجل_كلينت_امسح_ريكويست_كونتيكست": "log_collector.async_client.AsyncLogClient.clear_request_context",
    "سجل_كوليكتور_اسينك_كلينت_اسينك_سجل_كلينت_امسح_وسير_كونتيكست": "log_collector.async_client.AsyncLogClient.clear_user_context",
    "سجل_كوليكتور_اسينك_كلينت_اسينك_سجل_كلينت_بدء_تيمير": "log_collector.async_client.AsyncLogClient.start_timer",
    "سجل_كوليكتور_اسينك_كلينت_اسينك_سجل_كلينت_تراك": "log_collector.async_client.AsyncLogClient.trace",
    "سجل_كوليكتور_اسينك_كلينت_اسينك_سجل_كلينت_تيمير": "log_collector.async_client.AsyncLogClient.timer",
    "سجل_كوليكتور_اسينك_كلينت_اسينك_سجل_كلينت_جلب_ريكويست_كونتيكست": "log_collector.async_client.AsyncLogClient.get_request_context",
    "سجل_كوليكتور_اسينك_كلينت_اسينك_سجل_كلينت_جلب_وسير_كونتيكست": "log_collector.async_client.AsyncLogClient.get_user_context",
    "سجل_كوليكتور_اسينك_كلينت_اسينك_سجل_كلينت_خطأ": "log_collector.async_client.AsyncLogClient.error",
    "سجل_كوليكتور_اسينك_كلينت_اسينك_سجل_كلينت_خطأ_ويث_تراك": "log_collector.async_client.AsyncLogClient.error_with_trace",
    "سجل_كوليكتور_اسينك_كلينت_اسينك_سجل_كلينت_ديبوج": "log_collector.async_client.AsyncLogClient.debug",
    "سجل_كوليكتور_اسينك_كلينت_اسينك_سجل_كلينت_سجل": "log_collector.async_client.AsyncLogClient.log",
    "سجل_كوليكتور_اسينك_كلينت_اسينك_سجل_كلينت_ضبط_ريكويست_كونتيكست": "log_collector.async_client.AsyncLogClient.set_request_context",
    "سجل_كوليكتور_اسينك_كلينت_اسينك_سجل_كلينت_ضبط_وسير_كونتيكست": "log_collector.async_client.AsyncLogClient.set_user_context",
    "سجل_كوليكتور_اسينك_كلينت_اسينك_سجل_كلينت_فاتال": "log_collector.async_client.AsyncLogClient.fatal",
    "سجل_كوليكتور_اسينك_كلينت_اسينك_سجل_كلينت_فلوش": "log_collector.async_client.AsyncLogClient.flush",
    "سجل_كوليكتور_اسينك_كلينت_اسينك_سجل_كلينت_معلومات": "log_collector.async_client.AsyncLogClient.info",
    "سجل_كوليكتور_اسينك_كلينت_اسينك_سجل_كلينت_ميسور": "log_collector.async_client.AsyncLogClient.measure",
    "سجل_كوليكتور_اسينك_كلينت_اسينك_سجل_كلينت_نهاية_تيمير": "log_collector.async_client.AsyncLogClient.end_timer",
    "سجل_كوليكتور_اسينك_كلينت_اسينك_سجل_كلينت_وارن": "log_collector.async_client.AsyncLogClient.warn",
    "سجل_كوليكتور_اسينك_كلينت_اسينك_سجل_كلينت_وسير_كونتيكست": "log_collector.async_client.AsyncLogClient.user_context",
}

LOG_COLLECTOR_ASYNC_CONSTS = {
}

IMPORT_MODULES = ['log_collector', 'log_collector.async_client']
IMPORT_CHECK = r"(?<![\w.])(?:log_collector)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LOG_COLLECTOR_ASYNC_HELP = [
    "# log_collector_async - مكتبة log_collector للغة APL",
]

_LOG_COLLECTOR_ASYNC_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _log_collector_async_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LOG_COLLECTOR_ASYNC_CONSTS:
        return LOG_COLLECTOR_ASYNC_CONSTS[word]
    if word in LOG_COLLECTOR_ASYNC_FUNCS:
        return LOG_COLLECTOR_ASYNC_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LOG_COLLECTOR_ASYNC_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LOG_COLLECTOR_ASYNC_TOKEN.sub(_log_collector_async_replace, text)
