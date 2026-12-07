"""مولّد تلقائياً — مكتبة pyvrp لـ APL.

مكتبة pyvrp للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pyvrp، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYVRP_FUNCS = {
    "بيفرب_بروجريس_برينتير_بروجريس_برينتير": "pyvrp.ProgressPrinter.ProgressPrinter",
    "بيفرب_بروجريس_برينتير_بروجريس_برينتير_بدء": "pyvrp.ProgressPrinter.ProgressPrinter.start",
    "بيفرب_بروجريس_برينتير_بروجريس_برينتير_ريستارت": "pyvrp.ProgressPrinter.ProgressPrinter.restart",
    "بيفرب_بروجريس_برينتير_بروجريس_برينتير_نهاية": "pyvrp.ProgressPrinter.ProgressPrinter.end",
    "بيفرب_بروجريس_برينتير_بروجريس_برينتير_يتيراتيون": "pyvrp.ProgressPrinter.ProgressPrinter.iteration",
    "بيفرب_رينج_بوفير_رينج_بوفير": "pyvrp.RingBuffer.RingBuffer",
    "بيفرب_رينج_بوفير_رينج_بوفير_ألحق": "pyvrp.RingBuffer.RingBuffer.append",
    "بيفرب_رينج_بوفير_رينج_بوفير_اطّلع": "pyvrp.RingBuffer.RingBuffer.peek",
    "بيفرب_رينج_بوفير_رينج_بوفير_امسح": "pyvrp.RingBuffer.RingBuffer.clear",
    "بيفرب_رينج_بوفير_رينج_بوفير_سكيب": "pyvrp.RingBuffer.RingBuffer.skip",
    "بيفرب_سيرتش_نيغباورهود_كومبوت_نيغباورس": "pyvrp.search.neighbourhood.compute_neighbours",
    "بيفرب_كلي_اكتب_سولوتيون": "pyvrp.cli.write_solution",
    "بيفرب_كلي_بينتشمارك": "pyvrp.cli.benchmark",
    "بيفرب_كلي_جدولة": "pyvrp.cli.tabulate",
    "بيفرب_كلي_مين": "pyvrp.cli.main",
    "بيفرب_يكسيبتيونس_بينالتي_باوند_وارنينج": "pyvrp.exceptions.PenaltyBoundWarning",
    "بيفرب_يكسيبتيونس_سكالينج_وارنينج": "pyvrp.exceptions.ScalingWarning",
}

PYVRP_CONSTS = {
    "بيفرب_سيرتش_نيغباورهود_TYPE_تشيكينج": "pyvrp.search.neighbourhood.TYPE_CHECKING",
    "بيفرب_كونستانتس_MAX_SIZE": "pyvrp.constants.MAX_SIZE",
    "بيفرب_كونستانتس_MAX_VALUE": "pyvrp.constants.MAX_VALUE",
}

IMPORT_MODULES = ['pyvrp', 'pyvrp.IteratedLocalSearch', 'pyvrp.Model', 'pyvrp.PenaltyManager', 'pyvrp.ProgressPrinter', 'pyvrp.Result', 'pyvrp.RingBuffer', 'pyvrp.Statistics', 'pyvrp.cli', 'pyvrp.constants', 'pyvrp.exceptions', 'pyvrp.minimise_fleet', 'pyvrp.plotting.plot_coordinates', 'pyvrp.plotting.plot_demands', 'pyvrp.plotting.plot_instance', 'pyvrp.plotting.plot_objectives', 'pyvrp.plotting.plot_result', 'pyvrp.plotting.plot_route_schedule', 'pyvrp.plotting.plot_runtimes', 'pyvrp.plotting.plot_solution', 'pyvrp.plotting.plot_time_windows', 'pyvrp.read', 'pyvrp.search.LocalSearch', 'pyvrp.search.SearchMethod', 'pyvrp.search.neighbourhood', 'pyvrp.show_versions', 'pyvrp.solve', 'pyvrp.stop.FirstFeasible', 'pyvrp.stop.MaxIterations', 'pyvrp.stop.MaxRuntime', 'pyvrp.stop.MultipleCriteria', 'pyvrp.stop.NoImprovement', 'pyvrp.stop.StoppingCriterion']
IMPORT_CHECK = r"(?<![\w.])(?:pyvrp)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYVRP_HELP = [
    "# pyvrp - مكتبة pyvrp للغة APL",
]

_PYVRP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyvrp_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYVRP_CONSTS:
        return PYVRP_CONSTS[word]
    if word in PYVRP_FUNCS:
        return PYVRP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYVRP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYVRP_TOKEN.sub(_pyvrp_replace, text)
