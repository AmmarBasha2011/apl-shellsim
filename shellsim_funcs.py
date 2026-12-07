"""مولّد تلقائياً — مكتبة shellsim لـ APL.

مكتبة shellsim للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية shellsim، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SHELLSIM_FUNCS = {
    "شيلسيم_باكاج_باكاج": "shellsim.package.Package",
    "شيلسيم_باكاج_باكاج_إلى_بايتات": "shellsim.package.Package.to_bytes",
    "شيلسيم_باكاج_باكاج_بويلد_فروم_اضمم": "shellsim.package.Package.build_from_zip",
    "شيلسيم_باكاج_باكاج_بويلد_فروم_ديريكتوري": "shellsim.package.Package.build_from_directory",
    "شيلسيم_باكاج_باكاج_بويلد_فروم_كونتينير": "shellsim.package.Package.build_from_container",
    "شيلسيم_باكاج_باكاج_سبيك": "shellsim.package.PackageSpec",
    "شيلسيم_باكاج_باكاج_فروم_بايتات": "shellsim.package.Package.from_bytes",
    "شيلسيم_باكاج_باكاج_فروم_مسار": "shellsim.package.Package.from_path",
    "شيلسيم_باكاج_باكاج_فروم_ورل": "shellsim.package.Package.from_url",
    "شيلسيم_باكاج_باكاج_ينستانتيات": "shellsim.package.Package.instantiate",
    "شيلسيم_بيبي_باكاج_ينستال_خطأ": "shellsim.pypi.PackageInstallError",
    "شيلسيم_ديسبلي_هوست_ديسبلي_هوست": "shellsim.display_host.DisplayHost",
    "شيلسيم_ديسبلي_هوست_ديسبلي_هوست_إيقاف_ريكويستيد": "shellsim.display_host.DisplayHost.stop_requested",
    "شيلسيم_ديسبلي_هوست_ديسبلي_هوست_بوبليش": "shellsim.display_host.DisplayHost.publish",
    "شيلسيم_ديسبلي_هوست_ديسبلي_هوست_درين_مفاتيح": "shellsim.display_host.DisplayHost.drain_keys",
    "شيلسيم_ديسبلي_هوست_ديسبلي_هوست_مارك_ستوبيد": "shellsim.display_host.DisplayHost.mark_stopped",
    "شيلسيم_كبيثون_C_بيثون_رونتيم": "shellsim.cpython.CPythonRuntime",
    "شيلسيم_كبيثون_C_بيثون_رونتيم_شغّل": "shellsim.cpython.CPythonRuntime.run",
    "شيلسيم_كبيثون_C_بيثون_رونتيم_فروم_ريليس": "shellsim.cpython.CPythonRuntime.from_release",
    "شيلسيم_كبيثون_C_بيثون_رونتيم_فروم_كاتالوج": "shellsim.cpython.CPythonRuntime.from_catalog",
    "شيلسيم_كبيثون_C_بيثون_رونتيم_ماونت": "shellsim.cpython.CPythonRuntime.mount",
    "شيلسيم_كبيثون_C_بيثون_رونتيم_ينستال_بيبي": "shellsim.cpython.CPythonRuntime.install_pypi",
    "شيلسيم_كبيثون_C_بيثون_رونتيم_ينستال_قفل": "shellsim.cpython.CPythonRuntime.install_lock",
    "شيلسيم_كبيثون_C_بيثون_رونتيم_ينستال_وهيل": "shellsim.cpython.CPythonRuntime.install_wheel",
    "شيلسيم_ناتيف_باكاجيس_فيريفي_ريليس_كاتالوج": "shellsim.native_packages.verify_release_catalog",
}

SHELLSIM_CONSTS = {
    "شيلسيم_TYPE_تشيكينج": "shellsim.TYPE_CHECKING",
    "شيلسيم_افتراضي_PYPI_كاتالوج": "shellsim.DEFAULT_PYPI_CATALOG",
    "شيلسيم_كبيثون_TYPE_تشيكينج": "shellsim.cpython.TYPE_CHECKING",
    "شيلسيم_ناتيف_باكاجيس_TYPE_تشيكينج": "shellsim.native_packages.TYPE_CHECKING",
}

IMPORT_MODULES = ['shellsim', 'shellsim.cpython', 'shellsim.display_host', 'shellsim.native_packages', 'shellsim.package', 'shellsim.pypi']
IMPORT_CHECK = r"(?<![\w.])(?:shellsim)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SHELLSIM_HELP = [
    "# shellsim - مكتبة shellsim للغة APL",
]

_SHELLSIM_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _shellsim_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SHELLSIM_CONSTS:
        return SHELLSIM_CONSTS[word]
    if word in SHELLSIM_FUNCS:
        return SHELLSIM_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SHELLSIM_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SHELLSIM_TOKEN.sub(_shellsim_replace, text)
