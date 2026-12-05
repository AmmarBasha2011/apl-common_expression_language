# مكتبة common_expression_language للغة APL

مكتبة cel للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `cel`.

## التثبيت

```
عمار مكتبة تحميل common_expression_language
```

أو من داخل مشروعك:

```apl
استورد cel
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `cel`، فلازم تكون متسطبة:

```
pip install common-expression-language
```

## الكلمات اللي بتضيفها

**67 عنصراً عربياً** (الدوال: 67، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سيل_ستدليب_آخر` | `cel.stdlib.last` | دالة |
| `سيل_ستدليب_آخر_فهرس_من` | `cel.stdlib.last_index_of` | دالة |
| `سيل_ستدليب_أدنى` | `cel.stdlib.min_` | دالة |
| `سيل_ستدليب_أساس_64_ديكود` | `cel.stdlib.base64_decode` | دالة |
| `سيل_ستدليب_أساس_64_ينكود` | `cel.stdlib.base64_encode` | دالة |
| `سيل_ستدليب_أضف_ستدليب_إلى_كونتيكست` | `cel.stdlib.add_stdlib_to_context` | دالة |
| `سيل_ستدليب_أقصى` | `cel.stdlib.max_` | دالة |
| `سيل_ستدليب_أول` | `cel.stdlib.first` | دالة |
| `سيل_ستدليب_اربط` | `cel.stdlib.join` | دالة |
| `سيل_ستدليب_اعكس` | `cel.stdlib.reverse` | دالة |
| `سيل_ستدليب_تريم` | `cel.stdlib.trim` | دالة |
| `سيل_ستدليب_حرف_عند` | `cel.stdlib.char_at` | دالة |
| `سيل_ستدليب_رتّب` | `cel.stdlib.sort` | دالة |
| `سيل_ستدليب_ريبلاك` | `cel.stdlib.replace` | دالة |
| `سيل_ستدليب_سطّح` | `cel.stdlib.flatten` | دالة |
| `سيل_ستدليب_سوبسترينج` | `cel.stdlib.substring` | دالة |
| `سيل_ستدليب_سيتس_يحتوي` | `cel.stdlib.sets_contains` | دالة |
| `سيل_ستدليب_سيتس_يكويفالينت` | `cel.stdlib.sets_equivalent` | دالة |
| `سيل_ستدليب_سيتس_ينتيرسيكتس` | `cel.stdlib.sets_intersects` | دالة |
| `سيل_ستدليب_شريحة` | `cel.stdlib.slice_` | دالة |
| `سيل_ستدليب_فهرس_من` | `cel.stdlib.index_of` | دالة |
| `سيل_ستدليب_قسّم` | `cel.stdlib.split` | دالة |
| `سيل_ستدليب_كوت` | `cel.stdlib.quote` | دالة |
| `سيل_ستدليب_لوير_اسي` | `cel.stdlib.lower_ascii` | دالة |
| `سيل_ستدليب_ليستس_مدى` | `cel.stdlib.lists_range` | دالة |
| `سيل_ستدليب_ماث_ابس` | `cel.stdlib.math_abs` | دالة |
| `سيل_ستدليب_ماث_بيت_اند` | `cel.stdlib.math_bit_and` | دالة |
| `سيل_ستدليب_ماث_بيت_شيفت_يسار` | `cel.stdlib.math_bit_shift_left` | دالة |
| `سيل_ستدليب_ماث_بيت_شيفت_يمين` | `cel.stdlib.math_bit_shift_right` | دالة |
| `سيل_ستدليب_ماث_بيت_كسور` | `cel.stdlib.math_bit_xor` | دالة |
| `سيل_ستدليب_ماث_بيت_نوت` | `cel.stdlib.math_bit_not` | دالة |
| `سيل_ستدليب_ماث_بيت_ور` | `cel.stdlib.math_bit_or` | دالة |
| `سيل_ستدليب_ماث_ترونك` | `cel.stdlib.math_trunc` | دالة |
| `سيل_ستدليب_ماث_جريتيست` | `cel.stdlib.math_greatest` | دالة |
| `سيل_ستدليب_ماث_راوند` | `cel.stdlib.math_round` | دالة |
| `سيل_ستدليب_ماث_سقرت` | `cel.stdlib.math_sqrt` | دالة |
| `سيل_ستدليب_ماث_سيجن` | `cel.stdlib.math_sign` | دالة |
| `سيل_ستدليب_ماث_سيل` | `cel.stdlib.math_ceil` | دالة |
| `سيل_ستدليب_ماث_فلور` | `cel.stdlib.math_floor` | دالة |
| `سيل_ستدليب_ماث_ليست` | `cel.stdlib.math_least` | دالة |
| `سيل_ستدليب_ماث_هل_فينيت` | `cel.stdlib.math_is_finite` | دالة |
| `سيل_ستدليب_ماث_هل_نان` | `cel.stdlib.math_is_nan` | دالة |
| `سيل_ستدليب_ماث_هل_ينف` | `cel.stdlib.math_is_inf` | دالة |
| `سيل_ستدليب_مجموع` | `cel.stdlib.sum_` | دالة |
| `سيل_ستدليب_مميز` | `cel.stdlib.distinct` | دالة |
| `سيل_ستدليب_منطقي` | `cel.stdlib.bool_` | دالة |
| `سيل_ستدليب_وبير_اسي` | `cel.stdlib.upper_ascii` | دالة |
| `سيل_ستدليب_يحتوي` | `cel.stdlib.contains` | دالة |
| `سيل_سيل_كومبيل` | `cel.cel.compile` | دالة |
| `سيل_سيل_يفالوات` | `cel.cel.evaluate` | دالة |
| `سيل_كلي_CEL_فورماتير` | `cel.cli.CELFormatter` | دالة |
| `سيل_كلي_CEL_فورماتير_جلب_ريتش_رينديرابل` | `cel.cli.CELFormatter.get_rich_renderable` | دالة |
| `سيل_كلي_CEL_فورماتير_ديسبلي` | `cel.cli.CELFormatter.display` | دالة |
| `سيل_كلي_CEL_فورماتير_فورمات_نتيجة` | `cel.cli.CELFormatter.format_result` | دالة |
| `سيل_كلي_CEL_ليكسير` | `cel.cli.CELLexer` | دالة |
| `سيل_كلي_CEL_يفالواتور` | `cel.cli.CELEvaluator` | دالة |
| `سيل_كلي_CEL_يفالواتور_جلب_كونتيكست_فارس` | `cel.cli.CELEvaluator.get_context_vars` | دالة |
| `سيل_كلي_CEL_يفالواتور_حدّث_كونتيكست` | `cel.cli.CELEvaluator.update_context` | دالة |
| `سيل_كلي_CEL_يفالواتور_يفالوات` | `cel.cli.CELEvaluator.evaluate` | دالة |
| `سيل_كلي_جلب_فيرسيون` | `cel.cli.get_version` | دالة |
| `سيل_كلي_حمّل_كونتيكست_فروم_ملف` | `cel.cli.load_context_from_file` | دالة |
| `سيل_كلي_فيرسيون_رد_نداء` | `cel.cli.version_callback` | دالة |
| `سيل_كلي_كلي_ينتري` | `cel.cli.cli_entry` | دالة |
| `سيل_كلي_مين` | `cel.cli.main` | دالة |
| `سيل_كلي_يفالوات_يكسبريسيونس_فروم_ملف` | `cel.cli.evaluate_expressions_from_file` | دالة |
| `سيل_كلي_ينتيراكتيف_سيلريبل` | `cel.cli.InteractiveCELREPL` | دالة |
| `سيل_كلي_ينتيراكتيف_سيلريبل_شغّل` | `cel.cli.InteractiveCELREPL.run` | دالة |
