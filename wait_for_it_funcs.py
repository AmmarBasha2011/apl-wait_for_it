"""مولّد تلقائياً — مكتبة wait_for_it لـ APL.

مكتبة wait_for_it للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية wait_for_it، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

WAIT_FOR_IT_FUNCS = {
    "انتظار_فور_يت_انتظار_فور_يت_كونيكت": "wait_for_it.wait_for_it.connect",
    "انتظار_فور_يت_تيست_انتظار_فور_يت_ديتيرمين_هوست_اند_بورت_فور_تيست": "wait_for_it.test_wait_for_it.DetermineHostAndPortForTest",
    "انتظار_فور_يت_تيست_انتظار_فور_يت_ديتيرمين_هوست_اند_بورت_فور_تيست_تيست_ريجيكتيد_0_1_1234": "wait_for_it.test_wait_for_it.DetermineHostAndPortForTest.test_rejected_0__1_1234",
    "انتظار_فور_يت_تيست_انتظار_فور_يت_ديتيرمين_هوست_اند_بورت_فور_تيست_تيست_ريجيكتيد_1_دومين_يكست_1": "wait_for_it.test_wait_for_it.DetermineHostAndPortForTest.test_rejected_1_domain_ext_1",
    "انتظار_فور_يت_تيست_انتظار_فور_يت_ديتيرمين_هوست_اند_بورت_فور_تيست_تيست_ريجيكتيد_2_دومين_يكست_65536": "wait_for_it.test_wait_for_it.DetermineHostAndPortForTest.test_rejected_2_domain_ext_65536",
    "انتظار_فور_يت_تيست_انتظار_فور_يت_ديتيرمين_هوست_اند_بورت_فور_تيست_تيست_ريجيكتيد_3_دومين_يكست_1_2": "wait_for_it.test_wait_for_it.DetermineHostAndPortForTest.test_rejected_3_domain_ext_1_2",
    "انتظار_فور_يت_تيست_انتظار_فور_يت_ديتيرمين_هوست_اند_بورت_فور_تيست_تيست_سوبورتيد_0_1234": "wait_for_it.test_wait_for_it.DetermineHostAndPortForTest.test_supported_0__1234",
    "انتظار_فور_يت_تيست_انتظار_فور_يت_ديتيرمين_هوست_اند_بورت_فور_تيست_تيست_سوبورتيد_1_1_1234": "wait_for_it.test_wait_for_it.DetermineHostAndPortForTest.test_supported_1__1_1234",
    "انتظار_فور_يت_تيست_انتظار_فور_يت_ديتيرمين_هوست_اند_بورت_فور_تيست_تيست_سوبورتيد_2_دومين_يكست": "wait_for_it.test_wait_for_it.DetermineHostAndPortForTest.test_supported_2_domain_ext",
    "انتظار_فور_يت_تيست_انتظار_فور_يت_ديتيرمين_هوست_اند_بورت_فور_تيست_تيست_سوبورتيد_3_دومين_يكست_0": "wait_for_it.test_wait_for_it.DetermineHostAndPortForTest.test_supported_3_domain_ext_0",
    "انتظار_فور_يت_تيست_انتظار_فور_يت_ديتيرمين_هوست_اند_بورت_فور_تيست_تيست_سوبورتيد_4_دومين_يكست_1": "wait_for_it.test_wait_for_it.DetermineHostAndPortForTest.test_supported_4_domain_ext_1",
    "انتظار_فور_يت_تيست_انتظار_فور_يت_ديتيرمين_هوست_اند_بورت_فور_تيست_تيست_سوبورتيد_5_دومين_يكست_65535": "wait_for_it.test_wait_for_it.DetermineHostAndPortForTest.test_supported_5_domain_ext_65535",
    "انتظار_فور_يت_تيست_انتظار_فور_يت_ديتيرمين_هوست_اند_بورت_فور_تيست_تيست_سوبورتيد_6_هتب_دومين_يكست": "wait_for_it.test_wait_for_it.DetermineHostAndPortForTest.test_supported_6_http_domain_ext",
    "انتظار_فور_يت_تيست_انتظار_فور_يت_ديتيرمين_هوست_اند_بورت_فور_تيست_تيست_سوبورتيد_7_هتب_دومين_يكست_مسار": "wait_for_it.test_wait_for_it.DetermineHostAndPortForTest.test_supported_7_http_domain_ext_path_",
    "انتظار_فور_يت_تيست_انتظار_فور_يت_ديتيرمين_هوست_اند_بورت_فور_تيست_تيست_سوبورتيد_8_هتبس_دومين_يكست": "wait_for_it.test_wait_for_it.DetermineHostAndPortForTest.test_supported_8_https_domain_ext",
    "انتظار_فور_يت_تيست_انتظار_فور_يت_ديتيرمين_هوست_اند_بورت_فور_تيست_تيست_سوبورتيد_9_هتبس_دومين_يكست_مسار": "wait_for_it.test_wait_for_it.DetermineHostAndPortForTest.test_supported_9_https_domain_ext_path_",
    "انتظار_فور_يت_تيست_انتظار_فور_يت_كلي_تيست": "wait_for_it.test_wait_for_it.CliTest",
    "انتظار_فور_يت_تيست_انتظار_فور_يت_كلي_تيست_تيست_سيرفيك_افيلابل_0_باراليل": "wait_for_it.test_wait_for_it.CliTest.test_service_available_0_parallel",
    "انتظار_فور_يت_تيست_انتظار_فور_يت_كلي_تيست_تيست_سيرفيك_افيلابل_1_سيريال": "wait_for_it.test_wait_for_it.CliTest.test_service_available_1_serial",
    "انتظار_فور_يت_تيست_انتظار_فور_يت_كلي_تيست_تيست_سيرفيك_افيلابل_يمبليد_هوست_0_باراليل": "wait_for_it.test_wait_for_it.CliTest.test_service_available_implied_host_0_parallel",
    "انتظار_فور_يت_تيست_انتظار_فور_يت_كلي_تيست_تيست_سيرفيك_افيلابل_يمبليد_هوست_1_سيريال": "wait_for_it.test_wait_for_it.CliTest.test_service_available_implied_host_1_serial",
    "انتظار_فور_يت_تيست_انتظار_فور_يت_كلي_تيست_تيست_سيرفيك_ونافيلابل_0_باراليل": "wait_for_it.test_wait_for_it.CliTest.test_service_unavailable_0_parallel",
    "انتظار_فور_يت_تيست_انتظار_فور_يت_كلي_تيست_تيست_سيرفيك_ونافيلابل_1_باراليل": "wait_for_it.test_wait_for_it.CliTest.test_service_unavailable_1_parallel",
    "انتظار_فور_يت_تيست_انتظار_فور_يت_كلي_تيست_تيست_سيرفيك_ونافيلابل_2_باراليل": "wait_for_it.test_wait_for_it.CliTest.test_service_unavailable_2_parallel",
    "انتظار_فور_يت_تيست_انتظار_فور_يت_كلي_تيست_تيست_سيرفيك_ونافيلابل_3_باراليل": "wait_for_it.test_wait_for_it.CliTest.test_service_unavailable_3_parallel",
    "انتظار_فور_يت_تيست_انتظار_فور_يت_كلي_تيست_تيست_سيرفيك_ونافيلابل_4_سيريال": "wait_for_it.test_wait_for_it.CliTest.test_service_unavailable_4_serial",
    "انتظار_فور_يت_تيست_انتظار_فور_يت_كلي_تيست_تيست_سيرفيك_ونافيلابل_5_سيريال": "wait_for_it.test_wait_for_it.CliTest.test_service_unavailable_5_serial",
    "انتظار_فور_يت_تيست_انتظار_فور_يت_كلي_تيست_تيست_سيرفيك_ونافيلابل_6_سيريال": "wait_for_it.test_wait_for_it.CliTest.test_service_unavailable_6_serial",
    "انتظار_فور_يت_تيست_انتظار_فور_يت_كلي_تيست_تيست_سيرفيك_ونافيلابل_7_سيريال": "wait_for_it.test_wait_for_it.CliTest.test_service_unavailable_7_serial",
    "انتظار_فور_يت_تيست_انتظار_فور_يت_كلي_تيست_تيست_كوماند_ينفوكاتيون_فورواردس_يكسيت_كود_0": "wait_for_it.test_wait_for_it.CliTest.test_command_invocation_forwards_exit_code_0",
    "انتظار_فور_يت_تيست_انتظار_فور_يت_كلي_تيست_تيست_كوماند_ينفوكاتيون_فورواردس_يكسيت_كود_1": "wait_for_it.test_wait_for_it.CliTest.test_command_invocation_forwards_exit_code_1",
    "انتظار_فور_يت_تيست_انتظار_فور_يت_كلي_تيست_تيست_هيلب": "wait_for_it.test_wait_for_it.CliTest.test_help",
    "انتظار_فور_يت_تيست_انتظار_فور_يت_كلي_تيست_ضبط_وب_كلاس": "wait_for_it.test_wait_for_it.CliTest.setUpClass",
}

WAIT_FOR_IT_CONSTS = {
}

IMPORT_MODULES = ['wait_for_it', 'wait_for_it.test_wait_for_it', 'wait_for_it.wait_for_it']
IMPORT_CHECK = r"(?<![\w.])(?:wait_for_it)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

WAIT_FOR_IT_HELP = [
    "# wait_for_it - مكتبة wait_for_it للغة APL",
]

_WAIT_FOR_IT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _wait_for_it_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in WAIT_FOR_IT_CONSTS:
        return WAIT_FOR_IT_CONSTS[word]
    if word in WAIT_FOR_IT_FUNCS:
        return WAIT_FOR_IT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def WAIT_FOR_IT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _WAIT_FOR_IT_TOKEN.sub(_wait_for_it_replace, text)
