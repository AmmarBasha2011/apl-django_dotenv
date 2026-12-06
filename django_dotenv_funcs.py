"""مولّد تلقائياً — مكتبة django_dotenv لـ APL.

مكتبة dotenv للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية dotenv، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DJANGO_DOTENV_FUNCS = {
    "دوتينف_بارسير_بارس_بيندينج": "dotenv.parser.parse_binding",
    "دوتينف_بارسير_بارس_تدفق": "dotenv.parser.parse_stream",
    "دوتينف_بارسير_بارس_قيمة": "dotenv.parser.parse_value",
    "دوتينف_بارسير_بارس_مفتاح": "dotenv.parser.parse_key",
    "دوتينف_بارسير_بارس_ونكوتيد_قيمة": "dotenv.parser.parse_unquoted_value",
    "دوتينف_بارسير_بوسيتيون": "dotenv.parser.Position",
    "دوتينف_بارسير_بوسيتيون_ادفانك": "dotenv.parser.Position.advance",
    "دوتينف_بارسير_بوسيتيون_بدء": "dotenv.parser.Position.start",
    "دوتينف_بارسير_بوسيتيون_ضبط": "dotenv.parser.Position.set",
    "دوتينف_بارسير_بيندينج": "dotenv.parser.Binding",
    "دوتينف_بارسير_خطأ": "dotenv.parser.Error",
    "دوتينف_بارسير_ديكود_يسكابيس": "dotenv.parser.decode_escapes",
    "دوتينف_بارسير_ريدير": "dotenv.parser.Reader",
    "دوتينف_بارسير_ريدير_اطّلع": "dotenv.parser.Reader.peek",
    "دوتينف_بارسير_ريدير_اقرأ": "dotenv.parser.Reader.read",
    "دوتينف_بارسير_ريدير_اقرأ_ريجيكس": "dotenv.parser.Reader.read_regex",
    "دوتينف_بارسير_ريدير_جلب_ماركيد": "dotenv.parser.Reader.get_marked",
    "دوتينف_بارسير_ريدير_ضبط_مارك": "dotenv.parser.Reader.set_mark",
    "دوتينف_بارسير_ريدير_يملك_التالي": "dotenv.parser.Reader.has_next",
    "دوتينف_بارسير_ماك_ريجيكس": "dotenv.parser.make_regex",
    "دوتينف_بارسير_وريجينال": "dotenv.parser.Original",
    "دوتينف_جلب_كلي_نص": "dotenv.get_cli_string",
    "دوتينف_حمّل_يبيثون_يكستينسيون": "dotenv.load_ipython_extension",
    "دوتينف_فاريابليس_اتوم": "dotenv.variables.Atom",
    "دوتينف_فاريابليس_اتوم_ريسولف": "dotenv.variables.Atom.resolve",
    "دوتينف_فاريابليس_بارس_فاريابليس": "dotenv.variables.parse_variables",
    "دوتينف_فاريابليس_فاريابل": "dotenv.variables.Variable",
    "دوتينف_فاريابليس_فاريابل_ريسولف": "dotenv.variables.Variable.resolve",
    "دوتينف_فاريابليس_ليتيرال": "dotenv.variables.Literal",
    "دوتينف_فاريابليس_ليتيرال_ريسولف": "dotenv.variables.Literal.resolve",
    "دوتينف_كلي_تدفق_ملف": "dotenv.cli.stream_file",
    "دوتينف_كلي_شغّل_كوماند": "dotenv.cli.run_command",
    "دوتينف_كلي_ينوميرات_ينف": "dotenv.cli.enumerate_env",
    "دوتينف_مين_جد_دوتينف": "dotenv.main.find_dotenv",
    "دوتينف_مين_جلب_مفتاح": "dotenv.main.get_key",
    "دوتينف_مين_حمّل_دوتينف": "dotenv.main.load_dotenv",
    "دوتينف_مين_دوت_ينف": "dotenv.main.DotEnv",
    "دوتينف_مين_دوت_ينف_بارس": "dotenv.main.DotEnv.parse",
    "دوتينف_مين_دوت_ينف_جلب": "dotenv.main.DotEnv.get",
    "دوتينف_مين_دوت_ينف_ضبط_اس_ينفيرونمينت_فاريابليس": "dotenv.main.DotEnv.set_as_environment_variables",
    "دوتينف_مين_دوت_ينف_قاموس": "dotenv.main.DotEnv.dict",
    "دوتينف_مين_دوتينف_قيم": "dotenv.main.dotenv_values",
    "دوتينف_مين_ريسولف_فاريابليس": "dotenv.main.resolve_variables",
    "دوتينف_مين_ريوريت": "dotenv.main.rewrite",
    "دوتينف_مين_ضبط_مفتاح": "dotenv.main.set_key",
    "دوتينف_مين_ونسيت_مفتاح": "dotenv.main.unset_key",
    "دوتينف_مين_ويث_وارن_فور_ينفاليد_أسطر": "dotenv.main.with_warn_for_invalid_lines",
}

DJANGO_DOTENV_CONSTS = {
}

IMPORT_MODULES = ['dotenv', 'dotenv.cli', 'dotenv.main', 'dotenv.parser', 'dotenv.variables']
IMPORT_CHECK = r"(?<![\w.])(?:dotenv)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DJANGO_DOTENV_HELP = [
    "# django_dotenv - مكتبة dotenv للغة APL",
]

_DJANGO_DOTENV_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _django_dotenv_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DJANGO_DOTENV_CONSTS:
        return DJANGO_DOTENV_CONSTS[word]
    if word in DJANGO_DOTENV_FUNCS:
        return DJANGO_DOTENV_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DJANGO_DOTENV_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DJANGO_DOTENV_TOKEN.sub(_django_dotenv_replace, text)
