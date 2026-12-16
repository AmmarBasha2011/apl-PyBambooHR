"""مولّد تلقائياً — مكتبة PyBambooHR لـ APL.

مكتبة PyBambooHR للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية PyBambooHR، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYBAMBOOHR_FUNCS = {
    "بي_بامبو_HR_بي_بامبو_HR_بي_بامبو_HR": "PyBambooHR.PyBambooHR.PyBambooHR",
    "بي_بامبو_HR_بي_بامبو_HR_بي_بامبو_HR_أضف_رو": "PyBambooHR.PyBambooHR.PyBambooHR.add_row",
    "بي_بامبو_HR_بي_بامبو_HR_بي_بامبو_HR_أضف_يمبلوي": "PyBambooHR.PyBambooHR.PyBambooHR.add_employee",
    "بي_بامبو_HR_بي_بامبو_HR_بي_بامبو_HR_جلب_تابولار_بيانات": "PyBambooHR.PyBambooHR.PyBambooHR.get_tabular_data",
    "بي_بامبو_HR_بي_بامبو_HR_بي_بامبو_HR_جلب_كل_يمبلويس": "PyBambooHR.PyBambooHR.PyBambooHR.get_all_employees",
    "بي_بامبو_HR_بي_بامبو_HR_بي_بامبو_HR_جلب_ميتا_تابليس": "PyBambooHR.PyBambooHR.PyBambooHR.get_meta_tables",
    "بي_بامبو_HR_بي_بامبو_HR_بي_بامبو_HR_جلب_ميتا_فيلدس": "PyBambooHR.PyBambooHR.PyBambooHR.get_meta_fields",
    "بي_بامبو_HR_بي_بامبو_HR_بي_بامبو_HR_جلب_ميتا_ليستس": "PyBambooHR.PyBambooHR.PyBambooHR.get_meta_lists",
    "بي_بامبو_HR_بي_بامبو_HR_بي_بامبو_HR_جلب_ميتا_وسيرس": "PyBambooHR.PyBambooHR.PyBambooHR.get_meta_users",
    "بي_بامبو_HR_بي_بامبو_HR_بي_بامبو_HR_جلب_وقت_وف_ريكويستس": "PyBambooHR.PyBambooHR.PyBambooHR.get_time_off_requests",
    "بي_بامبو_HR_بي_بامبو_HR_بي_بامبو_HR_جلب_وهوس_اوت": "PyBambooHR.PyBambooHR.PyBambooHR.get_whos_out",
    "بي_بامبو_HR_بي_بامبو_HR_بي_بامبو_HR_جلب_يمبلوي": "PyBambooHR.PyBambooHR.PyBambooHR.get_employee",
    "بي_بامبو_HR_بي_بامبو_HR_بي_بامبو_HR_جلب_يمبلوي_تشانجيد_تابل": "PyBambooHR.PyBambooHR.PyBambooHR.get_employee_changed_table",
    "بي_بامبو_HR_بي_بامبو_HR_بي_بامبو_HR_جلب_يمبلوي_تشانجيس": "PyBambooHR.PyBambooHR.PyBambooHR.get_employee_changes",
    "بي_بامبو_HR_بي_بامبو_HR_بي_بامبو_HR_جلب_يمبلوي_ديريكتوري": "PyBambooHR.PyBambooHR.PyBambooHR.get_employee_directory",
    "بي_بامبو_HR_بي_بامبو_HR_بي_بامبو_HR_جلب_يمبلوي_فوتو": "PyBambooHR.PyBambooHR.PyBambooHR.get_employee_photo",
    "بي_بامبو_HR_بي_بامبو_HR_بي_بامبو_HR_جلب_يمبلوي_فيليس": "PyBambooHR.PyBambooHR.PyBambooHR.get_employee_files",
    "بي_بامبو_HR_بي_بامبو_HR_بي_بامبو_HR_حدّث_رو": "PyBambooHR.PyBambooHR.PyBambooHR.update_row",
    "بي_بامبو_HR_بي_بامبو_HR_بي_بامبو_HR_حدّث_يمبلوي": "PyBambooHR.PyBambooHR.PyBambooHR.update_employee",
    "بي_بامبو_HR_بي_بامبو_HR_بي_بامبو_HR_ريكويست_كوستوم_ريبورت": "PyBambooHR.PyBambooHR.PyBambooHR.request_custom_report",
    "بي_بامبو_HR_بي_بامبو_HR_بي_بامبو_HR_ريكويست_كومباني_ريبورت": "PyBambooHR.PyBambooHR.PyBambooHR.request_company_report",
    "بي_بامبو_HR_بي_بامبو_HR_بي_بامبو_HR_وبلود_يمبلوي_ملف": "PyBambooHR.PyBambooHR.PyBambooHR.upload_employee_file",
    "بي_بامبو_HR_وتيلس_ترانسفورم_تابل_بيانات": "PyBambooHR.utils.transform_table_data",
    "بي_بامبو_HR_وتيلس_ترانسفورم_تابولار_بيانات": "PyBambooHR.utils.transform_tabular_data",
    "بي_بامبو_HR_وتيلس_ترانسفورم_تشانج_قائمة": "PyBambooHR.utils.transform_change_list",
    "بي_بامبو_HR_وتيلس_ترانسفورم_وقت_وف": "PyBambooHR.utils.transform_time_off",
    "بي_بامبو_HR_وتيلس_ترانسفورم_وهوس_اوت": "PyBambooHR.utils.transform_whos_out",
    "بي_بامبو_HR_وتيلس_تشانج_مفاتيح": "PyBambooHR.utils.change_keys",
    "بي_بامبو_HR_وتيلس_ريسولف_تاريخ_ارجومينت": "PyBambooHR.utils.resolve_date_argument",
    "بي_بامبو_HR_وتيلس_كاميلكاس_إلى_ونديرسكور": "PyBambooHR.utils.camelcase_to_underscore",
    "بي_بامبو_HR_وتيلس_كاميلكاس_مفاتيح": "PyBambooHR.utils.camelcase_keys",
    "بي_بامبو_HR_وتيلس_ماك_فيلد_كسمل": "PyBambooHR.utils.make_field_xml",
    "بي_بامبو_HR_وتيلس_ونديرسكور_إلى_كاميلكاس": "PyBambooHR.utils.underscore_to_camelcase",
    "بي_بامبو_HR_وتيلس_ونديرسكور_مفاتيح": "PyBambooHR.utils.underscore_keys",
    "بي_بامبو_HR_وتيلس_يسكاب": "PyBambooHR.utils.escape",
}

PYBAMBOOHR_CONSTS = {
}

IMPORT_MODULES = ['PyBambooHR', 'PyBambooHR.PyBambooHR', 'PyBambooHR.utils']
IMPORT_CHECK = r"(?<![\w.])(?:PyBambooHR)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYBAMBOOHR_HELP = [
    "# PyBambooHR - مكتبة PyBambooHR للغة APL",
]

_PYBAMBOOHR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _PyBambooHR_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYBAMBOOHR_CONSTS:
        return PYBAMBOOHR_CONSTS[word]
    if word in PYBAMBOOHR_FUNCS:
        return PYBAMBOOHR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYBAMBOOHR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYBAMBOOHR_TOKEN.sub(_PyBambooHR_replace, text)
