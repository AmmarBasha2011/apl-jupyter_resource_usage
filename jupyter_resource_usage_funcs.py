"""مولّد تلقائياً — مكتبة jupyter_resource_usage لـ APL.

مكتبة jupyter_resource_usage للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية jupyter_resource_usage، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

JUPYTER_RESOURCE_USAGE_FUNCS = {
    "جوبيتير_ريساورك_وساج_إعداد_PS_وتيل_متري": "jupyter_resource_usage.config.PSUtilMetric",
    "جوبيتير_ريساورك_وساج_إعداد_PS_وتيل_متري_فاليدات": "jupyter_resource_usage.config.PSUtilMetric.validate",
    "جوبيتير_ريساورك_وساج_إعداد_ريساورك_وس_ديسبلي": "jupyter_resource_usage.config.ResourceUseDisplay",
    "جوبيتير_ريساورك_وساج_ابي_ابي_هاندلير": "jupyter_resource_usage.api.ApiHandler",
    "جوبيتير_ريساورك_وساج_ابي_ابي_هاندلير_جلب": "jupyter_resource_usage.api.ApiHandler.get",
    "جوبيتير_ريساورك_وساج_ابي_كيرنيل_وساج_هاندلير": "jupyter_resource_usage.api.KernelUsageHandler",
    "جوبيتير_ريساورك_وساج_ابي_كيرنيل_وساج_هاندلير_جلب": "jupyter_resource_usage.api.KernelUsageHandler.get",
    "جوبيتير_ريساورك_وساج_بروميثيوس_بروميثيوس_هاندلير": "jupyter_resource_usage.prometheus.PrometheusHandler",
    "جوبيتير_ريساورك_وساج_بروميثيوس_بروميثيوس_هاندلير_ابلي_كبو_حد": "jupyter_resource_usage.prometheus.PrometheusHandler.apply_cpu_limit",
    "جوبيتير_ريساورك_وساج_بروميثيوس_بروميثيوس_هاندلير_ابلي_ميموري_حد": "jupyter_resource_usage.prometheus.PrometheusHandler.apply_memory_limit",
    "جوبيتير_ريساورك_وساج_سيرفير_يكستينسيون_حمّل_جوبيتير_سيرفير_يكستينسيون": "jupyter_resource_usage.server_extension.load_jupyter_server_extension",
    "جوبيتير_ريساورك_وساج_ميتريكس_PS_وتيل_ميتريكس_لودير": "jupyter_resource_usage.metrics.PSUtilMetricsLoader",
    "جوبيتير_ريساورك_وساج_ميتريكس_PS_وتيل_ميتريكس_لودير_بروسيس_متري": "jupyter_resource_usage.metrics.PSUtilMetricsLoader.process_metric",
    "جوبيتير_ريساورك_وساج_ميتريكس_PS_وتيل_ميتريكس_لودير_جلب_بروسيس_متري_قيمة": "jupyter_resource_usage.metrics.PSUtilMetricsLoader.get_process_metric_value",
    "جوبيتير_ريساورك_وساج_ميتريكس_PS_وتيل_ميتريكس_لودير_جلب_متري_قيم": "jupyter_resource_usage.metrics.PSUtilMetricsLoader.get_metric_values",
    "جوبيتير_ريساورك_وساج_ميتريكس_PS_وتيل_ميتريكس_لودير_ديسك_ميتريكس": "jupyter_resource_usage.metrics.PSUtilMetricsLoader.disk_metrics",
    "جوبيتير_ريساورك_وساج_ميتريكس_PS_وتيل_ميتريكس_لودير_سيستيم_متري": "jupyter_resource_usage.metrics.PSUtilMetricsLoader.system_metric",
    "جوبيتير_ريساورك_وساج_ميتريكس_PS_وتيل_ميتريكس_لودير_كبو_ميتريكس": "jupyter_resource_usage.metrics.PSUtilMetricsLoader.cpu_metrics",
    "جوبيتير_ريساورك_وساج_ميتريكس_PS_وتيل_ميتريكس_لودير_ميتريكس": "jupyter_resource_usage.metrics.PSUtilMetricsLoader.metrics",
    "جوبيتير_ريساورك_وساج_ميتريكس_PS_وتيل_ميتريكس_لودير_ميموري_ميتريكس": "jupyter_resource_usage.metrics.PSUtilMetricsLoader.memory_metrics",
    "جوبيتير_ريساورك_وساج_وتيلس_كالابل": "jupyter_resource_usage.utils.Callable",
    "جوبيتير_ريساورك_وساج_وتيلس_كالابل_فاليدات": "jupyter_resource_usage.utils.Callable.validate",
}

JUPYTER_RESOURCE_USAGE_CONSTS = {
    "جوبيتير_ريساورك_وساج_ابي_USAGE_IS_سوبورتيد": "jupyter_resource_usage.api.USAGE_IS_SUPPORTED",
}

IMPORT_MODULES = ['jupyter_resource_usage', 'jupyter_resource_usage.api', 'jupyter_resource_usage.config', 'jupyter_resource_usage.metrics', 'jupyter_resource_usage.prometheus', 'jupyter_resource_usage.server_extension', 'jupyter_resource_usage.utils']
IMPORT_CHECK = r"(?<![\w.])(?:jupyter_resource_usage)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

JUPYTER_RESOURCE_USAGE_HELP = [
    "# jupyter_resource_usage - مكتبة jupyter_resource_usage للغة APL",
]

_JUPYTER_RESOURCE_USAGE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _jupyter_resource_usage_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in JUPYTER_RESOURCE_USAGE_CONSTS:
        return JUPYTER_RESOURCE_USAGE_CONSTS[word]
    if word in JUPYTER_RESOURCE_USAGE_FUNCS:
        return JUPYTER_RESOURCE_USAGE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def JUPYTER_RESOURCE_USAGE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _JUPYTER_RESOURCE_USAGE_TOKEN.sub(_jupyter_resource_usage_replace, text)
