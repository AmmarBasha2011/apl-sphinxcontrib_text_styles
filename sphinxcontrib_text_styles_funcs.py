"""مولّد تلقائياً — مكتبة sphinxcontrib_text_styles لـ APL.

مكتبة sphinxcontrib_text_styles للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية sphinxcontrib_text_styles، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SPHINXCONTRIB_TEXT_STYLES_FUNCS = {
    "سفينكسكونتريب_نص_ستيليس_فورماتينج_أضف_باكاجيس": "sphinxcontrib_text_styles.formatting.add_packages",
    "سفينكسكونتريب_نص_ستيليس_فورماتينج_إنشاء_رول_مابينج": "sphinxcontrib_text_styles.formatting.create_role_mapping",
    "سفينكسكونتريب_نص_ستيليس_فورماتينج_إنشاء_كس": "sphinxcontrib_text_styles.formatting.create_css",
    "سفينكسكونتريب_نص_ستيليس_فورماتينج_بروسيس_فورماتينج_روليس": "sphinxcontrib_text_styles.formatting.process_formatting_roles",
    "سفينكسكونتريب_نص_ستيليس_فورماتينج_سيتوب": "sphinxcontrib_text_styles.formatting.setup",
    "سفينكسكونتريب_نص_ستيليس_فورماتينج_فورماتينج_رول": "sphinxcontrib_text_styles.formatting.FormattingRole",
    "سفينكسكونتريب_نص_ستيليس_فورماتينج_كوستوم_لا_تي_X_ترانسلاتور": "sphinxcontrib_text_styles.formatting.CustomLaTeXTranslator",
    "سفينكسكونتريب_نص_ستيليس_فورماتينج_كوستوم_لا_تي_X_ترانسلاتور_ديبارت_ينلين": "sphinxcontrib_text_styles.formatting.CustomLaTeXTranslator.depart_inline",
    "سفينكسكونتريب_نص_ستيليس_فورماتينج_كوستوم_لا_تي_X_ترانسلاتور_فيسيت_ينلين": "sphinxcontrib_text_styles.formatting.CustomLaTeXTranslator.visit_inline",
}

SPHINXCONTRIB_TEXT_STYLES_CONSTS = {
}

IMPORT_MODULES = ['sphinxcontrib_text_styles', 'sphinxcontrib_text_styles.formatting']
IMPORT_CHECK = r"(?<![\w.])(?:sphinxcontrib_text_styles)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SPHINXCONTRIB_TEXT_STYLES_HELP = [
    "# sphinxcontrib_text_styles - مكتبة sphinxcontrib_text_styles للغة APL",
]

_SPHINXCONTRIB_TEXT_STYLES_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _sphinxcontrib_text_styles_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SPHINXCONTRIB_TEXT_STYLES_CONSTS:
        return SPHINXCONTRIB_TEXT_STYLES_CONSTS[word]
    if word in SPHINXCONTRIB_TEXT_STYLES_FUNCS:
        return SPHINXCONTRIB_TEXT_STYLES_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SPHINXCONTRIB_TEXT_STYLES_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SPHINXCONTRIB_TEXT_STYLES_TOKEN.sub(_sphinxcontrib_text_styles_replace, text)
