"""مولّد تلقائياً — مكتبة certbot_dns_cpanel لـ APL.

مكتبة certbot_dns_cpanel للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية certbot_dns_cpanel، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CERTBOT_DNS_CPANEL_FUNCS = {
    "سيرتبوت_دنس_كبانيل_دنس_كبانيل_كبانيل_كونفيجوراتور": "certbot_dns_cpanel.dns_cpanel.CpanelConfigurator",
    "سيرتبوت_دنس_كبانيل_دنس_كبانيل_كبانيل_كونفيجوراتور_أضف_بارسير_ارجومينتس": "certbot_dns_cpanel.dns_cpanel.CpanelConfigurator.add_parser_arguments",
    "سيرتبوت_دنس_كبانيل_دنس_كبانيل_كبانيل_كونفيجوراتور_إعداد_تيست": "certbot_dns_cpanel.dns_cpanel.CpanelConfigurator.config_test",
    "سيرتبوت_دنس_كبانيل_دنس_كبانيل_كبانيل_كونفيجوراتور_جلب_كل_ناميس": "certbot_dns_cpanel.dns_cpanel.CpanelConfigurator.get_all_names",
    "سيرتبوت_دنس_كبانيل_دنس_كبانيل_كبانيل_كونفيجوراتور_ديبلوي_سيرت": "certbot_dns_cpanel.dns_cpanel.CpanelConfigurator.deploy_cert",
    "سيرتبوت_دنس_كبانيل_دنس_كبانيل_كبانيل_كونفيجوراتور_ريستارت": "certbot_dns_cpanel.dns_cpanel.CpanelConfigurator.restart",
    "سيرتبوت_دنس_كبانيل_دنس_كبانيل_كبانيل_كونفيجوراتور_رينيو_ديبلوي": "certbot_dns_cpanel.dns_cpanel.CpanelConfigurator.renew_deploy",
    "سيرتبوت_دنس_كبانيل_دنس_كبانيل_كبانيل_كونفيجوراتور_ساف": "certbot_dns_cpanel.dns_cpanel.CpanelConfigurator.save",
    "سيرتبوت_دنس_كبانيل_دنس_كبانيل_كبانيل_كونفيجوراتور_سوبورتيد_ينهانسيمينتس": "certbot_dns_cpanel.dns_cpanel.CpanelConfigurator.supported_enhancements",
    "سيرتبوت_دنس_كبانيل_دنس_كبانيل_كبانيل_كونفيجوراتور_مور_معلومات": "certbot_dns_cpanel.dns_cpanel.CpanelConfigurator.more_info",
    "سيرتبوت_دنس_كبانيل_دنس_كبانيل_كبانيل_كونفيجوراتور_ينهانك": "certbot_dns_cpanel.dns_cpanel.CpanelConfigurator.enhance",
}

CERTBOT_DNS_CPANEL_CONSTS = {
}

IMPORT_MODULES = ['certbot_dns_cpanel', 'certbot_dns_cpanel.dns_cpanel']
IMPORT_CHECK = r"(?<![\w.])(?:certbot_dns_cpanel)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CERTBOT_DNS_CPANEL_HELP = [
    "# certbot_dns_cpanel - مكتبة certbot_dns_cpanel للغة APL",
]

_CERTBOT_DNS_CPANEL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _certbot_dns_cpanel_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CERTBOT_DNS_CPANEL_CONSTS:
        return CERTBOT_DNS_CPANEL_CONSTS[word]
    if word in CERTBOT_DNS_CPANEL_FUNCS:
        return CERTBOT_DNS_CPANEL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CERTBOT_DNS_CPANEL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CERTBOT_DNS_CPANEL_TOKEN.sub(_certbot_dns_cpanel_replace, text)
