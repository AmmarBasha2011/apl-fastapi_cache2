Last updated: 2026-12-04

# مكتبة fastapi_cache2 للغة APL

مكتبة fastapi_cache للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `fastapi_cache`.

## التثبيت

```
عمار مكتبة تحميل fastapi_cache2
```

أو من داخل مشروعك:

```apl
استورد fastapi_cache
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `fastapi_cache`، فلازم تكون متسطبة:

```
pip install fastapi-cache2
```

## الكلمات اللي بتضيفها

**54 عنصراً عربياً** (الدوال: 52، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فاستابي_ذاكرة_مؤقتة_أنواع_باكيند` | `fastapi_cache.types.Backend` | دالة |
| `فاستابي_ذاكرة_مؤقتة_أنواع_باكيند_امسح` | `fastapi_cache.types.Backend.clear` | دالة |
| `فاستابي_ذاكرة_مؤقتة_أنواع_باكيند_جلب` | `fastapi_cache.types.Backend.get` | دالة |
| `فاستابي_ذاكرة_مؤقتة_أنواع_باكيند_جلب_ويث_مدة_حياة` | `fastapi_cache.types.Backend.get_with_ttl` | دالة |
| `فاستابي_ذاكرة_مؤقتة_أنواع_باكيند_ضبط` | `fastapi_cache.types.Backend.set` | دالة |
| `فاستابي_ذاكرة_مؤقتة_أنواع_مفتاح_بويلدير` | `fastapi_cache.types.KeyBuilder` | دالة |
| `فاستابي_ذاكرة_مؤقتة_باكيندس_دينامودب_دينامو_باكيند` | `fastapi_cache.backends.dynamodb.DynamoBackend` | دالة |
| `فاستابي_ذاكرة_مؤقتة_باكيندس_دينامودب_دينامو_باكيند_أغلق` | `fastapi_cache.backends.dynamodb.DynamoBackend.close` | دالة |
| `فاستابي_ذاكرة_مؤقتة_باكيندس_دينامودب_دينامو_باكيند_امسح` | `fastapi_cache.backends.dynamodb.DynamoBackend.clear` | دالة |
| `فاستابي_ذاكرة_مؤقتة_باكيندس_دينامودب_دينامو_باكيند_جلب` | `fastapi_cache.backends.dynamodb.DynamoBackend.get` | دالة |
| `فاستابي_ذاكرة_مؤقتة_باكيندس_دينامودب_دينامو_باكيند_جلب_ويث_مدة_حياة` | `fastapi_cache.backends.dynamodb.DynamoBackend.get_with_ttl` | دالة |
| `فاستابي_ذاكرة_مؤقتة_باكيندس_دينامودب_دينامو_باكيند_ضبط` | `fastapi_cache.backends.dynamodb.DynamoBackend.set` | دالة |
| `فاستابي_ذاكرة_مؤقتة_باكيندس_دينامودب_دينامو_باكيند_ينيت` | `fastapi_cache.backends.dynamodb.DynamoBackend.init` | دالة |
| `فاستابي_ذاكرة_مؤقتة_باكيندس_ريديس_ريديس_باكيند` | `fastapi_cache.backends.redis.RedisBackend` | دالة |
| `فاستابي_ذاكرة_مؤقتة_باكيندس_ريديس_ريديس_باكيند_امسح` | `fastapi_cache.backends.redis.RedisBackend.clear` | دالة |
| `فاستابي_ذاكرة_مؤقتة_باكيندس_ريديس_ريديس_باكيند_جلب` | `fastapi_cache.backends.redis.RedisBackend.get` | دالة |
| `فاستابي_ذاكرة_مؤقتة_باكيندس_ريديس_ريديس_باكيند_جلب_ويث_مدة_حياة` | `fastapi_cache.backends.redis.RedisBackend.get_with_ttl` | دالة |
| `فاستابي_ذاكرة_مؤقتة_باكيندس_ريديس_ريديس_باكيند_ضبط` | `fastapi_cache.backends.redis.RedisBackend.set` | دالة |
| `فاستابي_ذاكرة_مؤقتة_باكيندس_ينميموري_قيمة` | `fastapi_cache.backends.inmemory.Value` | دالة |
| `فاستابي_ذاكرة_مؤقتة_باكيندس_ينميموري_ين_ميموري_باكيند` | `fastapi_cache.backends.inmemory.InMemoryBackend` | دالة |
| `فاستابي_ذاكرة_مؤقتة_باكيندس_ينميموري_ين_ميموري_باكيند_امسح` | `fastapi_cache.backends.inmemory.InMemoryBackend.clear` | دالة |
| `فاستابي_ذاكرة_مؤقتة_باكيندس_ينميموري_ين_ميموري_باكيند_جلب` | `fastapi_cache.backends.inmemory.InMemoryBackend.get` | دالة |
| `فاستابي_ذاكرة_مؤقتة_باكيندس_ينميموري_ين_ميموري_باكيند_جلب_ويث_مدة_حياة` | `fastapi_cache.backends.inmemory.InMemoryBackend.get_with_ttl` | دالة |
| `فاستابي_ذاكرة_مؤقتة_باكيندس_ينميموري_ين_ميموري_باكيند_ضبط` | `fastapi_cache.backends.inmemory.InMemoryBackend.set` | دالة |
| `فاستابي_ذاكرة_مؤقتة_فاست_API_ذاكرة_مؤقتة` | `fastapi_cache.FastAPICache` | دالة |
| `فاستابي_ذاكرة_مؤقتة_فاست_API_ذاكرة_مؤقتة_امسح` | `fastapi_cache.FastAPICache.clear` | دالة |
| `فاستابي_ذاكرة_مؤقتة_فاست_API_ذاكرة_مؤقتة_جلب_انتهاء` | `fastapi_cache.FastAPICache.get_expire` | دالة |
| `فاستابي_ذاكرة_مؤقتة_فاست_API_ذاكرة_مؤقتة_جلب_باكيند` | `fastapi_cache.FastAPICache.get_backend` | دالة |
| `فاستابي_ذاكرة_مؤقتة_فاست_API_ذاكرة_مؤقتة_جلب_بريفيكس` | `fastapi_cache.FastAPICache.get_prefix` | دالة |
| `فاستابي_ذاكرة_مؤقتة_فاست_API_ذاكرة_مؤقتة_جلب_ذاكرة_مؤقتة_ستاتوس_هيدير` | `fastapi_cache.FastAPICache.get_cache_status_header` | دالة |
| `فاستابي_ذاكرة_مؤقتة_فاست_API_ذاكرة_مؤقتة_جلب_كودير` | `fastapi_cache.FastAPICache.get_coder` | دالة |
| `فاستابي_ذاكرة_مؤقتة_فاست_API_ذاكرة_مؤقتة_جلب_مفتاح_بويلدير` | `fastapi_cache.FastAPICache.get_key_builder` | دالة |
| `فاستابي_ذاكرة_مؤقتة_فاست_API_ذاكرة_مؤقتة_جلب_ينابل` | `fastapi_cache.FastAPICache.get_enable` | دالة |
| `فاستابي_ذاكرة_مؤقتة_فاست_API_ذاكرة_مؤقتة_ريسيت` | `fastapi_cache.FastAPICache.reset` | دالة |
| `فاستابي_ذاكرة_مؤقتة_فاست_API_ذاكرة_مؤقتة_ينيت` | `fastapi_cache.FastAPICache.init` | دالة |
| `فاستابي_ذاكرة_مؤقتة_كودير_بيكل_كودير` | `fastapi_cache.coder.PickleCoder` | دالة |
| `فاستابي_ذاكرة_مؤقتة_كودير_بيكل_كودير_ديكود` | `fastapi_cache.coder.PickleCoder.decode` | دالة |
| `فاستابي_ذاكرة_مؤقتة_كودير_بيكل_كودير_ديكود_اس_نوع` | `fastapi_cache.coder.PickleCoder.decode_as_type` | دالة |
| `فاستابي_ذاكرة_مؤقتة_كودير_بيكل_كودير_ينكود` | `fastapi_cache.coder.PickleCoder.encode` | دالة |
| `فاستابي_ذاكرة_مؤقتة_كودير_جسون_كودير` | `fastapi_cache.coder.JsonCoder` | دالة |
| `فاستابي_ذاكرة_مؤقتة_كودير_جسون_كودير_ديكود` | `fastapi_cache.coder.JsonCoder.decode` | دالة |
| `فاستابي_ذاكرة_مؤقتة_كودير_جسون_كودير_ينكود` | `fastapi_cache.coder.JsonCoder.encode` | دالة |
| `فاستابي_ذاكرة_مؤقتة_كودير_جسون_ينكودير` | `fastapi_cache.coder.JsonEncoder` | دالة |
| `فاستابي_ذاكرة_مؤقتة_كودير_جسون_ينكودير_افتراضي` | `fastapi_cache.coder.JsonEncoder.default` | دالة |
| `فاستابي_ذاكرة_مؤقتة_كودير_كودير` | `fastapi_cache.coder.Coder` | دالة |
| `فاستابي_ذاكرة_مؤقتة_كودير_كودير_ديكود` | `fastapi_cache.coder.Coder.decode` | دالة |
| `فاستابي_ذاكرة_مؤقتة_كودير_كودير_ديكود_اس_نوع` | `fastapi_cache.coder.Coder.decode_as_type` | دالة |
| `فاستابي_ذاكرة_مؤقتة_كودير_كودير_ينكود` | `fastapi_cache.coder.Coder.encode` | دالة |
| `فاستابي_ذاكرة_مؤقتة_كودير_موديل_فيلد` | `fastapi_cache.coder.ModelField` | دالة |
| `فاستابي_ذاكرة_مؤقتة_كودير_وبجيكت_هوك` | `fastapi_cache.coder.object_hook` | دالة |
| `فاستابي_ذاكرة_مؤقتة_مزخرف_ذاكرة_مؤقتة` | `fastapi_cache.decorator.cache` | دالة |
| `فاستابي_ذاكرة_مؤقتة_مفتاح_بويلدير_افتراضي_مفتاح_بويلدير` | `fastapi_cache.key_builder.default_key_builder` | دالة |
| `فاستابي_ذاكرة_مؤقتة_باكيندس_دينامودب_TYPE_تشيكينج` | `fastapi_cache.backends.dynamodb.TYPE_CHECKING` | ثابت |
| `فاستابي_ذاكرة_مؤقتة_مزخرف_HTTP_304_NOT_موديفيد` | `fastapi_cache.decorator.HTTP_304_NOT_MODIFIED` | ثابت |
