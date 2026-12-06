"""مولّد تلقائياً — مكتبة py_cid لـ APL.

مكتبة cid للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cid، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PY_CID_FUNCS = {
    "سيد_أساس_58_ب_58_ديكود": "cid.base58.b58decode",
    "سيد_أساس_58_ب_58_ديكود_تشيك": "cid.base58.b58decode_check",
    "سيد_أساس_58_ب_58_ديكود_صحيح": "cid.base58.b58decode_int",
    "سيد_أساس_58_ب_58_ينكود": "cid.base58.b58encode",
    "سيد_أساس_58_ب_58_ينكود_تشيك": "cid.base58.b58encode_check",
    "سيد_أساس_58_ب_58_ينكود_صحيح": "cid.base58.b58encode_int",
    "سيد_أساس_58_سكروب_ينبوت": "cid.base58.scrub_input",
    "سيد_بريفيكس_بريفيكس": "cid.prefix.Prefix",
    "سيد_بريفيكس_بريفيكس_إلى_بايتات": "cid.prefix.Prefix.to_bytes",
    "سيد_بريفيكس_بريفيكس_ف_0": "cid.prefix.Prefix.v0",
    "سيد_بريفيكس_بريفيكس_ف_1": "cid.prefix.Prefix.v1",
    "سيد_بريفيكس_بريفيكس_فروم_بايتات": "cid.prefix.Prefix.from_bytes",
    "سيد_بريفيكس_بريفيكس_مجموع": "cid.prefix.Prefix.sum",
    "سيد_بويلدير_V_0_بويلدير": "cid.builder.V0Builder",
    "سيد_بويلدير_V_0_بويلدير_جلب_كوديك": "cid.builder.V0Builder.get_codec",
    "سيد_بويلدير_V_0_بويلدير_مجموع": "cid.builder.V0Builder.sum",
    "سيد_بويلدير_V_0_بويلدير_ويث_كوديك": "cid.builder.V0Builder.with_codec",
    "سيد_بويلدير_V_1_بويلدير": "cid.builder.V1Builder",
    "سيد_بويلدير_V_1_بويلدير_جلب_كوديك": "cid.builder.V1Builder.get_codec",
    "سيد_بويلدير_V_1_بويلدير_مجموع": "cid.builder.V1Builder.sum",
    "سيد_بويلدير_V_1_بويلدير_ويث_كوديك": "cid.builder.V1Builder.with_codec",
    "سيد_بويلدير_بويلدير": "cid.builder.Builder",
    "سيد_بويلدير_بويلدير_جلب_كوديك": "cid.builder.Builder.get_codec",
    "سيد_بويلدير_بويلدير_مجموع": "cid.builder.Builder.sum",
    "سيد_بويلدير_بويلدير_ويث_كوديك": "cid.builder.Builder.with_codec",
    "سيد_سيد_CI_دف_0": "cid.cid.CIDv0",
    "سيد_سيد_CI_دف_0_إلى_ف_1": "cid.cid.CIDv0.to_v1",
    "سيد_سيد_CI_دف_0_ينكود": "cid.cid.CIDv0.encode",
    "سيد_سيد_CI_دف_1": "cid.cid.CIDv1",
    "سيد_سيد_CI_دف_1_إلى_ف_0": "cid.cid.CIDv1.to_v0",
    "سيد_سيد_CI_دف_1_ينكود": "cid.cid.CIDv1.encode",
    "سيد_سيد_أساس_CID": "cid.cid.BaseCID",
    "سيد_سيد_أساس_CID_إلى_بايتات": "cid.cid.BaseCID.to_bytes",
    "سيد_سيد_أساس_CID_إلى_جسون_قاموس": "cid.cid.BaseCID.to_json_dict",
    "سيد_سيد_أساس_CID_إلى_نص": "cid.cid.BaseCID.to_text",
    "سيد_سيد_أساس_CID_بريفيكس": "cid.cid.BaseCID.prefix",
    "سيد_سيد_أساس_CID_ديفينيد": "cid.cid.BaseCID.defined",
    "سيد_سيد_أساس_CID_فروم_جسون_قاموس": "cid.cid.BaseCID.from_json_dict",
    "سيد_سيد_أساس_CID_فروم_نص": "cid.cid.BaseCID.from_text",
    "سيد_سيد_أساس_CID_لوجابل": "cid.cid.BaseCID.loggable",
    "سيد_سيد_أساس_CID_مفتاح_نص": "cid.cid.BaseCID.key_string",
    "سيد_سيد_أساس_CID_ينكود": "cid.cid.BaseCID.encode",
    "سيد_سيد_بارس_يبفس_مسار": "cid.cid.parse_ipfs_path",
    "سيد_سيد_سيدجسون_ينكودير": "cid.cid.CIDJSONEncoder",
    "سيد_سيد_سيدجسون_ينكودير_افتراضي": "cid.cid.CIDJSONEncoder.default",
    "سيد_سيد_فروم_بايتات": "cid.cid.from_bytes",
    "سيد_سيد_فروم_بايتات_صارم": "cid.cid.from_bytes_strict",
    "سيد_سيد_فروم_ريدير": "cid.cid.from_reader",
    "سيد_سيد_فروم_نص": "cid.cid.from_string",
    "سيد_سيد_ماك_سيد": "cid.cid.make_cid",
    "سيد_سيد_موست_بارس": "cid.cid.must_parse",
    "سيد_سيد_هل_سيد": "cid.cid.is_cid",
    "سيد_سيد_يكستراكت_ينكودينج": "cid.cid.extract_encoding",
    "سيد_ضبط_CID_ضبط": "cid.set.CIDSet",
    "سيد_ضبط_CID_ضبط_أضف": "cid.set.CIDSet.add",
    "سيد_ضبط_CID_ضبط_احذف": "cid.set.CIDSet.remove",
    "سيد_ضبط_CID_ضبط_فور_يتش": "cid.set.CIDSet.for_each",
    "سيد_ضبط_CID_ضبط_فيسيت": "cid.set.CIDSet.visit",
    "سيد_ضبط_CID_ضبط_مفاتيح": "cid.set.CIDSet.keys",
    "سيد_ضبط_CID_ضبط_يملك": "cid.set.CIDSet.has",
}

PY_CID_CONSTS = {
    "سيد_أساس_58_XRP_الفابيت": "cid.base58.XRP_ALPHABET",
    "سيد_أساس_58_بيتكوين_الفابيت": "cid.base58.BITCOIN_ALPHABET",
    "سيد_أساس_58_ريبل_الفابيت": "cid.base58.RIPPLE_ALPHABET",
    "سيد_بريفيكس_TYPE_تشيكينج": "cid.prefix.TYPE_CHECKING",
    "سيد_بويلدير_TYPE_تشيكينج": "cid.builder.TYPE_CHECKING",
    "سيد_سيد_CI_دف_0_CODEC": "cid.cid.CIDv0.CODEC",
    "سيد_سيد_TYPE_تشيكينج": "cid.cid.TYPE_CHECKING",
    "سيد_ضبط_TYPE_تشيكينج": "cid.set.TYPE_CHECKING",
}

IMPORT_MODULES = ['cid', 'cid.base58', 'cid.builder', 'cid.cid', 'cid.prefix', 'cid.set']
IMPORT_CHECK = r"(?<![\w.])(?:cid)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PY_CID_HELP = [
    "# py_cid - مكتبة cid للغة APL",
]

_PY_CID_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _py_cid_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PY_CID_CONSTS:
        return PY_CID_CONSTS[word]
    if word in PY_CID_FUNCS:
        return PY_CID_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PY_CID_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PY_CID_TOKEN.sub(_py_cid_replace, text)
