"""مولّد تلقائياً — مكتبة fastapi_cache2 لـ APL.

مكتبة fastapi_cache للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية fastapi_cache، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FASTAPI_CACHE2_FUNCS = {
    "فاستابي_ذاكرة_مؤقتة_أنواع_باكيند": "fastapi_cache.types.Backend",
    "فاستابي_ذاكرة_مؤقتة_أنواع_باكيند_امسح": "fastapi_cache.types.Backend.clear",
    "فاستابي_ذاكرة_مؤقتة_أنواع_باكيند_جلب": "fastapi_cache.types.Backend.get",
    "فاستابي_ذاكرة_مؤقتة_أنواع_باكيند_جلب_ويث_مدة_حياة": "fastapi_cache.types.Backend.get_with_ttl",
    "فاستابي_ذاكرة_مؤقتة_أنواع_باكيند_ضبط": "fastapi_cache.types.Backend.set",
    "فاستابي_ذاكرة_مؤقتة_أنواع_مفتاح_بويلدير": "fastapi_cache.types.KeyBuilder",
    "فاستابي_ذاكرة_مؤقتة_باكيندس_دينامودب_دينامو_باكيند": "fastapi_cache.backends.dynamodb.DynamoBackend",
    "فاستابي_ذاكرة_مؤقتة_باكيندس_دينامودب_دينامو_باكيند_أغلق": "fastapi_cache.backends.dynamodb.DynamoBackend.close",
    "فاستابي_ذاكرة_مؤقتة_باكيندس_دينامودب_دينامو_باكيند_امسح": "fastapi_cache.backends.dynamodb.DynamoBackend.clear",
    "فاستابي_ذاكرة_مؤقتة_باكيندس_دينامودب_دينامو_باكيند_جلب": "fastapi_cache.backends.dynamodb.DynamoBackend.get",
    "فاستابي_ذاكرة_مؤقتة_باكيندس_دينامودب_دينامو_باكيند_جلب_ويث_مدة_حياة": "fastapi_cache.backends.dynamodb.DynamoBackend.get_with_ttl",
    "فاستابي_ذاكرة_مؤقتة_باكيندس_دينامودب_دينامو_باكيند_ضبط": "fastapi_cache.backends.dynamodb.DynamoBackend.set",
    "فاستابي_ذاكرة_مؤقتة_باكيندس_دينامودب_دينامو_باكيند_ينيت": "fastapi_cache.backends.dynamodb.DynamoBackend.init",
    "فاستابي_ذاكرة_مؤقتة_باكيندس_ريديس_ريديس_باكيند": "fastapi_cache.backends.redis.RedisBackend",
    "فاستابي_ذاكرة_مؤقتة_باكيندس_ريديس_ريديس_باكيند_امسح": "fastapi_cache.backends.redis.RedisBackend.clear",
    "فاستابي_ذاكرة_مؤقتة_باكيندس_ريديس_ريديس_باكيند_جلب": "fastapi_cache.backends.redis.RedisBackend.get",
    "فاستابي_ذاكرة_مؤقتة_باكيندس_ريديس_ريديس_باكيند_جلب_ويث_مدة_حياة": "fastapi_cache.backends.redis.RedisBackend.get_with_ttl",
    "فاستابي_ذاكرة_مؤقتة_باكيندس_ريديس_ريديس_باكيند_ضبط": "fastapi_cache.backends.redis.RedisBackend.set",
    "فاستابي_ذاكرة_مؤقتة_باكيندس_ينميموري_قيمة": "fastapi_cache.backends.inmemory.Value",
    "فاستابي_ذاكرة_مؤقتة_باكيندس_ينميموري_ين_ميموري_باكيند": "fastapi_cache.backends.inmemory.InMemoryBackend",
    "فاستابي_ذاكرة_مؤقتة_باكيندس_ينميموري_ين_ميموري_باكيند_امسح": "fastapi_cache.backends.inmemory.InMemoryBackend.clear",
    "فاستابي_ذاكرة_مؤقتة_باكيندس_ينميموري_ين_ميموري_باكيند_جلب": "fastapi_cache.backends.inmemory.InMemoryBackend.get",
    "فاستابي_ذاكرة_مؤقتة_باكيندس_ينميموري_ين_ميموري_باكيند_جلب_ويث_مدة_حياة": "fastapi_cache.backends.inmemory.InMemoryBackend.get_with_ttl",
    "فاستابي_ذاكرة_مؤقتة_باكيندس_ينميموري_ين_ميموري_باكيند_ضبط": "fastapi_cache.backends.inmemory.InMemoryBackend.set",
    "فاستابي_ذاكرة_مؤقتة_فاست_API_ذاكرة_مؤقتة": "fastapi_cache.FastAPICache",
    "فاستابي_ذاكرة_مؤقتة_فاست_API_ذاكرة_مؤقتة_امسح": "fastapi_cache.FastAPICache.clear",
    "فاستابي_ذاكرة_مؤقتة_فاست_API_ذاكرة_مؤقتة_جلب_انتهاء": "fastapi_cache.FastAPICache.get_expire",
    "فاستابي_ذاكرة_مؤقتة_فاست_API_ذاكرة_مؤقتة_جلب_باكيند": "fastapi_cache.FastAPICache.get_backend",
    "فاستابي_ذاكرة_مؤقتة_فاست_API_ذاكرة_مؤقتة_جلب_بريفيكس": "fastapi_cache.FastAPICache.get_prefix",
    "فاستابي_ذاكرة_مؤقتة_فاست_API_ذاكرة_مؤقتة_جلب_ذاكرة_مؤقتة_ستاتوس_هيدير": "fastapi_cache.FastAPICache.get_cache_status_header",
    "فاستابي_ذاكرة_مؤقتة_فاست_API_ذاكرة_مؤقتة_جلب_كودير": "fastapi_cache.FastAPICache.get_coder",
    "فاستابي_ذاكرة_مؤقتة_فاست_API_ذاكرة_مؤقتة_جلب_مفتاح_بويلدير": "fastapi_cache.FastAPICache.get_key_builder",
    "فاستابي_ذاكرة_مؤقتة_فاست_API_ذاكرة_مؤقتة_جلب_ينابل": "fastapi_cache.FastAPICache.get_enable",
    "فاستابي_ذاكرة_مؤقتة_فاست_API_ذاكرة_مؤقتة_ريسيت": "fastapi_cache.FastAPICache.reset",
    "فاستابي_ذاكرة_مؤقتة_فاست_API_ذاكرة_مؤقتة_ينيت": "fastapi_cache.FastAPICache.init",
    "فاستابي_ذاكرة_مؤقتة_كودير_بيكل_كودير": "fastapi_cache.coder.PickleCoder",
    "فاستابي_ذاكرة_مؤقتة_كودير_بيكل_كودير_ديكود": "fastapi_cache.coder.PickleCoder.decode",
    "فاستابي_ذاكرة_مؤقتة_كودير_بيكل_كودير_ديكود_اس_نوع": "fastapi_cache.coder.PickleCoder.decode_as_type",
    "فاستابي_ذاكرة_مؤقتة_كودير_بيكل_كودير_ينكود": "fastapi_cache.coder.PickleCoder.encode",
    "فاستابي_ذاكرة_مؤقتة_كودير_جسون_كودير": "fastapi_cache.coder.JsonCoder",
    "فاستابي_ذاكرة_مؤقتة_كودير_جسون_كودير_ديكود": "fastapi_cache.coder.JsonCoder.decode",
    "فاستابي_ذاكرة_مؤقتة_كودير_جسون_كودير_ينكود": "fastapi_cache.coder.JsonCoder.encode",
    "فاستابي_ذاكرة_مؤقتة_كودير_جسون_ينكودير": "fastapi_cache.coder.JsonEncoder",
    "فاستابي_ذاكرة_مؤقتة_كودير_جسون_ينكودير_افتراضي": "fastapi_cache.coder.JsonEncoder.default",
    "فاستابي_ذاكرة_مؤقتة_كودير_كودير": "fastapi_cache.coder.Coder",
    "فاستابي_ذاكرة_مؤقتة_كودير_كودير_ديكود": "fastapi_cache.coder.Coder.decode",
    "فاستابي_ذاكرة_مؤقتة_كودير_كودير_ديكود_اس_نوع": "fastapi_cache.coder.Coder.decode_as_type",
    "فاستابي_ذاكرة_مؤقتة_كودير_كودير_ينكود": "fastapi_cache.coder.Coder.encode",
    "فاستابي_ذاكرة_مؤقتة_كودير_موديل_فيلد": "fastapi_cache.coder.ModelField",
    "فاستابي_ذاكرة_مؤقتة_كودير_وبجيكت_هوك": "fastapi_cache.coder.object_hook",
    "فاستابي_ذاكرة_مؤقتة_مزخرف_ذاكرة_مؤقتة": "fastapi_cache.decorator.cache",
    "فاستابي_ذاكرة_مؤقتة_مفتاح_بويلدير_افتراضي_مفتاح_بويلدير": "fastapi_cache.key_builder.default_key_builder",
}

FASTAPI_CACHE2_CONSTS = {
    "فاستابي_ذاكرة_مؤقتة_باكيندس_دينامودب_TYPE_تشيكينج": "fastapi_cache.backends.dynamodb.TYPE_CHECKING",
    "فاستابي_ذاكرة_مؤقتة_مزخرف_HTTP_304_NOT_موديفيد": "fastapi_cache.decorator.HTTP_304_NOT_MODIFIED",
}

IMPORT_MODULES = ['fastapi_cache', 'fastapi_cache.backends.dynamodb', 'fastapi_cache.backends.inmemory', 'fastapi_cache.backends.redis', 'fastapi_cache.coder', 'fastapi_cache.decorator', 'fastapi_cache.key_builder', 'fastapi_cache.types']
IMPORT_CHECK = r"(?<![\w.])(?:fastapi_cache)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FASTAPI_CACHE2_HELP = [
    "# fastapi_cache2 - مكتبة fastapi_cache للغة APL",
]

_FASTAPI_CACHE2_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _fastapi_cache2_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FASTAPI_CACHE2_CONSTS:
        return FASTAPI_CACHE2_CONSTS[word]
    if word in FASTAPI_CACHE2_FUNCS:
        return FASTAPI_CACHE2_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FASTAPI_CACHE2_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FASTAPI_CACHE2_TOKEN.sub(_fastapi_cache2_replace, text)
