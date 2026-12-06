# مكتبة py_cid للغة APL

مكتبة cid للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `cid`.

## التثبيت

```
عمار مكتبة تحميل py_cid
```

أو من داخل مشروعك:

```apl
استورد cid
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `cid`، فلازم تكون متسطبة:

```
pip install py-cid
```

## الكلمات اللي بتضيفها

**68 عنصراً عربياً** (الدوال: 60، الثوابت: 8).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سيد_أساس_58_ب_58_ديكود` | `cid.base58.b58decode` | دالة |
| `سيد_أساس_58_ب_58_ديكود_تشيك` | `cid.base58.b58decode_check` | دالة |
| `سيد_أساس_58_ب_58_ديكود_صحيح` | `cid.base58.b58decode_int` | دالة |
| `سيد_أساس_58_ب_58_ينكود` | `cid.base58.b58encode` | دالة |
| `سيد_أساس_58_ب_58_ينكود_تشيك` | `cid.base58.b58encode_check` | دالة |
| `سيد_أساس_58_ب_58_ينكود_صحيح` | `cid.base58.b58encode_int` | دالة |
| `سيد_أساس_58_سكروب_ينبوت` | `cid.base58.scrub_input` | دالة |
| `سيد_بريفيكس_بريفيكس` | `cid.prefix.Prefix` | دالة |
| `سيد_بريفيكس_بريفيكس_إلى_بايتات` | `cid.prefix.Prefix.to_bytes` | دالة |
| `سيد_بريفيكس_بريفيكس_ف_0` | `cid.prefix.Prefix.v0` | دالة |
| `سيد_بريفيكس_بريفيكس_ف_1` | `cid.prefix.Prefix.v1` | دالة |
| `سيد_بريفيكس_بريفيكس_فروم_بايتات` | `cid.prefix.Prefix.from_bytes` | دالة |
| `سيد_بريفيكس_بريفيكس_مجموع` | `cid.prefix.Prefix.sum` | دالة |
| `سيد_بويلدير_V_0_بويلدير` | `cid.builder.V0Builder` | دالة |
| `سيد_بويلدير_V_0_بويلدير_جلب_كوديك` | `cid.builder.V0Builder.get_codec` | دالة |
| `سيد_بويلدير_V_0_بويلدير_مجموع` | `cid.builder.V0Builder.sum` | دالة |
| `سيد_بويلدير_V_0_بويلدير_ويث_كوديك` | `cid.builder.V0Builder.with_codec` | دالة |
| `سيد_بويلدير_V_1_بويلدير` | `cid.builder.V1Builder` | دالة |
| `سيد_بويلدير_V_1_بويلدير_جلب_كوديك` | `cid.builder.V1Builder.get_codec` | دالة |
| `سيد_بويلدير_V_1_بويلدير_مجموع` | `cid.builder.V1Builder.sum` | دالة |
| `سيد_بويلدير_V_1_بويلدير_ويث_كوديك` | `cid.builder.V1Builder.with_codec` | دالة |
| `سيد_بويلدير_بويلدير` | `cid.builder.Builder` | دالة |
| `سيد_بويلدير_بويلدير_جلب_كوديك` | `cid.builder.Builder.get_codec` | دالة |
| `سيد_بويلدير_بويلدير_مجموع` | `cid.builder.Builder.sum` | دالة |
| `سيد_بويلدير_بويلدير_ويث_كوديك` | `cid.builder.Builder.with_codec` | دالة |
| `سيد_سيد_CI_دف_0` | `cid.cid.CIDv0` | دالة |
| `سيد_سيد_CI_دف_0_إلى_ف_1` | `cid.cid.CIDv0.to_v1` | دالة |
| `سيد_سيد_CI_دف_0_ينكود` | `cid.cid.CIDv0.encode` | دالة |
| `سيد_سيد_CI_دف_1` | `cid.cid.CIDv1` | دالة |
| `سيد_سيد_CI_دف_1_إلى_ف_0` | `cid.cid.CIDv1.to_v0` | دالة |
| `سيد_سيد_CI_دف_1_ينكود` | `cid.cid.CIDv1.encode` | دالة |
| `سيد_سيد_أساس_CID` | `cid.cid.BaseCID` | دالة |
| `سيد_سيد_أساس_CID_إلى_بايتات` | `cid.cid.BaseCID.to_bytes` | دالة |
| `سيد_سيد_أساس_CID_إلى_جسون_قاموس` | `cid.cid.BaseCID.to_json_dict` | دالة |
| `سيد_سيد_أساس_CID_إلى_نص` | `cid.cid.BaseCID.to_text` | دالة |
| `سيد_سيد_أساس_CID_بريفيكس` | `cid.cid.BaseCID.prefix` | دالة |
| `سيد_سيد_أساس_CID_ديفينيد` | `cid.cid.BaseCID.defined` | دالة |
| `سيد_سيد_أساس_CID_فروم_جسون_قاموس` | `cid.cid.BaseCID.from_json_dict` | دالة |
| `سيد_سيد_أساس_CID_فروم_نص` | `cid.cid.BaseCID.from_text` | دالة |
| `سيد_سيد_أساس_CID_لوجابل` | `cid.cid.BaseCID.loggable` | دالة |
| `سيد_سيد_أساس_CID_مفتاح_نص` | `cid.cid.BaseCID.key_string` | دالة |
| `سيد_سيد_أساس_CID_ينكود` | `cid.cid.BaseCID.encode` | دالة |
| `سيد_سيد_بارس_يبفس_مسار` | `cid.cid.parse_ipfs_path` | دالة |
| `سيد_سيد_سيدجسون_ينكودير` | `cid.cid.CIDJSONEncoder` | دالة |
| `سيد_سيد_سيدجسون_ينكودير_افتراضي` | `cid.cid.CIDJSONEncoder.default` | دالة |
| `سيد_سيد_فروم_بايتات` | `cid.cid.from_bytes` | دالة |
| `سيد_سيد_فروم_بايتات_صارم` | `cid.cid.from_bytes_strict` | دالة |
| `سيد_سيد_فروم_ريدير` | `cid.cid.from_reader` | دالة |
| `سيد_سيد_فروم_نص` | `cid.cid.from_string` | دالة |
| `سيد_سيد_ماك_سيد` | `cid.cid.make_cid` | دالة |
| `سيد_سيد_موست_بارس` | `cid.cid.must_parse` | دالة |
| `سيد_سيد_هل_سيد` | `cid.cid.is_cid` | دالة |
| `سيد_سيد_يكستراكت_ينكودينج` | `cid.cid.extract_encoding` | دالة |
| `سيد_ضبط_CID_ضبط` | `cid.set.CIDSet` | دالة |
| `سيد_ضبط_CID_ضبط_أضف` | `cid.set.CIDSet.add` | دالة |
| `سيد_ضبط_CID_ضبط_احذف` | `cid.set.CIDSet.remove` | دالة |
| `سيد_ضبط_CID_ضبط_فور_يتش` | `cid.set.CIDSet.for_each` | دالة |
| `سيد_ضبط_CID_ضبط_فيسيت` | `cid.set.CIDSet.visit` | دالة |
| `سيد_ضبط_CID_ضبط_مفاتيح` | `cid.set.CIDSet.keys` | دالة |
| `سيد_ضبط_CID_ضبط_يملك` | `cid.set.CIDSet.has` | دالة |
| `سيد_أساس_58_XRP_الفابيت` | `cid.base58.XRP_ALPHABET` | ثابت |
| `سيد_أساس_58_بيتكوين_الفابيت` | `cid.base58.BITCOIN_ALPHABET` | ثابت |
| `سيد_أساس_58_ريبل_الفابيت` | `cid.base58.RIPPLE_ALPHABET` | ثابت |
| `سيد_بريفيكس_TYPE_تشيكينج` | `cid.prefix.TYPE_CHECKING` | ثابت |
| `سيد_بويلدير_TYPE_تشيكينج` | `cid.builder.TYPE_CHECKING` | ثابت |
| `سيد_سيد_CI_دف_0_CODEC` | `cid.cid.CIDv0.CODEC` | ثابت |
| `سيد_سيد_TYPE_تشيكينج` | `cid.cid.TYPE_CHECKING` | ثابت |
| `سيد_ضبط_TYPE_تشيكينج` | `cid.set.TYPE_CHECKING` | ثابت |
