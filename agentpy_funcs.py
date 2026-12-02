"""مولّد تلقائياً — مكتبة agentpy لـ APL.

نمذجة قائمة على الوكلاء.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية agentpy، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AGENTPY_FUNCS = {
    "أجنت_باي_اجينت_اجينت": "agentpy.agent.Agent",
    "أجنت_باي_تولس_اتر_قاموس": "agentpy.tools.AttrDict",
    "أجنت_باي_تولس_اجينتبي_خطأ": "agentpy.tools.AgentpyError",
    "أجنت_باي_تولس_بارام_توبليس_إلى_ساليب": "agentpy.tools.param_tuples_to_salib",
    "أجنت_باي_تولس_قائمة_قاموس": "agentpy.tools.ListDict",
    "أجنت_باي_تولس_قائمة_قاموس_ألحق": "agentpy.tools.ListDict.append",
    "أجنت_باي_تولس_قائمة_قاموس_احذف": "agentpy.tools.ListDict.remove",
    "أجنت_باي_تولس_قائمة_قاموس_اسحب": "agentpy.tools.ListDict.pop",
    "أجنت_باي_تولس_قائمة_قاموس_ريبلاك": "agentpy.tools.ListDict.replace",
    "أجنت_باي_تولس_قائمة_قاموس_مدّد": "agentpy.tools.ListDict.extend",
    "أجنت_باي_تولس_ماك_قائمة": "agentpy.tools.make_list",
    "أجنت_باي_تولس_ماك_لاشيء": "agentpy.tools.make_none",
    "أجنت_باي_تولس_ماك_ماتريكس": "agentpy.tools.make_matrix",
    "أجنت_باي_تولس_معلومات_نص": "agentpy.tools.InfoStr",
    "أجنت_باي_جريد_جريد": "agentpy.grid.Grid",
    "أجنت_باي_جريد_جريد_أضف_اجينتس": "agentpy.grid.Grid.add_agents",
    "أجنت_باي_جريد_جريد_أضف_فيلد": "agentpy.grid.Grid.add_field",
    "أجنت_باي_جريد_جريد_ابلي": "agentpy.grid.Grid.apply",
    "أجنت_باي_جريد_جريد_اتر_جريد": "agentpy.grid.Grid.attr_grid",
    "أجنت_باي_جريد_جريد_احذف_اجينتس": "agentpy.grid.Grid.remove_agents",
    "أجنت_باي_جريد_جريد_تكرار": "agentpy.grid.GridIter",
    "أجنت_باي_جريد_جريد_ديل_فيلد": "agentpy.grid.Grid.del_field",
    "أجنت_باي_جريد_جريد_موف_إلى": "agentpy.grid.Grid.move_to",
    "أجنت_باي_جريد_جريد_موف_حسب": "agentpy.grid.Grid.move_by",
    "أجنت_باي_جريد_جريد_نيغبورس": "agentpy.grid.Grid.neighbors",
    "أجنت_باي_داتاديكت_بيانات_قاموس": "agentpy.datadict.DataDict",
    "أجنت_باي_داتاديكت_بيانات_قاموس_ارانج": "agentpy.datadict.DataDict.arrange",
    "أجنت_باي_داتاديكت_بيانات_قاموس_ارانج_ريبورتيرس": "agentpy.datadict.DataDict.arrange_reporters",
    "أجنت_باي_داتاديكت_بيانات_قاموس_ارانج_فاريابليس": "agentpy.datadict.DataDict.arrange_variables",
    "أجنت_باي_داتاديكت_بيانات_قاموس_حمّل": "agentpy.datadict.DataDict.load",
    "أجنت_باي_داتاديكت_بيانات_قاموس_ساف": "agentpy.datadict.DataDict.save",
    "أجنت_باي_داتاديكت_بيانات_قاموس_كالك_سوبول": "agentpy.datadict.DataDict.calc_sobol",
    "أجنت_باي_داتاديكت_نب_ينكودير": "agentpy.datadict.NpEncoder",
    "أجنت_باي_داتاديكت_نب_ينكودير_افتراضي": "agentpy.datadict.NpEncoder.default",
    "أجنت_باي_سباك_سباك": "agentpy.space.Space",
    "أجنت_باي_سباك_سباك_أضف_اجينتس": "agentpy.space.Space.add_agents",
    "أجنت_باي_سباك_سباك_احذف_اجينتس": "agentpy.space.Space.remove_agents",
    "أجنت_باي_سباك_سباك_سيليكت": "agentpy.space.Space.select",
    "أجنت_باي_سباك_سباك_موف_إلى": "agentpy.space.Space.move_to",
    "أجنت_باي_سباك_سباك_موف_حسب": "agentpy.space.Space.move_by",
    "أجنت_باي_سباك_سباك_نيغبورس": "agentpy.space.Space.neighbors",
    "أجنت_باي_سيكوينسيس_اتر_تكرار": "agentpy.sequences.AttrIter",
    "أجنت_باي_سيكوينسيس_اجينت_D_قائمة": "agentpy.sequences.AgentDList",
    "أجنت_باي_سيكوينسيس_اجينت_D_قائمة_بوفير": "agentpy.sequences.AgentDList.buffer",
    "أجنت_باي_سيكوينسيس_اجينت_D_قائمة_تكرار": "agentpy.sequences.AgentDListIter",
    "أجنت_باي_سيكوينسيس_اجينت_D_قائمة_تكرار_بوفير": "agentpy.sequences.AgentDListIter.buffer",
    "أجنت_باي_سيكوينسيس_اجينت_D_قائمة_تكرار_شوفل": "agentpy.sequences.AgentDListIter.shuffle",
    "أجنت_باي_سيكوينسيس_اجينت_D_قائمة_رتّب": "agentpy.sequences.AgentDList.sort",
    "أجنت_باي_سيكوينسيس_اجينت_D_قائمة_سيليكت": "agentpy.sequences.AgentDList.select",
    "أجنت_باي_سيكوينسيس_اجينت_D_قائمة_شوفل": "agentpy.sequences.AgentDList.shuffle",
    "أجنت_باي_سيكوينسيس_اجينت_D_قائمة_عشوائي": "agentpy.sequences.AgentDList.random",
    "أجنت_باي_سيكوينسيس_اجينت_تسلسل": "agentpy.sequences.AgentSequence",
    "أجنت_باي_سيكوينسيس_اجينت_تكرار": "agentpy.sequences.AgentIter",
    "أجنت_باي_سيكوينسيس_اجينت_تكرار_إلى_دليست": "agentpy.sequences.AgentIter.to_dlist",
    "أجنت_باي_سيكوينسيس_اجينت_تكرار_إلى_قائمة": "agentpy.sequences.AgentIter.to_list",
    "أجنت_باي_سيكوينسيس_اجينت_ضبط": "agentpy.sequences.AgentSet",
    "أجنت_باي_سيكوينسيس_اجينت_قائمة": "agentpy.sequences.AgentList",
    "أجنت_باي_سيكوينسيس_اجينت_قائمة_رتّب": "agentpy.sequences.AgentList.sort",
    "أجنت_باي_سيكوينسيس_اجينت_قائمة_سيليكت": "agentpy.sequences.AgentList.select",
    "أجنت_باي_سيكوينسيس_اجينت_قائمة_شوفل": "agentpy.sequences.AgentList.shuffle",
    "أجنت_باي_سيكوينسيس_اجينت_قائمة_عشوائي": "agentpy.sequences.AgentList.random",
    "أجنت_باي_عينة_صحيح_مدى": "agentpy.sample.IntRange",
    "أجنت_باي_عينة_عينة": "agentpy.sample.Sample",
    "أجنت_باي_عينة_قيم": "agentpy.sample.Values",
    "أجنت_باي_عينة_مدى": "agentpy.sample.Range",
    "أجنت_باي_فيسواليزاتيون_انيمات": "agentpy.visualization.animate",
    "أجنت_باي_فيسواليزاتيون_جريدبلوت": "agentpy.visualization.gridplot",
    "أجنت_باي_موديل_موديل": "agentpy.model.Model",
    "أجنت_باي_موديل_موديل_إنشاء_اوتبوت": "agentpy.model.Model.create_output",
    "أجنت_باي_موديل_موديل_إيقاف": "agentpy.model.Model.stop",
    "أجنت_باي_موديل_موديل_اس_فونكتيون": "agentpy.model.Model.as_function",
    "أجنت_باي_موديل_موديل_حدّث": "agentpy.model.Model.update",
    "أجنت_باي_موديل_موديل_ريبورت": "agentpy.model.Model.report",
    "أجنت_باي_موديل_موديل_ستيب": "agentpy.model.Model.step",
    "أجنت_باي_موديل_موديل_سيتوب": "agentpy.model.Model.setup",
    "أجنت_باي_موديل_موديل_سيم_ريسيت": "agentpy.model.Model.sim_reset",
    "أجنت_باي_موديل_موديل_سيم_ستيب": "agentpy.model.Model.sim_step",
    "أجنت_باي_موديل_موديل_سيم_سيتوب": "agentpy.model.Model.sim_setup",
    "أجنت_باي_موديل_موديل_شغّل": "agentpy.model.Model.run",
    "أجنت_باي_موديل_موديل_ضبط_باراميتيرس": "agentpy.model.Model.set_parameters",
    "أجنت_باي_موديل_موديل_نهاية": "agentpy.model.Model.end",
    "أجنت_باي_نيتورك_اجينت_نود": "agentpy.network.AgentNode",
    "أجنت_باي_نيتورك_نيتورك": "agentpy.network.Network",
    "أجنت_باي_نيتورك_نيتورك_أضف_اجينتس": "agentpy.network.Network.add_agents",
    "أجنت_باي_نيتورك_نيتورك_أضف_نود": "agentpy.network.Network.add_node",
    "أجنت_باي_نيتورك_نيتورك_احذف_اجينتس": "agentpy.network.Network.remove_agents",
    "أجنت_باي_نيتورك_نيتورك_احذف_نود": "agentpy.network.Network.remove_node",
    "أجنت_باي_نيتورك_نيتورك_موف_إلى": "agentpy.network.Network.move_to",
    "أجنت_باي_نيتورك_نيتورك_نيغبورس": "agentpy.network.Network.neighbors",
    "أجنت_باي_وبجيكتس_سباتيال_ينفيرونمينت": "agentpy.objects.SpatialEnvironment",
    "أجنت_باي_وبجيكتس_سباتيال_ينفيرونمينت_ريكورد_بوسيتيونس": "agentpy.objects.SpatialEnvironment.record_positions",
    "أجنت_باي_وبجيكتس_وبجيكت": "agentpy.objects.Object",
    "أجنت_باي_وبجيكتس_وبجيكت_ريكورد": "agentpy.objects.Object.record",
    "أجنت_باي_وبجيكتس_وبجيكت_سيتوب": "agentpy.objects.Object.setup",
    "أجنت_باي_يكسامبليس_جيني": "agentpy.examples.gini",
    "أجنت_باي_يكسامبليس_سيجريجاتيون_اجينت": "agentpy.examples.SegregationAgent",
    "أجنت_باي_يكسامبليس_سيجريجاتيون_اجينت_جد_جديد_هوم": "agentpy.examples.SegregationAgent.find_new_home",
    "أجنت_باي_يكسامبليس_سيجريجاتيون_اجينت_حدّث_هابينيس": "agentpy.examples.SegregationAgent.update_happiness",
    "أجنت_باي_يكسامبليس_سيجريجاتيون_اجينت_سيتوب": "agentpy.examples.SegregationAgent.setup",
    "أجنت_باي_يكسامبليس_سيجريجاتيون_موديل": "agentpy.examples.SegregationModel",
    "أجنت_باي_يكسامبليس_سيجريجاتيون_موديل_جلب_سيجريجاتيون": "agentpy.examples.SegregationModel.get_segregation",
    "أجنت_باي_يكسامبليس_سيجريجاتيون_موديل_حدّث": "agentpy.examples.SegregationModel.update",
    "أجنت_باي_يكسامبليس_سيجريجاتيون_موديل_ستيب": "agentpy.examples.SegregationModel.step",
    "أجنت_باي_يكسامبليس_سيجريجاتيون_موديل_سيتوب": "agentpy.examples.SegregationModel.setup",
    "أجنت_باي_يكسامبليس_سيجريجاتيون_موديل_نهاية": "agentpy.examples.SegregationModel.end",
    "أجنت_باي_يكسامبليس_ويلث_اجينت": "agentpy.examples.WealthAgent",
    "أجنت_باي_يكسامبليس_ويلث_اجينت_سيتوب": "agentpy.examples.WealthAgent.setup",
    "أجنت_باي_يكسامبليس_ويلث_اجينت_ويلث_ترانسفير": "agentpy.examples.WealthAgent.wealth_transfer",
    "أجنت_باي_يكسامبليس_ويلث_موديل": "agentpy.examples.WealthModel",
    "أجنت_باي_يكسامبليس_ويلث_موديل_حدّث": "agentpy.examples.WealthModel.update",
    "أجنت_باي_يكسامبليس_ويلث_موديل_ستيب": "agentpy.examples.WealthModel.step",
    "أجنت_باي_يكسامبليس_ويلث_موديل_سيتوب": "agentpy.examples.WealthModel.setup",
    "أجنت_باي_يكسامبليس_ويلث_موديل_نهاية": "agentpy.examples.WealthModel.end",
    "أجنت_باي_يكسبيريمينت_يكسبيريمينت": "agentpy.experiment.Experiment",
    "أجنت_باي_يكسبيريمينت_يكسبيريمينت_شغّل": "agentpy.experiment.Experiment.run",
    "أجنت_باي_يكسبيريمينت_يكسبيريمينت_نهاية": "agentpy.experiment.Experiment.end",
}

AGENTPY_CONSTS = {
}

IMPORT_MODULES = ['agentpy', 'agentpy.agent', 'agentpy.datadict', 'agentpy.examples', 'agentpy.experiment', 'agentpy.grid', 'agentpy.model', 'agentpy.network', 'agentpy.objects', 'agentpy.sample', 'agentpy.sequences', 'agentpy.space', 'agentpy.tools', 'agentpy.visualization']
IMPORT_CHECK = r"(?<![\w.])(?:agentpy)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AGENTPY_HELP = [
    "# agentpy - نمذجة قائمة على الوكلاء",
]

_AGENTPY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _agentpy_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AGENTPY_CONSTS:
        return AGENTPY_CONSTS[word]
    if word in AGENTPY_FUNCS:
        return AGENTPY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AGENTPY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AGENTPY_TOKEN.sub(_agentpy_replace, text)
