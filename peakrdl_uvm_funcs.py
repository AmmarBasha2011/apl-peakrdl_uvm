"""مولّد تلقائياً — مكتبة peakrdl_uvm لـ APL.

مكتبة peakrdl_uvm للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية peakrdl_uvm، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PEAKRDL_UVM_FUNCS = {
    "بيكردل_وفم_بر_يكسبورت_ليستينير_بر_يكسبورت_ليستينير": "peakrdl_uvm.pre_export_listener.PreExportListener",
    "بيكردل_وفم_بر_يكسبورت_ليستينير_بر_يكسبورت_ليستينير_يكسيت_ادرماب": "peakrdl_uvm.pre_export_listener.PreExportListener.exit_Addrmap",
    "بيكردل_وفم_بر_يكسبورت_ليستينير_بر_يكسبورت_ليستينير_يكسيت_جمّع": "peakrdl_uvm.pre_export_listener.PreExportListener.exit_group",
    "بيكردل_وفم_بر_يكسبورت_ليستينير_بر_يكسبورت_ليستينير_يكسيت_ريجفيل": "peakrdl_uvm.pre_export_listener.PreExportListener.exit_Regfile",
    "بيكردل_وفم_بر_يكسبورت_ليستينير_بر_يكسبورت_ليستينير_ينتير_ادرماب": "peakrdl_uvm.pre_export_listener.PreExportListener.enter_Addrmap",
    "بيكردل_وفم_بر_يكسبورت_ليستينير_بر_يكسبورت_ليستينير_ينتير_جمّع": "peakrdl_uvm.pre_export_listener.PreExportListener.enter_group",
    "بيكردل_وفم_بر_يكسبورت_ليستينير_بر_يكسبورت_ليستينير_ينتير_ريج": "peakrdl_uvm.pre_export_listener.PreExportListener.enter_Reg",
    "بيكردل_وفم_بر_يكسبورت_ليستينير_بر_يكسبورت_ليستينير_ينتير_ريجفيل": "peakrdl_uvm.pre_export_listener.PreExportListener.enter_Regfile",
    "بيكردل_وفم_بر_يكسبورت_ليستينير_بر_يكسبورت_ليستينير_ينتير_ميم": "peakrdl_uvm.pre_export_listener.PreExportListener.enter_Mem",
    "بيكردل_وفم_يكسبورتير_UVM_يكسبورتير": "peakrdl_uvm.exporter.UVMExporter",
    "بيكردل_وفم_يكسبورتير_UVM_يكسبورتير_يكسبورت": "peakrdl_uvm.exporter.UVMExporter.export",
}

PEAKRDL_UVM_CONSTS = {
}

IMPORT_MODULES = ['peakrdl_uvm', 'peakrdl_uvm.exporter', 'peakrdl_uvm.pre_export_listener']
IMPORT_CHECK = r"(?<![\w.])(?:peakrdl_uvm)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PEAKRDL_UVM_HELP = [
    "# peakrdl_uvm - مكتبة peakrdl_uvm للغة APL",
]

_PEAKRDL_UVM_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _peakrdl_uvm_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PEAKRDL_UVM_CONSTS:
        return PEAKRDL_UVM_CONSTS[word]
    if word in PEAKRDL_UVM_FUNCS:
        return PEAKRDL_UVM_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PEAKRDL_UVM_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PEAKRDL_UVM_TOKEN.sub(_peakrdl_uvm_replace, text)
