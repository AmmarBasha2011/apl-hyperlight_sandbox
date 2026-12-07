"""مولّد تلقائياً — مكتبة hyperlight_sandbox لـ APL.

مكتبة hyperlight_sandbox للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية hyperlight_sandbox، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

HYPERLIGHT_SANDBOX_FUNCS = {
    "هيبيرليغت_ساندبوكس_ساندبوكس": "hyperlight_sandbox.Sandbox",
    "هيبيرليغت_ساندبوكس_ساندبوكس_الو_دومين": "hyperlight_sandbox.Sandbox.allow_domain",
    "هيبيرليغت_ساندبوكس_ساندبوكس_اوتبوت_مسار": "hyperlight_sandbox.Sandbox.output_path",
    "هيبيرليغت_ساندبوكس_ساندبوكس_جلب_اوتبوت_فيليس": "hyperlight_sandbox.Sandbox.get_output_files",
    "هيبيرليغت_ساندبوكس_ساندبوكس_ريجيستير_تول": "hyperlight_sandbox.Sandbox.register_tool",
    "هيبيرليغت_ساندبوكس_ساندبوكس_ريستور": "hyperlight_sandbox.Sandbox.restore",
    "هيبيرليغت_ساندبوكس_ساندبوكس_سنابشوت": "hyperlight_sandbox.Sandbox.snapshot",
    "هيبيرليغت_ساندبوكس_ساندبوكس_شغّل": "hyperlight_sandbox.Sandbox.run",
    "هيبيرليغت_ساندبوكس_ساندبوكس_ينتيروبت_هاندل": "hyperlight_sandbox.Sandbox.interrupt_handle",
    "هيبيرليغت_ساندبوكس_ساندبوكس_ينفيرونمينت": "hyperlight_sandbox.SandboxEnvironment",
    "هيبيرليغت_ساندبوكس_كود_يكسيكوتيون_تول": "hyperlight_sandbox.CodeExecutionTool",
    "هيبيرليغت_ساندبوكس_كود_يكسيكوتيون_تول_شغّل": "hyperlight_sandbox.CodeExecutionTool.run",
    "هيبيرليغت_ساندبوكس_يكسيكوتيون_نتيجة": "hyperlight_sandbox.ExecutionResult",
    "هيبيرليغت_ساندبوكس_ينتيروبت_هاندل": "hyperlight_sandbox.InterruptHandle",
    "هيبيرليغت_ساندبوكس_ينتيروبت_هاندل_كيل": "hyperlight_sandbox.InterruptHandle.kill",
}

HYPERLIGHT_SANDBOX_CONSTS = {
    "هيبيرليغت_ساندبوكس_افتراضي_مودول_REF": "hyperlight_sandbox.DEFAULT_MODULE_REF",
    "هيبيرليغت_ساندبوكس_ساندبوكس_MAX_CODE_SIZE": "hyperlight_sandbox.Sandbox.MAX_CODE_SIZE",
}

IMPORT_MODULES = ['hyperlight_sandbox']
IMPORT_CHECK = r"(?<![\w.])(?:hyperlight_sandbox)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

HYPERLIGHT_SANDBOX_HELP = [
    "# hyperlight_sandbox - مكتبة hyperlight_sandbox للغة APL",
]

_HYPERLIGHT_SANDBOX_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _hyperlight_sandbox_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in HYPERLIGHT_SANDBOX_CONSTS:
        return HYPERLIGHT_SANDBOX_CONSTS[word]
    if word in HYPERLIGHT_SANDBOX_FUNCS:
        return HYPERLIGHT_SANDBOX_FUNCS[word] + (open_paren or "")
    return match.group(0)


def HYPERLIGHT_SANDBOX_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _HYPERLIGHT_SANDBOX_TOKEN.sub(_hyperlight_sandbox_replace, text)
