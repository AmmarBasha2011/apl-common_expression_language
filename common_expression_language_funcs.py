"""مولّد تلقائياً — مكتبة common_expression_language لـ APL.

مكتبة cel للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cel، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

COMMON_EXPRESSION_LANGUAGE_FUNCS = {
    "سيل_ستدليب_آخر": "cel.stdlib.last",
    "سيل_ستدليب_آخر_فهرس_من": "cel.stdlib.last_index_of",
    "سيل_ستدليب_أدنى": "cel.stdlib.min_",
    "سيل_ستدليب_أساس_64_ديكود": "cel.stdlib.base64_decode",
    "سيل_ستدليب_أساس_64_ينكود": "cel.stdlib.base64_encode",
    "سيل_ستدليب_أضف_ستدليب_إلى_كونتيكست": "cel.stdlib.add_stdlib_to_context",
    "سيل_ستدليب_أقصى": "cel.stdlib.max_",
    "سيل_ستدليب_أول": "cel.stdlib.first",
    "سيل_ستدليب_اربط": "cel.stdlib.join",
    "سيل_ستدليب_اعكس": "cel.stdlib.reverse",
    "سيل_ستدليب_تريم": "cel.stdlib.trim",
    "سيل_ستدليب_حرف_عند": "cel.stdlib.char_at",
    "سيل_ستدليب_رتّب": "cel.stdlib.sort",
    "سيل_ستدليب_ريبلاك": "cel.stdlib.replace",
    "سيل_ستدليب_سطّح": "cel.stdlib.flatten",
    "سيل_ستدليب_سوبسترينج": "cel.stdlib.substring",
    "سيل_ستدليب_سيتس_يحتوي": "cel.stdlib.sets_contains",
    "سيل_ستدليب_سيتس_يكويفالينت": "cel.stdlib.sets_equivalent",
    "سيل_ستدليب_سيتس_ينتيرسيكتس": "cel.stdlib.sets_intersects",
    "سيل_ستدليب_شريحة": "cel.stdlib.slice_",
    "سيل_ستدليب_فهرس_من": "cel.stdlib.index_of",
    "سيل_ستدليب_قسّم": "cel.stdlib.split",
    "سيل_ستدليب_كوت": "cel.stdlib.quote",
    "سيل_ستدليب_لوير_اسي": "cel.stdlib.lower_ascii",
    "سيل_ستدليب_ليستس_مدى": "cel.stdlib.lists_range",
    "سيل_ستدليب_ماث_ابس": "cel.stdlib.math_abs",
    "سيل_ستدليب_ماث_بيت_اند": "cel.stdlib.math_bit_and",
    "سيل_ستدليب_ماث_بيت_شيفت_يسار": "cel.stdlib.math_bit_shift_left",
    "سيل_ستدليب_ماث_بيت_شيفت_يمين": "cel.stdlib.math_bit_shift_right",
    "سيل_ستدليب_ماث_بيت_كسور": "cel.stdlib.math_bit_xor",
    "سيل_ستدليب_ماث_بيت_نوت": "cel.stdlib.math_bit_not",
    "سيل_ستدليب_ماث_بيت_ور": "cel.stdlib.math_bit_or",
    "سيل_ستدليب_ماث_ترونك": "cel.stdlib.math_trunc",
    "سيل_ستدليب_ماث_جريتيست": "cel.stdlib.math_greatest",
    "سيل_ستدليب_ماث_راوند": "cel.stdlib.math_round",
    "سيل_ستدليب_ماث_سقرت": "cel.stdlib.math_sqrt",
    "سيل_ستدليب_ماث_سيجن": "cel.stdlib.math_sign",
    "سيل_ستدليب_ماث_سيل": "cel.stdlib.math_ceil",
    "سيل_ستدليب_ماث_فلور": "cel.stdlib.math_floor",
    "سيل_ستدليب_ماث_ليست": "cel.stdlib.math_least",
    "سيل_ستدليب_ماث_هل_فينيت": "cel.stdlib.math_is_finite",
    "سيل_ستدليب_ماث_هل_نان": "cel.stdlib.math_is_nan",
    "سيل_ستدليب_ماث_هل_ينف": "cel.stdlib.math_is_inf",
    "سيل_ستدليب_مجموع": "cel.stdlib.sum_",
    "سيل_ستدليب_مميز": "cel.stdlib.distinct",
    "سيل_ستدليب_منطقي": "cel.stdlib.bool_",
    "سيل_ستدليب_وبير_اسي": "cel.stdlib.upper_ascii",
    "سيل_ستدليب_يحتوي": "cel.stdlib.contains",
    "سيل_سيل_كومبيل": "cel.cel.compile",
    "سيل_سيل_يفالوات": "cel.cel.evaluate",
    "سيل_كلي_CEL_فورماتير": "cel.cli.CELFormatter",
    "سيل_كلي_CEL_فورماتير_جلب_ريتش_رينديرابل": "cel.cli.CELFormatter.get_rich_renderable",
    "سيل_كلي_CEL_فورماتير_ديسبلي": "cel.cli.CELFormatter.display",
    "سيل_كلي_CEL_فورماتير_فورمات_نتيجة": "cel.cli.CELFormatter.format_result",
    "سيل_كلي_CEL_ليكسير": "cel.cli.CELLexer",
    "سيل_كلي_CEL_يفالواتور": "cel.cli.CELEvaluator",
    "سيل_كلي_CEL_يفالواتور_جلب_كونتيكست_فارس": "cel.cli.CELEvaluator.get_context_vars",
    "سيل_كلي_CEL_يفالواتور_حدّث_كونتيكست": "cel.cli.CELEvaluator.update_context",
    "سيل_كلي_CEL_يفالواتور_يفالوات": "cel.cli.CELEvaluator.evaluate",
    "سيل_كلي_جلب_فيرسيون": "cel.cli.get_version",
    "سيل_كلي_حمّل_كونتيكست_فروم_ملف": "cel.cli.load_context_from_file",
    "سيل_كلي_فيرسيون_رد_نداء": "cel.cli.version_callback",
    "سيل_كلي_كلي_ينتري": "cel.cli.cli_entry",
    "سيل_كلي_مين": "cel.cli.main",
    "سيل_كلي_يفالوات_يكسبريسيونس_فروم_ملف": "cel.cli.evaluate_expressions_from_file",
    "سيل_كلي_ينتيراكتيف_سيلريبل": "cel.cli.InteractiveCELREPL",
    "سيل_كلي_ينتيراكتيف_سيلريبل_شغّل": "cel.cli.InteractiveCELREPL.run",
}

COMMON_EXPRESSION_LANGUAGE_CONSTS = {
}

IMPORT_MODULES = ['cel', 'cel.cel', 'cel.cli', 'cel.stdlib']
IMPORT_CHECK = r"(?<![\w.])(?:cel)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

COMMON_EXPRESSION_LANGUAGE_HELP = [
    "# common_expression_language - مكتبة cel للغة APL",
]

_COMMON_EXPRESSION_LANGUAGE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _common_expression_language_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in COMMON_EXPRESSION_LANGUAGE_CONSTS:
        return COMMON_EXPRESSION_LANGUAGE_CONSTS[word]
    if word in COMMON_EXPRESSION_LANGUAGE_FUNCS:
        return COMMON_EXPRESSION_LANGUAGE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def COMMON_EXPRESSION_LANGUAGE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _COMMON_EXPRESSION_LANGUAGE_TOKEN.sub(_common_expression_language_replace, text)
