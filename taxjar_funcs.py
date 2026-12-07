"""مولّد تلقائياً — مكتبة taxjar لـ APL.

مكتبة taxjar للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية taxjar، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TAXJAR_FUNCS = {
    "تاكسجار_بيانات_ادريس_تاكس_جار_ادريس": "taxjar.data.address.TaxJarAddress",
    "تاكسجار_بيانات_ادريس_تاكس_جار_ادريسيس": "taxjar.data.address.TaxJarAddresses",
    "تاكسجار_بيانات_ادريس_تاكس_جار_ادريسيس_هاندل_ريسبونس": "taxjar.data.address.TaxJarAddresses.handle_response",
    "تاكسجار_بيانات_بريكدون_تاكس_جار_بريكدون": "taxjar.data.breakdown.TaxJarBreakdown",
    "تاكسجار_بيانات_بريكدون_سطر_عنصر_تاكس_جار_بريكدون_سطر_عنصر": "taxjar.data.breakdown_line_item.TaxJarBreakdownLineItem",
    "تاكسجار_بيانات_تاكس_تاكس_جار_تاكس": "taxjar.data.tax.TaxJarTax",
    "تاكسجار_بيانات_جوريسديكتيونس_تاكس_جار_جوريسديكتيونس": "taxjar.data.jurisdictions.TaxJarJurisdictions",
    "تاكسجار_بيانات_ريجيون_تاكس_جار_ريجيون": "taxjar.data.region.TaxJarRegion",
    "تاكسجار_بيانات_ريجيون_تاكس_جار_ريجيونس": "taxjar.data.region.TaxJarRegions",
    "تاكسجار_بيانات_ريجيون_تاكس_جار_ريجيونس_هاندل_ريسبونس": "taxjar.data.region.TaxJarRegions.handle_response",
    "تاكسجار_بيانات_سطر_عنصر_تاكس_جار_سطر_عنصر": "taxjar.data.line_item.TaxJarLineItem",
    "تاكسجار_بيانات_سوماري_معدل_تاكس_جار_سوماري_راتيس": "taxjar.data.summary_rate.TaxJarSummaryRates",
    "تاكسجار_بيانات_سوماري_معدل_تاكس_جار_سوماري_راتيس_هاندل_ريسبونس": "taxjar.data.summary_rate.TaxJarSummaryRates.handle_response",
    "تاكسجار_بيانات_سوماري_معدل_تاكس_جار_سوماري_معدل": "taxjar.data.summary_rate.TaxJarSummaryRate",
    "تاكسجار_بيانات_سوماري_معدل_تاكس_جار_سوماري_معدل_بارينت": "taxjar.data.summary_rate.TaxJarSummaryRateParent",
    "تاكسجار_بيانات_سوماري_معدل_تاكس_جار_متوسط_معدل": "taxjar.data.summary_rate.TaxJarAverageRate",
    "تاكسجار_بيانات_سوماري_معدل_تاكس_جار_مينيموم_معدل": "taxjar.data.summary_rate.TaxJarMinimumRate",
    "تاكسجار_بيانات_شيبينج_تاكس_جار_شيبينج": "taxjar.data.shipping.TaxJarShipping",
    "تاكسجار_بيانات_عشري_بروبيرتي_تاكس_جار_عشري_بروبيرتي": "taxjar.data.float_property.TaxJarFloatProperty",
    "تاكسجار_بيانات_عشري_بروبيرتي_تاكس_جار_عشري_بروبيرتي_سيليكتيف_كويرك": "taxjar.data.float_property.TaxJarFloatProperty.selective_coerce",
    "تاكسجار_بيانات_فاليداتيون_تاكس_جار_فاليداتيون": "taxjar.data.validation.TaxJarValidation",
    "تاكسجار_بيانات_فاليداتيون_تاكس_جار_فاليداتيون_بارينت": "taxjar.data.validation.TaxJarValidationParent",
    "تاكسجار_بيانات_فاليداتيون_تاكس_جار_فيس_ريسبونس": "taxjar.data.validation.TaxJarViesResponse",
    "تاكسجار_بيانات_كاتيجوري_تاكس_جار_كاتيجوري": "taxjar.data.category.TaxJarCategory",
    "تاكسجار_بيانات_كاتيجوري_تاكس_جار_كاتيجوريس": "taxjar.data.category.TaxJarCategories",
    "تاكسجار_بيانات_كاتيجوري_تاكس_جار_كاتيجوريس_هاندل_ريسبونس": "taxjar.data.category.TaxJarCategories.handle_response",
    "تاكسجار_بيانات_كوستومير_تاكس_جار_كوستومير": "taxjar.data.customer.TaxJarCustomer",
    "تاكسجار_بيانات_كوستومير_تاكس_جار_كوستوميرس": "taxjar.data.customer.TaxJarCustomers",
    "تاكسجار_بيانات_كوستومير_تاكس_جار_كوستوميرس_هاندل_ريسبونس": "taxjar.data.customer.TaxJarCustomers.handle_response",
    "تاكسجار_بيانات_معدل_تاكس_جار_معدل": "taxjar.data.rate.TaxJarRate",
    "تاكسجار_بيانات_وردير_تاكس_جار_وردير": "taxjar.data.order.TaxJarOrder",
    "تاكسجار_بيانات_وردير_تاكس_جار_ورديرس": "taxjar.data.order.TaxJarOrders",
    "تاكسجار_بيانات_وردير_تاكس_جار_ورديرس_هاندل_ريسبونس": "taxjar.data.order.TaxJarOrders.handle_response",
    "تاكسجار_بيانات_يتيرابل_تاكس_جار_يتيرابل": "taxjar.data.iterable.TaxJarIterable",
    "تاكسجار_بيانات_يتيرابل_تاكس_جار_يتيرابل_التالي": "taxjar.data.iterable.TaxJarIterable.next",
    "تاكسجار_بيانات_يتيرابل_تاكس_جار_يتيرابل_هاندل_ريسبونس": "taxjar.data.iterable.TaxJarIterable.handle_response",
    "تاكسجار_بيانات_يكسيمبت_ريجيون_تاكس_جار_يكسيمبت_ريجيون": "taxjar.data.exempt_region.TaxJarExemptRegion",
    "تاكسجار_ريسبونس_تاكس_جار_ريسبونس": "taxjar.response.TaxJarResponse",
    "تاكسجار_ريسبونس_تاكس_جار_ريسبونس_بيانات_فروم_ريكويست": "taxjar.response.TaxJarResponse.data_from_request",
    "تاكسجار_ريسبونس_تاكس_جار_ريسبونس_ريس_ريسبونس_خطأ": "taxjar.response.TaxJarResponse.raise_response_error",
    "تاكسجار_ريسبونس_تاكس_جار_ريسبونس_فروم_ريكويست": "taxjar.response.TaxJarResponse.from_request",
    "تاكسجار_فاكتوري_تاكس_جار_نوع_فاكتوري": "taxjar.factory.TaxJarTypeFactory",
    "تاكسجار_فاكتوري_تاكس_جار_نوع_فاكتوري_بويلد": "taxjar.factory.TaxJarTypeFactory.build",
    "تاكسجار_كلينت_كلينت": "taxjar.client.Client",
    "تاكسجار_كلينت_كلينت_إنشاء_ريفوند": "taxjar.client.Client.create_refund",
    "تاكسجار_كلينت_كلينت_إنشاء_كوستومير": "taxjar.client.Client.create_customer",
    "تاكسجار_كلينت_كلينت_إنشاء_وردير": "taxjar.client.Client.create_order",
    "تاكسجار_كلينت_كلينت_احذف_ريفوند": "taxjar.client.Client.delete_refund",
    "تاكسجار_كلينت_كلينت_احذف_كوستومير": "taxjar.client.Client.delete_customer",
    "تاكسجار_كلينت_كلينت_احذف_وردير": "taxjar.client.Client.delete_order",
    "تاكسجار_كلينت_كلينت_تاكس_فور_وردير": "taxjar.client.Client.tax_for_order",
    "تاكسجار_كلينت_كلينت_جلب_ابي_إعداد": "taxjar.client.Client.get_api_config",
    "تاكسجار_كلينت_كلينت_حدّث_ريفوند": "taxjar.client.Client.update_refund",
    "تاكسجار_كلينت_كلينت_حدّث_كوستومير": "taxjar.client.Client.update_customer",
    "تاكسجار_كلينت_كلينت_حدّث_وردير": "taxjar.client.Client.update_order",
    "تاكسجار_كلينت_كلينت_راتيس_فور_لوكاتيون": "taxjar.client.Client.rates_for_location",
    "تاكسجار_كلينت_كلينت_سوماري_راتيس": "taxjar.client.Client.summary_rates",
    "تاكسجار_كلينت_كلينت_شو_ريفوند": "taxjar.client.Client.show_refund",
    "تاكسجار_كلينت_كلينت_شو_كوستومير": "taxjar.client.Client.show_customer",
    "تاكسجار_كلينت_كلينت_شو_وردير": "taxjar.client.Client.show_order",
    "تاكسجار_كلينت_كلينت_ضبط_ابي_إعداد": "taxjar.client.Client.set_api_config",
    "تاكسجار_كلينت_كلينت_فاليدات": "taxjar.client.Client.validate",
    "تاكسجار_كلينت_كلينت_فاليدات_ادريس": "taxjar.client.Client.validate_address",
    "تاكسجار_كلينت_كلينت_قائمة_ريفوندس": "taxjar.client.Client.list_refunds",
    "تاكسجار_كلينت_كلينت_قائمة_كوستوميرس": "taxjar.client.Client.list_customers",
    "تاكسجار_كلينت_كلينت_قائمة_ورديرس": "taxjar.client.Client.list_orders",
    "تاكسجار_كلينت_كلينت_كاتيجوريس": "taxjar.client.Client.categories",
    "تاكسجار_كلينت_كلينت_نيكسوس_ريجيونس": "taxjar.client.Client.nexus_regions",
    "تاكسجار_يكسيبتيونس_تاكس_جار_خطأ": "taxjar.exceptions.TaxJarError",
    "تاكسجار_يكسيبتيونس_تاكس_جار_ريسبونس_خطأ": "taxjar.exceptions.TaxJarResponseError",
    "تاكسجار_يكسيبتيونس_تاكس_جار_كونيكتيون_خطأ": "taxjar.exceptions.TaxJarConnectionError",
    "تاكسجار_يكسيبتيونس_تاكس_جار_نوع_خطأ": "taxjar.exceptions.TaxJarTypeError",
}

TAXJAR_CONSTS = {
    "تاكسجار_API_فيرسيون": "taxjar.API_VERSION",
    "تاكسجار_افتراضي_API_URL": "taxjar.DEFAULT_API_URL",
    "تاكسجار_ساندبوكس_API_URL": "taxjar.SANDBOX_API_URL",
    "تاكسجار_فيرسيون": "taxjar.VERSION",
}

IMPORT_MODULES = ['taxjar', 'taxjar.client', 'taxjar.data.address', 'taxjar.data.breakdown', 'taxjar.data.breakdown_line_item', 'taxjar.data.category', 'taxjar.data.customer', 'taxjar.data.exempt_region', 'taxjar.data.float_property', 'taxjar.data.iterable', 'taxjar.data.jurisdictions', 'taxjar.data.line_item', 'taxjar.data.order', 'taxjar.data.rate', 'taxjar.data.region', 'taxjar.data.shipping', 'taxjar.data.summary_rate', 'taxjar.data.tax', 'taxjar.data.validation', 'taxjar.exceptions', 'taxjar.factory', 'taxjar.response']
IMPORT_CHECK = r"(?<![\w.])(?:taxjar)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TAXJAR_HELP = [
    "# taxjar - مكتبة taxjar للغة APL",
]

_TAXJAR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _taxjar_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TAXJAR_CONSTS:
        return TAXJAR_CONSTS[word]
    if word in TAXJAR_FUNCS:
        return TAXJAR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TAXJAR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TAXJAR_TOKEN.sub(_taxjar_replace, text)
