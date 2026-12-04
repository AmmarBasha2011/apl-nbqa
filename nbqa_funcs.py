"""مولّد تلقائياً — مكتبة nbqa لـ APL.

مكتبة nbqa للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية nbqa، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

NBQA_FUNCS = {
    "نبقا_إعداد_إعداد_جلب_افتراضي_إعداد": "nbqa.config.config.get_default_config",
    "نبقا_إعداد_إعداد_كونفيجس": "nbqa.config.config.Configs",
    "نبقا_اوتبوت_بارسير_اوتبوت": "nbqa.output_parser.Output",
    "نبقا_اوتبوت_بارسير_طبّق_بيثون_سطر_إلى_نب_أسطر": "nbqa.output_parser.map_python_line_to_nb_lines",
    "نبقا_ريبلاك_ساورك_ديف": "nbqa.replace_source.diff",
    "نبقا_ريبلاك_ساورك_موتات": "nbqa.replace_source.mutate",
    "نبقا_ساف_كود_ساورك_بر_مين": "nbqa.save_code_source.pre_main",
    "نبقا_ساف_كود_ساورك_فهرس": "nbqa.save_code_source.Index",
    "نبقا_ساف_كود_ساورك_مين": "nbqa.save_code_source.main",
    "نبقا_ساف_ماركدون_ساورك_فهرس": "nbqa.save_markdown_source.Index",
    "نبقا_ساف_ماركدون_ساورك_مين": "nbqa.save_markdown_source.main",
    "نبقا_كمدلين_CLI_ارجس": "nbqa.cmdline.CLIArgs",
    "نبقا_كمدلين_CLI_ارجس_بارس_ارجس": "nbqa.cmdline.CLIArgs.parse_args",
    "نبقا_مسار_وتيلس_احذف_بريفيكس": "nbqa.path_utils.remove_prefix",
    "نبقا_مسار_وتيلس_احذف_سوفيكس": "nbqa.path_utils.remove_suffix",
    "نبقا_مسار_وتيلس_اقرأ_نوتيبوك": "nbqa.path_utils.read_notebook",
    "نبقا_مسار_وتيلس_جلب_ريلاتيف_اند_ابسولوت_باثس": "nbqa.path_utils.get_relative_and_absolute_paths",
    "نبقا_نوتيبوك_معلومات_نوتيبوك_معلومات": "nbqa.notebook_info.NotebookInfo",
    "نبقا_هاندل_ماجيكس_سيل_ماجيك_فيندير": "nbqa.handle_magics.CellMagicFinder",
    "نبقا_هاندل_ماجيكس_سيل_ماجيك_فيندير_فيسيت_استدعاء": "nbqa.handle_magics.CellMagicFinder.visit_Call",
    "نبقا_هاندل_ماجيكس_فيسيتور": "nbqa.handle_magics.Visitor",
    "نبقا_هاندل_ماجيكس_فيسيتور_فيسيت_اسيجن": "nbqa.handle_magics.Visitor.visit_Assign",
    "نبقا_هاندل_ماجيكس_فيسيتور_فيسيت_يكسبر": "nbqa.handle_magics.Visitor.visit_Expr",
    "نبقا_هاندل_ماجيكس_ماجيك_هاندلير": "nbqa.handle_magics.MagicHandler",
}

NBQA_CONSTS = {
    "نبقا_إعداد_إعداد_TYPE_تشيكينج": "nbqa.config.config.TYPE_CHECKING",
    "نبقا_ريبلاك_ساورك_BOLD": "nbqa.replace_source.BOLD",
    "نبقا_ريبلاك_ساورك_CODE_سيباراتور": "nbqa.replace_source.CODE_SEPARATOR",
    "نبقا_ريبلاك_ساورك_RESET": "nbqa.replace_source.RESET",
    "نبقا_ريبلاك_ساورك_ماركدون_سيباراتور": "nbqa.replace_source.MARKDOWN_SEPARATOR",
    "نبقا_ساف_كود_ساورك_CODE_سيباراتور": "nbqa.save_code_source.CODE_SEPARATOR",
    "نبقا_ساف_كود_ساورك_نيولين": "nbqa.save_code_source.NEWLINE",
    "نبقا_ساف_ماركدون_ساورك_ماركدون_سيباراتور": "nbqa.save_markdown_source.MARKDOWN_SEPARATOR",
    "نبقا_كمدلين_BOLD": "nbqa.cmdline.BOLD",
    "نبقا_كمدلين_DOCS_URL": "nbqa.cmdline.DOCS_URL",
    "نبقا_كمدلين_RESET": "nbqa.cmdline.RESET",
    "نبقا_كمدلين_USAGE_MSG": "nbqa.cmdline.USAGE_MSG",
    "نبقا_كمدلين_كونفيجوراتيون_URL": "nbqa.cmdline.CONFIGURATION_URL",
    "نبقا_نص_BOLD": "nbqa.text.BOLD",
    "نبقا_نص_GREEN": "nbqa.text.GREEN",
    "نبقا_نص_RED": "nbqa.text.RED",
    "نبقا_نص_RESET": "nbqa.text.RESET",
}

IMPORT_MODULES = ['nbqa', 'nbqa.cmdline', 'nbqa.config.config', 'nbqa.handle_magics', 'nbqa.notebook_info', 'nbqa.output_parser', 'nbqa.path_utils', 'nbqa.replace_source', 'nbqa.save_code_source', 'nbqa.save_markdown_source', 'nbqa.text']
IMPORT_CHECK = r"(?<![\w.])(?:nbqa)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

NBQA_HELP = [
    "# nbqa - مكتبة nbqa للغة APL",
]

_NBQA_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _nbqa_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in NBQA_CONSTS:
        return NBQA_CONSTS[word]
    if word in NBQA_FUNCS:
        return NBQA_FUNCS[word] + (open_paren or "")
    return match.group(0)


def NBQA_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _NBQA_TOKEN.sub(_nbqa_replace, text)
