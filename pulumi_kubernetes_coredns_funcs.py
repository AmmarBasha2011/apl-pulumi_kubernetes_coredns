"""مولّد تلقائياً — مكتبة pulumi_kubernetes_coredns لـ APL.

مكتبة pulumi_kubernetes_coredns للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pulumi_kubernetes_coredns، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PULUMI_KUBERNETES_COREDNS_FUNCS = {
    "بولومي_كوردنس_اوتبوتس_ريليس_ستاتوس": "pulumi_kubernetes_coredns.outputs.ReleaseStatus",
    "بولومي_كوردنس_اوتبوتس_ريليس_ستاتوس_جلب": "pulumi_kubernetes_coredns.outputs.ReleaseStatus.get",
    "بولومي_كوردنس_بروفيدير_بروفيدير": "pulumi_kubernetes_coredns.provider.Provider",
    "بولومي_كوردنس_بروفيدير_بروفيدير_ارجس": "pulumi_kubernetes_coredns.provider.ProviderArgs",
    "بولومي_كوردنس_كور_دنس_كور_DNS": "pulumi_kubernetes_coredns.core_dns.CoreDNS",
    "بولومي_كوردنس_كور_دنس_كور_DNS_ارجس": "pulumi_kubernetes_coredns.core_dns.CoreDNSArgs",
}

PULUMI_KUBERNETES_COREDNS_CONSTS = {
}

IMPORT_MODULES = ['pulumi_kubernetes_coredns', 'pulumi_kubernetes_coredns.core_dns', 'pulumi_kubernetes_coredns.outputs', 'pulumi_kubernetes_coredns.provider']
IMPORT_CHECK = r"(?<![\w.])(?:pulumi_kubernetes_coredns)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PULUMI_KUBERNETES_COREDNS_HELP = [
    "# pulumi_kubernetes_coredns - مكتبة pulumi_kubernetes_coredns للغة APL",
]

_PULUMI_KUBERNETES_COREDNS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pulumi_kubernetes_coredns_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PULUMI_KUBERNETES_COREDNS_CONSTS:
        return PULUMI_KUBERNETES_COREDNS_CONSTS[word]
    if word in PULUMI_KUBERNETES_COREDNS_FUNCS:
        return PULUMI_KUBERNETES_COREDNS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PULUMI_KUBERNETES_COREDNS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PULUMI_KUBERNETES_COREDNS_TOKEN.sub(_pulumi_kubernetes_coredns_replace, text)
