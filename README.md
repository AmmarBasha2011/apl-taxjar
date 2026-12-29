Last updated: 2026-12-07

# مكتبة taxjar للغة APL

مكتبة taxjar للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `taxjar`.

## التثبيت

```
عمار مكتبة تحميل taxjar
```

أو من داخل مشروعك:

```apl
استورد taxjar
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `taxjar`، فلازم تكون متسطبة:

```
pip install taxjar
```

## الكلمات اللي بتضيفها

**76 عنصراً عربياً** (الدوال: 72، الثوابت: 4).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `تاكسجار_بيانات_ادريس_تاكس_جار_ادريس` | `taxjar.data.address.TaxJarAddress` | دالة |
| `تاكسجار_بيانات_ادريس_تاكس_جار_ادريسيس` | `taxjar.data.address.TaxJarAddresses` | دالة |
| `تاكسجار_بيانات_ادريس_تاكس_جار_ادريسيس_هاندل_ريسبونس` | `taxjar.data.address.TaxJarAddresses.handle_response` | دالة |
| `تاكسجار_بيانات_بريكدون_تاكس_جار_بريكدون` | `taxjar.data.breakdown.TaxJarBreakdown` | دالة |
| `تاكسجار_بيانات_بريكدون_سطر_عنصر_تاكس_جار_بريكدون_سطر_عنصر` | `taxjar.data.breakdown_line_item.TaxJarBreakdownLineItem` | دالة |
| `تاكسجار_بيانات_تاكس_تاكس_جار_تاكس` | `taxjar.data.tax.TaxJarTax` | دالة |
| `تاكسجار_بيانات_جوريسديكتيونس_تاكس_جار_جوريسديكتيونس` | `taxjar.data.jurisdictions.TaxJarJurisdictions` | دالة |
| `تاكسجار_بيانات_ريجيون_تاكس_جار_ريجيون` | `taxjar.data.region.TaxJarRegion` | دالة |
| `تاكسجار_بيانات_ريجيون_تاكس_جار_ريجيونس` | `taxjar.data.region.TaxJarRegions` | دالة |
| `تاكسجار_بيانات_ريجيون_تاكس_جار_ريجيونس_هاندل_ريسبونس` | `taxjar.data.region.TaxJarRegions.handle_response` | دالة |
| `تاكسجار_بيانات_سطر_عنصر_تاكس_جار_سطر_عنصر` | `taxjar.data.line_item.TaxJarLineItem` | دالة |
| `تاكسجار_بيانات_سوماري_معدل_تاكس_جار_سوماري_راتيس` | `taxjar.data.summary_rate.TaxJarSummaryRates` | دالة |
| `تاكسجار_بيانات_سوماري_معدل_تاكس_جار_سوماري_راتيس_هاندل_ريسبونس` | `taxjar.data.summary_rate.TaxJarSummaryRates.handle_response` | دالة |
| `تاكسجار_بيانات_سوماري_معدل_تاكس_جار_سوماري_معدل` | `taxjar.data.summary_rate.TaxJarSummaryRate` | دالة |
| `تاكسجار_بيانات_سوماري_معدل_تاكس_جار_سوماري_معدل_بارينت` | `taxjar.data.summary_rate.TaxJarSummaryRateParent` | دالة |
| `تاكسجار_بيانات_سوماري_معدل_تاكس_جار_متوسط_معدل` | `taxjar.data.summary_rate.TaxJarAverageRate` | دالة |
| `تاكسجار_بيانات_سوماري_معدل_تاكس_جار_مينيموم_معدل` | `taxjar.data.summary_rate.TaxJarMinimumRate` | دالة |
| `تاكسجار_بيانات_شيبينج_تاكس_جار_شيبينج` | `taxjar.data.shipping.TaxJarShipping` | دالة |
| `تاكسجار_بيانات_عشري_بروبيرتي_تاكس_جار_عشري_بروبيرتي` | `taxjar.data.float_property.TaxJarFloatProperty` | دالة |
| `تاكسجار_بيانات_عشري_بروبيرتي_تاكس_جار_عشري_بروبيرتي_سيليكتيف_كويرك` | `taxjar.data.float_property.TaxJarFloatProperty.selective_coerce` | دالة |
| `تاكسجار_بيانات_فاليداتيون_تاكس_جار_فاليداتيون` | `taxjar.data.validation.TaxJarValidation` | دالة |
| `تاكسجار_بيانات_فاليداتيون_تاكس_جار_فاليداتيون_بارينت` | `taxjar.data.validation.TaxJarValidationParent` | دالة |
| `تاكسجار_بيانات_فاليداتيون_تاكس_جار_فيس_ريسبونس` | `taxjar.data.validation.TaxJarViesResponse` | دالة |
| `تاكسجار_بيانات_كاتيجوري_تاكس_جار_كاتيجوري` | `taxjar.data.category.TaxJarCategory` | دالة |
| `تاكسجار_بيانات_كاتيجوري_تاكس_جار_كاتيجوريس` | `taxjar.data.category.TaxJarCategories` | دالة |
| `تاكسجار_بيانات_كاتيجوري_تاكس_جار_كاتيجوريس_هاندل_ريسبونس` | `taxjar.data.category.TaxJarCategories.handle_response` | دالة |
| `تاكسجار_بيانات_كوستومير_تاكس_جار_كوستومير` | `taxjar.data.customer.TaxJarCustomer` | دالة |
| `تاكسجار_بيانات_كوستومير_تاكس_جار_كوستوميرس` | `taxjar.data.customer.TaxJarCustomers` | دالة |
| `تاكسجار_بيانات_كوستومير_تاكس_جار_كوستوميرس_هاندل_ريسبونس` | `taxjar.data.customer.TaxJarCustomers.handle_response` | دالة |
| `تاكسجار_بيانات_معدل_تاكس_جار_معدل` | `taxjar.data.rate.TaxJarRate` | دالة |
| `تاكسجار_بيانات_وردير_تاكس_جار_وردير` | `taxjar.data.order.TaxJarOrder` | دالة |
| `تاكسجار_بيانات_وردير_تاكس_جار_ورديرس` | `taxjar.data.order.TaxJarOrders` | دالة |
| `تاكسجار_بيانات_وردير_تاكس_جار_ورديرس_هاندل_ريسبونس` | `taxjar.data.order.TaxJarOrders.handle_response` | دالة |
| `تاكسجار_بيانات_يتيرابل_تاكس_جار_يتيرابل` | `taxjar.data.iterable.TaxJarIterable` | دالة |
| `تاكسجار_بيانات_يتيرابل_تاكس_جار_يتيرابل_التالي` | `taxjar.data.iterable.TaxJarIterable.next` | دالة |
| `تاكسجار_بيانات_يتيرابل_تاكس_جار_يتيرابل_هاندل_ريسبونس` | `taxjar.data.iterable.TaxJarIterable.handle_response` | دالة |
| `تاكسجار_بيانات_يكسيمبت_ريجيون_تاكس_جار_يكسيمبت_ريجيون` | `taxjar.data.exempt_region.TaxJarExemptRegion` | دالة |
| `تاكسجار_ريسبونس_تاكس_جار_ريسبونس` | `taxjar.response.TaxJarResponse` | دالة |
| `تاكسجار_ريسبونس_تاكس_جار_ريسبونس_بيانات_فروم_ريكويست` | `taxjar.response.TaxJarResponse.data_from_request` | دالة |
| `تاكسجار_ريسبونس_تاكس_جار_ريسبونس_ريس_ريسبونس_خطأ` | `taxjar.response.TaxJarResponse.raise_response_error` | دالة |
| `تاكسجار_ريسبونس_تاكس_جار_ريسبونس_فروم_ريكويست` | `taxjar.response.TaxJarResponse.from_request` | دالة |
| `تاكسجار_فاكتوري_تاكس_جار_نوع_فاكتوري` | `taxjar.factory.TaxJarTypeFactory` | دالة |
| `تاكسجار_فاكتوري_تاكس_جار_نوع_فاكتوري_بويلد` | `taxjar.factory.TaxJarTypeFactory.build` | دالة |
| `تاكسجار_كلينت_كلينت` | `taxjar.client.Client` | دالة |
| `تاكسجار_كلينت_كلينت_إنشاء_ريفوند` | `taxjar.client.Client.create_refund` | دالة |
| `تاكسجار_كلينت_كلينت_إنشاء_كوستومير` | `taxjar.client.Client.create_customer` | دالة |
| `تاكسجار_كلينت_كلينت_إنشاء_وردير` | `taxjar.client.Client.create_order` | دالة |
| `تاكسجار_كلينت_كلينت_احذف_ريفوند` | `taxjar.client.Client.delete_refund` | دالة |
| `تاكسجار_كلينت_كلينت_احذف_كوستومير` | `taxjar.client.Client.delete_customer` | دالة |
| `تاكسجار_كلينت_كلينت_احذف_وردير` | `taxjar.client.Client.delete_order` | دالة |
| `تاكسجار_كلينت_كلينت_تاكس_فور_وردير` | `taxjar.client.Client.tax_for_order` | دالة |
| `تاكسجار_كلينت_كلينت_جلب_ابي_إعداد` | `taxjar.client.Client.get_api_config` | دالة |
| `تاكسجار_كلينت_كلينت_حدّث_ريفوند` | `taxjar.client.Client.update_refund` | دالة |
| `تاكسجار_كلينت_كلينت_حدّث_كوستومير` | `taxjar.client.Client.update_customer` | دالة |
| `تاكسجار_كلينت_كلينت_حدّث_وردير` | `taxjar.client.Client.update_order` | دالة |
| `تاكسجار_كلينت_كلينت_راتيس_فور_لوكاتيون` | `taxjar.client.Client.rates_for_location` | دالة |
| `تاكسجار_كلينت_كلينت_سوماري_راتيس` | `taxjar.client.Client.summary_rates` | دالة |
| `تاكسجار_كلينت_كلينت_شو_ريفوند` | `taxjar.client.Client.show_refund` | دالة |
| `تاكسجار_كلينت_كلينت_شو_كوستومير` | `taxjar.client.Client.show_customer` | دالة |
| `تاكسجار_كلينت_كلينت_شو_وردير` | `taxjar.client.Client.show_order` | دالة |
| `تاكسجار_كلينت_كلينت_ضبط_ابي_إعداد` | `taxjar.client.Client.set_api_config` | دالة |
| `تاكسجار_كلينت_كلينت_فاليدات` | `taxjar.client.Client.validate` | دالة |
| `تاكسجار_كلينت_كلينت_فاليدات_ادريس` | `taxjar.client.Client.validate_address` | دالة |
| `تاكسجار_كلينت_كلينت_قائمة_ريفوندس` | `taxjar.client.Client.list_refunds` | دالة |
| `تاكسجار_كلينت_كلينت_قائمة_كوستوميرس` | `taxjar.client.Client.list_customers` | دالة |
| `تاكسجار_كلينت_كلينت_قائمة_ورديرس` | `taxjar.client.Client.list_orders` | دالة |
| `تاكسجار_كلينت_كلينت_كاتيجوريس` | `taxjar.client.Client.categories` | دالة |
| `تاكسجار_كلينت_كلينت_نيكسوس_ريجيونس` | `taxjar.client.Client.nexus_regions` | دالة |
| `تاكسجار_يكسيبتيونس_تاكس_جار_خطأ` | `taxjar.exceptions.TaxJarError` | دالة |
| `تاكسجار_يكسيبتيونس_تاكس_جار_ريسبونس_خطأ` | `taxjar.exceptions.TaxJarResponseError` | دالة |
| `تاكسجار_يكسيبتيونس_تاكس_جار_كونيكتيون_خطأ` | `taxjar.exceptions.TaxJarConnectionError` | دالة |
| `تاكسجار_يكسيبتيونس_تاكس_جار_نوع_خطأ` | `taxjar.exceptions.TaxJarTypeError` | دالة |
| `تاكسجار_API_فيرسيون` | `taxjar.API_VERSION` | ثابت |
| `تاكسجار_افتراضي_API_URL` | `taxjar.DEFAULT_API_URL` | ثابت |
| `تاكسجار_ساندبوكس_API_URL` | `taxjar.SANDBOX_API_URL` | ثابت |
| `تاكسجار_فيرسيون` | `taxjar.VERSION` | ثابت |
