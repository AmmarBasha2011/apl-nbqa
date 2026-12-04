# مكتبة nbqa للغة APL

مكتبة nbqa للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `nbqa`.

## التثبيت

```
عمار مكتبة تحميل nbqa
```

أو من داخل مشروعك:

```apl
استورد nbqa
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `nbqa`، فلازم تكون متسطبة:

```
pip install nbqa
```

## الكلمات اللي بتضيفها

**41 عنصراً عربياً** (الدوال: 24، الثوابت: 17).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `نبقا_إعداد_إعداد_جلب_افتراضي_إعداد` | `nbqa.config.config.get_default_config` | دالة |
| `نبقا_إعداد_إعداد_كونفيجس` | `nbqa.config.config.Configs` | دالة |
| `نبقا_اوتبوت_بارسير_اوتبوت` | `nbqa.output_parser.Output` | دالة |
| `نبقا_اوتبوت_بارسير_طبّق_بيثون_سطر_إلى_نب_أسطر` | `nbqa.output_parser.map_python_line_to_nb_lines` | دالة |
| `نبقا_ريبلاك_ساورك_ديف` | `nbqa.replace_source.diff` | دالة |
| `نبقا_ريبلاك_ساورك_موتات` | `nbqa.replace_source.mutate` | دالة |
| `نبقا_ساف_كود_ساورك_بر_مين` | `nbqa.save_code_source.pre_main` | دالة |
| `نبقا_ساف_كود_ساورك_فهرس` | `nbqa.save_code_source.Index` | دالة |
| `نبقا_ساف_كود_ساورك_مين` | `nbqa.save_code_source.main` | دالة |
| `نبقا_ساف_ماركدون_ساورك_فهرس` | `nbqa.save_markdown_source.Index` | دالة |
| `نبقا_ساف_ماركدون_ساورك_مين` | `nbqa.save_markdown_source.main` | دالة |
| `نبقا_كمدلين_CLI_ارجس` | `nbqa.cmdline.CLIArgs` | دالة |
| `نبقا_كمدلين_CLI_ارجس_بارس_ارجس` | `nbqa.cmdline.CLIArgs.parse_args` | دالة |
| `نبقا_مسار_وتيلس_احذف_بريفيكس` | `nbqa.path_utils.remove_prefix` | دالة |
| `نبقا_مسار_وتيلس_احذف_سوفيكس` | `nbqa.path_utils.remove_suffix` | دالة |
| `نبقا_مسار_وتيلس_اقرأ_نوتيبوك` | `nbqa.path_utils.read_notebook` | دالة |
| `نبقا_مسار_وتيلس_جلب_ريلاتيف_اند_ابسولوت_باثس` | `nbqa.path_utils.get_relative_and_absolute_paths` | دالة |
| `نبقا_نوتيبوك_معلومات_نوتيبوك_معلومات` | `nbqa.notebook_info.NotebookInfo` | دالة |
| `نبقا_هاندل_ماجيكس_سيل_ماجيك_فيندير` | `nbqa.handle_magics.CellMagicFinder` | دالة |
| `نبقا_هاندل_ماجيكس_سيل_ماجيك_فيندير_فيسيت_استدعاء` | `nbqa.handle_magics.CellMagicFinder.visit_Call` | دالة |
| `نبقا_هاندل_ماجيكس_فيسيتور` | `nbqa.handle_magics.Visitor` | دالة |
| `نبقا_هاندل_ماجيكس_فيسيتور_فيسيت_اسيجن` | `nbqa.handle_magics.Visitor.visit_Assign` | دالة |
| `نبقا_هاندل_ماجيكس_فيسيتور_فيسيت_يكسبر` | `nbqa.handle_magics.Visitor.visit_Expr` | دالة |
| `نبقا_هاندل_ماجيكس_ماجيك_هاندلير` | `nbqa.handle_magics.MagicHandler` | دالة |
| `نبقا_إعداد_إعداد_TYPE_تشيكينج` | `nbqa.config.config.TYPE_CHECKING` | ثابت |
| `نبقا_ريبلاك_ساورك_BOLD` | `nbqa.replace_source.BOLD` | ثابت |
| `نبقا_ريبلاك_ساورك_CODE_سيباراتور` | `nbqa.replace_source.CODE_SEPARATOR` | ثابت |
| `نبقا_ريبلاك_ساورك_RESET` | `nbqa.replace_source.RESET` | ثابت |
| `نبقا_ريبلاك_ساورك_ماركدون_سيباراتور` | `nbqa.replace_source.MARKDOWN_SEPARATOR` | ثابت |
| `نبقا_ساف_كود_ساورك_CODE_سيباراتور` | `nbqa.save_code_source.CODE_SEPARATOR` | ثابت |
| `نبقا_ساف_كود_ساورك_نيولين` | `nbqa.save_code_source.NEWLINE` | ثابت |
| `نبقا_ساف_ماركدون_ساورك_ماركدون_سيباراتور` | `nbqa.save_markdown_source.MARKDOWN_SEPARATOR` | ثابت |
| `نبقا_كمدلين_BOLD` | `nbqa.cmdline.BOLD` | ثابت |
| `نبقا_كمدلين_DOCS_URL` | `nbqa.cmdline.DOCS_URL` | ثابت |
| `نبقا_كمدلين_RESET` | `nbqa.cmdline.RESET` | ثابت |
| `نبقا_كمدلين_USAGE_MSG` | `nbqa.cmdline.USAGE_MSG` | ثابت |
| `نبقا_كمدلين_كونفيجوراتيون_URL` | `nbqa.cmdline.CONFIGURATION_URL` | ثابت |
| `نبقا_نص_BOLD` | `nbqa.text.BOLD` | ثابت |
| `نبقا_نص_GREEN` | `nbqa.text.GREEN` | ثابت |
| `نبقا_نص_RED` | `nbqa.text.RED` | ثابت |
| `نبقا_نص_RESET` | `nbqa.text.RESET` | ثابت |
