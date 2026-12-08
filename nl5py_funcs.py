"""مولّد تلقائياً — مكتبة nl5py لـ APL.

مكتبة nl5py للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية nl5py، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

NL5PY_FUNCS = {
    "نل_5_بي_ستشيماتيك_تشيك": "nl5py.schematic.check",
    "نل_5_بي_ستشيماتيك_ستشيماتيك": "nl5py.schematic.Schematic",
    "نل_5_بي_ستشيماتيك_ستشيماتيك_أضف_اك_تراك": "nl5py.schematic.Schematic.add_ac_trace",
    "نل_5_بي_ستشيماتيك_ستشيماتيك_أضف_تراك": "nl5py.schematic.Schematic.add_trace",
    "نل_5_بي_ستشيماتيك_ستشيماتيك_أضف_جاما_تراك": "nl5py.schematic.Schematic.add_gamma_trace",
    "نل_5_بي_ستشيماتيك_ستشيماتيك_أضف_ز_تراك": "nl5py.schematic.Schematic.add_z_trace",
    "نل_5_بي_ستشيماتيك_ستشيماتيك_أضف_فسور_تراك": "nl5py.schematic.Schematic.add_vswr_trace",
    "نل_5_بي_ستشيماتيك_ستشيماتيك_أضف_لوب_تراك": "nl5py.schematic.Schematic.add_loop_trace",
    "نل_5_بي_ستشيماتيك_ستشيماتيك_احذف_تراك": "nl5py.schematic.Schematic.delete_trace",
    "نل_5_بي_ستشيماتيك_ستشيماتيك_امسح_تراسيس": "nl5py.schematic.Schematic.clear_traces",
    "نل_5_بي_ستشيماتيك_ستشيماتيك_جلب_آخر_بيانات": "nl5py.schematic.Schematic.get_last_data",
    "نل_5_بي_ستشيماتيك_ستشيماتيك_جلب_اك_بيانات": "nl5py.schematic.Schematic.get_ac_data",
    "نل_5_بي_ستشيماتيك_ستشيماتيك_جلب_اك_بيانات_عند": "nl5py.schematic.Schematic.get_ac_data_at",
    "نل_5_بي_ستشيماتيك_ستشيماتيك_جلب_اك_تراك_بيانات": "nl5py.schematic.Schematic.get_ac_trace_data",
    "نل_5_بي_ستشيماتيك_ستشيماتيك_جلب_اك_تراك_رقم": "nl5py.schematic.Schematic.get_ac_trace_number",
    "نل_5_بي_ستشيماتيك_ستشيماتيك_جلب_بيانات": "nl5py.schematic.Schematic.get_data",
    "نل_5_بي_ستشيماتيك_ستشيماتيك_جلب_بيانات_عند": "nl5py.schematic.Schematic.get_data_at",
    "نل_5_بي_ستشيماتيك_ستشيماتيك_جلب_تراك_بيانات": "nl5py.schematic.Schematic.get_trace_data",
    "نل_5_بي_ستشيماتيك_ستشيماتيك_جلب_تراك_رقم": "nl5py.schematic.Schematic.get_trace_number",
    "نل_5_بي_ستشيماتيك_ستشيماتيك_جلب_تراك_ناميس": "nl5py.schematic.Schematic.get_trace_names",
    "نل_5_بي_ستشيماتيك_ستشيماتيك_جلب_قيمة": "nl5py.schematic.Schematic.get_value",
    "نل_5_بي_ستشيماتيك_ستشيماتيك_جلب_نص": "nl5py.schematic.Schematic.get_text",
    "نل_5_بي_ستشيماتيك_ستشيماتيك_ديسابل_كومبونينت": "nl5py.schematic.Schematic.disable_component",
    "نل_5_بي_ستشيماتيك_ستشيماتيك_ديسابل_كومبونينتس": "nl5py.schematic.Schematic.disable_components",
    "نل_5_بي_ستشيماتيك_ستشيماتيك_ساف": "nl5py.schematic.Schematic.save",
    "نل_5_بي_ستشيماتيك_ستشيماتيك_سافيس": "nl5py.schematic.Schematic.saveas",
    "نل_5_بي_ستشيماتيك_ستشيماتيك_سيمولات_اك": "nl5py.schematic.Schematic.simulate_ac",
    "نل_5_بي_ستشيماتيك_ستشيماتيك_سيمولات_ترانسينت": "nl5py.schematic.Schematic.simulate_transient",
    "نل_5_بي_ستشيماتيك_ستشيماتيك_سيمولات_ينتيرفال": "nl5py.schematic.Schematic.simulate_interval",
    "نل_5_بي_ستشيماتيك_ستشيماتيك_ضبط_اك_ساورك": "nl5py.schematic.Schematic.set_ac_source",
    "نل_5_بي_ستشيماتيك_ستشيماتيك_ضبط_قيمة": "nl5py.schematic.Schematic.set_value",
    "نل_5_بي_ستشيماتيك_ستشيماتيك_ضبط_نص": "nl5py.schematic.Schematic.set_text",
    "نل_5_بي_ستشيماتيك_ستشيماتيك_كونتينوي_ترانسينت": "nl5py.schematic.Schematic.continue_transient",
    "نل_5_بي_ستشيماتيك_ستشيماتيك_كونتينوي_ينتيرفال": "nl5py.schematic.Schematic.continue_interval",
    "نل_5_بي_ستشيماتيك_ستشيماتيك_ينابل_كومبونينت": "nl5py.schematic.Schematic.enable_component",
    "نل_5_بي_ستشيماتيك_ستشيماتيك_ينابل_كومبونينتس": "nl5py.schematic.Schematic.enable_components",
    "نل_5_بي_نل_5_دل_جلب_ليبراري": "nl5py.nl5_dll.get_library",
    "نل_5_بي_نل_5_دل_كوماندس_NL5_أضف_IAC_تراك": "nl5py.nl5_dll.commands.NL5_AddIACTrace",
    "نل_5_بي_نل_5_دل_كوماندس_NL5_أضف_I_تراك": "nl5py.nl5_dll.commands.NL5_AddITrace",
    "نل_5_بي_نل_5_دل_كوماندس_NL5_أضف_P_تراك": "nl5py.nl5_dll.commands.NL5_AddPTrace",
    "نل_5_بي_نل_5_دل_كوماندس_NL5_أضف_VAC_تراك": "nl5py.nl5_dll.commands.NL5_AddVACTrace",
    "نل_5_بي_نل_5_دل_كوماندس_NL5_أضف_V_تراك": "nl5py.nl5_dll.commands.NL5_AddVTrace",
    "نل_5_بي_نل_5_دل_كوماندس_NL5_أضف_ZAC_تراك": "nl5py.nl5_dll.commands.NL5_AddZACTrace",
    "نل_5_بي_نل_5_دل_كوماندس_NL5_أضف_بيانات": "nl5py.nl5_dll.commands.NL5_AddData",
    "نل_5_بي_نل_5_دل_كوماندس_NL5_أضف_بيانات_تراك": "nl5py.nl5_dll.commands.NL5_AddDataTrace",
    "نل_5_بي_نل_5_دل_كوماندس_NL5_أضف_جاما_AC_تراك": "nl5py.nl5_dll.commands.NL5_AddGammaACTrace",
    "نل_5_بي_نل_5_دل_كوماندس_NL5_أضف_فار_تراك": "nl5py.nl5_dll.commands.NL5_AddVarTrace",
    "نل_5_بي_نل_5_دل_كوماندس_NL5_أضف_فسوراك_تراك": "nl5py.nl5_dll.commands.NL5_AddVSWRACTrace",
    "نل_5_بي_نل_5_دل_كوماندس_NL5_أضف_فونك_AC_تراك": "nl5py.nl5_dll.commands.NL5_AddFuncACTrace",
    "نل_5_بي_نل_5_دل_كوماندس_NL5_أضف_فونك_تراك": "nl5py.nl5_dll.commands.NL5_AddFuncTrace",
    "نل_5_بي_نل_5_دل_كوماندس_NL5_أضف_لوب_AC_تراك": "nl5py.nl5_dll.commands.NL5_AddLoopACTrace",
    "نل_5_بي_نل_5_دل_كوماندس_NL5_أغلق": "nl5py.nl5_dll.commands.NL5_Close",
    "نل_5_بي_نل_5_دل_كوماندس_NL5_احذف_بيانات": "nl5py.nl5_dll.commands.NL5_DeleteData",
    "نل_5_بي_نل_5_دل_كوماندس_NL5_احذف_تراك": "nl5py.nl5_dll.commands.NL5_DeleteTrace",
    "نل_5_بي_نل_5_دل_كوماندس_NL5_احذف_ولد_بيانات": "nl5py.nl5_dll.commands.NL5_DeleteOldData",
    "نل_5_بي_نل_5_دل_كوماندس_NL5_افتح": "nl5py.nl5_dll.commands.NL5_Open",
    "نل_5_بي_نل_5_دل_كوماندس_NL5_بدء": "nl5py.nl5_dll.commands.NL5_Start",
    "نل_5_بي_نل_5_دل_كوماندس_NL5_جلب_AC_بيانات_حجم": "nl5py.nl5_dll.commands.NL5_GetACDataSize",
    "نل_5_بي_نل_5_دل_كوماندس_NL5_جلب_AC_بيانات_عند": "nl5py.nl5_dll.commands.NL5_GetACDataAt",
    "نل_5_بي_نل_5_دل_كوماندس_NL5_جلب_AC_تراك": "nl5py.nl5_dll.commands.NL5_GetACTrace",
    "نل_5_بي_نل_5_دل_كوماندس_NL5_جلب_آخر_بيانات": "nl5py.nl5_dll.commands.NL5_GetLastData",
    "نل_5_بي_نل_5_دل_كوماندس_NL5_جلب_اوتبوت": "nl5py.nl5_dll.commands.NL5_GetOutput",
    "نل_5_بي_نل_5_دل_كوماندس_NL5_جلب_اوتبوت_قيمة": "nl5py.nl5_dll.commands.NL5_GetOutputValue",
    "نل_5_بي_نل_5_دل_كوماندس_NL5_جلب_اوتبوت_لوجيكال_قيمة": "nl5py.nl5_dll.commands.NL5_GetOutputLogicalValue",
    "نل_5_بي_نل_5_دل_كوماندس_NL5_جلب_بارام": "nl5py.nl5_dll.commands.NL5_GetParam",
    "نل_5_بي_نل_5_دل_كوماندس_NL5_جلب_بارام_قيمة": "nl5py.nl5_dll.commands.NL5_GetParamValue",
    "نل_5_بي_نل_5_دل_كوماندس_NL5_جلب_بارام_نص": "nl5py.nl5_dll.commands.NL5_GetParamText",
    "نل_5_بي_نل_5_دل_كوماندس_NL5_جلب_بيانات": "nl5py.nl5_dll.commands.NL5_GetData",
    "نل_5_بي_نل_5_دل_كوماندس_NL5_جلب_بيانات_حجم": "nl5py.nl5_dll.commands.NL5_GetDataSize",
    "نل_5_بي_نل_5_دل_كوماندس_NL5_جلب_بيانات_عند": "nl5py.nl5_dll.commands.NL5_GetDataAt",
    "نل_5_بي_نل_5_دل_كوماندس_NL5_جلب_تراسيس_حجم": "nl5py.nl5_dll.commands.NL5_GetTracesSize",
    "نل_5_بي_نل_5_دل_كوماندس_NL5_جلب_تراك": "nl5py.nl5_dll.commands.NL5_GetTrace",
    "نل_5_بي_نل_5_دل_كوماندس_NL5_جلب_تراك_اسم": "nl5py.nl5_dll.commands.NL5_GetTraceName",
    "نل_5_بي_نل_5_دل_كوماندس_NL5_جلب_تراك_عند": "nl5py.nl5_dll.commands.NL5_GetTraceAt",
    "نل_5_بي_نل_5_دل_كوماندس_NL5_جلب_خطأ": "nl5py.nl5_dll.commands.NL5_GetError",
    "نل_5_بي_نل_5_دل_كوماندس_NL5_جلب_سيمولاتيون_وقت": "nl5py.nl5_dll.commands.NL5_GetSimulationTime",
    "نل_5_بي_نل_5_دل_كوماندس_NL5_جلب_قيمة": "nl5py.nl5_dll.commands.NL5_GetValue",
    "نل_5_بي_نل_5_دل_كوماندس_NL5_جلب_ليسينس": "nl5py.nl5_dll.commands.NL5_GetLicense",
    "نل_5_بي_نل_5_دل_كوماندس_NL5_جلب_معلومات": "nl5py.nl5_dll.commands.NL5_GetInfo",
    "نل_5_بي_نل_5_دل_كوماندس_NL5_جلب_نص": "nl5py.nl5_dll.commands.NL5_GetText",
    "نل_5_بي_نل_5_دل_كوماندس_NL5_جلب_ينبوت": "nl5py.nl5_dll.commands.NL5_GetInput",
    "نل_5_بي_نل_5_دل_كوماندس_NL5_ديسابل_كمب": "nl5py.nl5_dll.commands.NL5_DisableCmp",
    "نل_5_بي_نل_5_دل_كوماندس_NL5_ساف": "nl5py.nl5_dll.commands.NL5_Save",
    "نل_5_بي_نل_5_دل_كوماندس_NL5_ساف_AC_بيانات": "nl5py.nl5_dll.commands.NL5_SaveACData",
    "نل_5_بي_نل_5_دل_كوماندس_NL5_ساف_IC": "nl5py.nl5_dll.commands.NL5_SaveIC",
    "نل_5_بي_نل_5_دل_كوماندس_NL5_ساف_اس": "nl5py.nl5_dll.commands.NL5_SaveAs",
    "نل_5_بي_نل_5_دل_كوماندس_NL5_ساف_بيانات": "nl5py.nl5_dll.commands.NL5_SaveData",
    "نل_5_بي_نل_5_دل_كوماندس_NL5_سيمولات": "nl5py.nl5_dll.commands.NL5_Simulate",
    "نل_5_بي_نل_5_دل_كوماندس_NL5_سيمولات_ستيب": "nl5py.nl5_dll.commands.NL5_SimulateStep",
    "نل_5_بي_نل_5_دل_كوماندس_NL5_سيمولات_ينتيرفال": "nl5py.nl5_dll.commands.NL5_SimulateInterval",
    "نل_5_بي_نل_5_دل_كوماندس_NL5_ضبط_AC": "nl5py.nl5_dll.commands.NL5_SetAC",
    "نل_5_بي_نل_5_دل_كوماندس_NL5_ضبط_AC_ساورك": "nl5py.nl5_dll.commands.NL5_SetACSource",
    "نل_5_بي_نل_5_دل_كوماندس_NL5_ضبط_بارام_قيمة": "nl5py.nl5_dll.commands.NL5_SetParamValue",
    "نل_5_بي_نل_5_دل_كوماندس_NL5_ضبط_بارام_نص": "nl5py.nl5_dll.commands.NL5_SetParamText",
    "نل_5_بي_نل_5_دل_كوماندس_NL5_ضبط_ستيب": "nl5py.nl5_dll.commands.NL5_SetStep",
    "نل_5_بي_نل_5_دل_كوماندس_NL5_ضبط_قيمة": "nl5py.nl5_dll.commands.NL5_SetValue",
    "نل_5_بي_نل_5_دل_كوماندس_NL5_ضبط_مهلة": "nl5py.nl5_dll.commands.NL5_SetTimeout",
    "نل_5_بي_نل_5_دل_كوماندس_NL5_ضبط_نص": "nl5py.nl5_dll.commands.NL5_SetText",
    "نل_5_بي_نل_5_دل_كوماندس_NL5_ضبط_ينبوت_قيمة": "nl5py.nl5_dll.commands.NL5_SetInputValue",
    "نل_5_بي_نل_5_دل_كوماندس_NL5_ضبط_ينبوت_لوجيكال_قيمة": "nl5py.nl5_dll.commands.NL5_SetInputLogicalValue",
    "نل_5_بي_نل_5_دل_كوماندس_NL5_كالك_AC": "nl5py.nl5_dll.commands.NL5_CalcAC",
    "نل_5_بي_نل_5_دل_كوماندس_NL5_ينابل_كمب": "nl5py.nl5_dll.commands.NL5_EnableCmp",
    "نل_5_بي_نل_5_دل_كوماندس_حمّل_ليسينس": "nl5py.nl5_dll.commands.load_license",
}

NL5PY_CONSTS = {
}

IMPORT_MODULES = ['nl5py', 'nl5py.nl5_dll', 'nl5py.nl5_dll.commands', 'nl5py.schematic']
IMPORT_CHECK = r"(?<![\w.])(?:nl5py)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

NL5PY_HELP = [
    "# nl5py - مكتبة nl5py للغة APL",
]

_NL5PY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _nl5py_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in NL5PY_CONSTS:
        return NL5PY_CONSTS[word]
    if word in NL5PY_FUNCS:
        return NL5PY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def NL5PY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _NL5PY_TOKEN.sub(_nl5py_replace, text)
