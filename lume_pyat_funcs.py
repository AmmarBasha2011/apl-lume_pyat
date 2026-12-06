"""مولّد تلقائياً — مكتبة lume_pyat لـ APL.

مكتبة lume_pyat للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية lume_pyat، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LUME_PYAT_FUNCS = {
    "لوم_بيات_اكتيونس_بي_AT_اقرأ_فقط_سكالار_فاريابل": "lume_pyat.actions.PyATReadOnlyScalarVariable",
    "لوم_بيات_اكتيونس_بي_AT_لاتيك_سكالار_فاريابل": "lume_pyat.actions.PyATLatticeScalarVariable",
    "لوم_بيات_اكتيونس_بي_AT_لاتيك_سكالار_فاريابل_سنابشوت_تارجيتس": "lume_pyat.actions.PyATLatticeScalarVariable.snapshot_targets",
    "لوم_بيات_اكتيونس_بي_AT_وريتابل_سكالار_فاريابل": "lume_pyat.actions.PyATWritableScalarVariable",
    "لوم_بيات_اكتيونس_بي_AT_وريتابل_سكالار_فاريابل_سنابشوت_تارجيتس": "lume_pyat.actions.PyATWritableScalarVariable.snapshot_targets",
    "لوم_بيات_اكتيونس_يليمينت_بيندينج": "lume_pyat.actions.ElementBinding",
    "لوم_بيات_سولف_سولف_وربيت": "lume_pyat.solve.solve_orbit",
    "لوم_بيات_سولف_مونيتور_كسي": "lume_pyat.solve.monitor_xy",
    "لوم_بيات_سيمولاتور_بي_AT_سيمولاتور": "lume_pyat.simulator.PyATSimulator",
    "لوم_بيات_سيمولاتور_بي_AT_سيمولاتور_ريستور_سولوتيون": "lume_pyat.simulator.PyATSimulator.restore_solution",
    "لوم_بيات_سيمولاتور_بي_AT_سيمولاتور_سنابشوت_سولوتيون": "lume_pyat.simulator.PyATSimulator.snapshot_solution",
    "لوم_بيات_سيمولاتور_بي_AT_سيمولاتور_سولف": "lume_pyat.simulator.PyATSimulator.solve",
    "لوم_بيات_سيمولاتور_بي_AT_سيمولاتور_فريد_يليمينت_فهرس": "lume_pyat.simulator.PyATSimulator.unique_element_index",
    "لوم_بيات_سيمولاتور_بي_AT_سيمولاتور_يليمينت": "lume_pyat.simulator.PyATSimulator.element",
    "لوم_بيات_سيمولاتور_بي_AT_سيمولاتور_يليمينت_فهرس": "lume_pyat.simulator.PyATSimulator.element_index",
    "لوم_بيات_سيمولاتور_ريستور_يليمينت": "lume_pyat.simulator.restore_element",
    "لوم_بيات_سيمولاتور_سنابشوت_يليمينت": "lume_pyat.simulator.snapshot_element",
    "لوم_بيات_سيمولاتور_يليمينت_حالة": "lume_pyat.simulator.ElementState",
    "لوم_بيات_موديل_LUME_بي_AT_موديل": "lume_pyat.model.LUMEPyATModel",
    "لوم_بيات_موديل_LUME_بي_AT_موديل_ريجيستير_اكتيون_فاريابل": "lume_pyat.model.LUMEPyATModel.register_action_variable",
    "لوم_بيات_موديل_LUME_بي_AT_موديل_ريسيت": "lume_pyat.model.LUMEPyATModel.reset",
    "لوم_بيات_موديل_LUME_بي_AT_موديل_ونريجيستير_اكتيون_فاريابل": "lume_pyat.model.LUMEPyATModel.unregister_action_variable",
    "لوم_بيات_موديل_LUME_بي_AT_موديل_يليمينت_فهرس": "lume_pyat.model.LUMEPyATModel.element_index",
    "لوم_بيات_وتيلس_ابلي_ميساليجنمينت": "lume_pyat.utils.apply_misalignment",
    "لوم_بيات_يكسيبتيونس_امبيجواوس_يليمينت_خطأ": "lume_pyat.exceptions.AmbiguousElementError",
    "لوم_بيات_يكسيبتيونس_وربيت_سولف_خطأ": "lume_pyat.exceptions.OrbitSolveError",
    "لوم_بيات_يكسيبتيونس_ونكنون_يليمينت_خطأ": "lume_pyat.exceptions.UnknownElementError",
    "لوم_بيات_يكسيبتيونس_ونكنون_يليمينت_خطأ_فور_اسم": "lume_pyat.exceptions.UnknownElementError.for_name",
}

LUME_PYAT_CONSTS = {
    "لوم_بيات_TYPE_تشيكينج": "lume_pyat.TYPE_CHECKING",
    "لوم_بيات_موديل_TYPE_تشيكينج": "lume_pyat.model.TYPE_CHECKING",
}

IMPORT_MODULES = ['lume_pyat', 'lume_pyat.actions', 'lume_pyat.exceptions', 'lume_pyat.model', 'lume_pyat.simulator', 'lume_pyat.solve', 'lume_pyat.utils']
IMPORT_CHECK = r"(?<![\w.])(?:lume_pyat)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LUME_PYAT_HELP = [
    "# lume_pyat - مكتبة lume_pyat للغة APL",
]

_LUME_PYAT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _lume_pyat_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LUME_PYAT_CONSTS:
        return LUME_PYAT_CONSTS[word]
    if word in LUME_PYAT_FUNCS:
        return LUME_PYAT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LUME_PYAT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LUME_PYAT_TOKEN.sub(_lume_pyat_replace, text)
