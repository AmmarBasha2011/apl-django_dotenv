# مكتبة django_dotenv للغة APL

مكتبة dotenv للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `dotenv`.

## التثبيت

```
عمار مكتبة تحميل django_dotenv
```

أو من داخل مشروعك:

```apl
استورد dotenv
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `dotenv`، فلازم تكون متسطبة:

```
pip install django-dotenv
```

## الكلمات اللي بتضيفها

**47 عنصراً عربياً** (الدوال: 47، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `دوتينف_بارسير_بارس_بيندينج` | `dotenv.parser.parse_binding` | دالة |
| `دوتينف_بارسير_بارس_تدفق` | `dotenv.parser.parse_stream` | دالة |
| `دوتينف_بارسير_بارس_قيمة` | `dotenv.parser.parse_value` | دالة |
| `دوتينف_بارسير_بارس_مفتاح` | `dotenv.parser.parse_key` | دالة |
| `دوتينف_بارسير_بارس_ونكوتيد_قيمة` | `dotenv.parser.parse_unquoted_value` | دالة |
| `دوتينف_بارسير_بوسيتيون` | `dotenv.parser.Position` | دالة |
| `دوتينف_بارسير_بوسيتيون_ادفانك` | `dotenv.parser.Position.advance` | دالة |
| `دوتينف_بارسير_بوسيتيون_بدء` | `dotenv.parser.Position.start` | دالة |
| `دوتينف_بارسير_بوسيتيون_ضبط` | `dotenv.parser.Position.set` | دالة |
| `دوتينف_بارسير_بيندينج` | `dotenv.parser.Binding` | دالة |
| `دوتينف_بارسير_خطأ` | `dotenv.parser.Error` | دالة |
| `دوتينف_بارسير_ديكود_يسكابيس` | `dotenv.parser.decode_escapes` | دالة |
| `دوتينف_بارسير_ريدير` | `dotenv.parser.Reader` | دالة |
| `دوتينف_بارسير_ريدير_اطّلع` | `dotenv.parser.Reader.peek` | دالة |
| `دوتينف_بارسير_ريدير_اقرأ` | `dotenv.parser.Reader.read` | دالة |
| `دوتينف_بارسير_ريدير_اقرأ_ريجيكس` | `dotenv.parser.Reader.read_regex` | دالة |
| `دوتينف_بارسير_ريدير_جلب_ماركيد` | `dotenv.parser.Reader.get_marked` | دالة |
| `دوتينف_بارسير_ريدير_ضبط_مارك` | `dotenv.parser.Reader.set_mark` | دالة |
| `دوتينف_بارسير_ريدير_يملك_التالي` | `dotenv.parser.Reader.has_next` | دالة |
| `دوتينف_بارسير_ماك_ريجيكس` | `dotenv.parser.make_regex` | دالة |
| `دوتينف_بارسير_وريجينال` | `dotenv.parser.Original` | دالة |
| `دوتينف_جلب_كلي_نص` | `dotenv.get_cli_string` | دالة |
| `دوتينف_حمّل_يبيثون_يكستينسيون` | `dotenv.load_ipython_extension` | دالة |
| `دوتينف_فاريابليس_اتوم` | `dotenv.variables.Atom` | دالة |
| `دوتينف_فاريابليس_اتوم_ريسولف` | `dotenv.variables.Atom.resolve` | دالة |
| `دوتينف_فاريابليس_بارس_فاريابليس` | `dotenv.variables.parse_variables` | دالة |
| `دوتينف_فاريابليس_فاريابل` | `dotenv.variables.Variable` | دالة |
| `دوتينف_فاريابليس_فاريابل_ريسولف` | `dotenv.variables.Variable.resolve` | دالة |
| `دوتينف_فاريابليس_ليتيرال` | `dotenv.variables.Literal` | دالة |
| `دوتينف_فاريابليس_ليتيرال_ريسولف` | `dotenv.variables.Literal.resolve` | دالة |
| `دوتينف_كلي_تدفق_ملف` | `dotenv.cli.stream_file` | دالة |
| `دوتينف_كلي_شغّل_كوماند` | `dotenv.cli.run_command` | دالة |
| `دوتينف_كلي_ينوميرات_ينف` | `dotenv.cli.enumerate_env` | دالة |
| `دوتينف_مين_جد_دوتينف` | `dotenv.main.find_dotenv` | دالة |
| `دوتينف_مين_جلب_مفتاح` | `dotenv.main.get_key` | دالة |
| `دوتينف_مين_حمّل_دوتينف` | `dotenv.main.load_dotenv` | دالة |
| `دوتينف_مين_دوت_ينف` | `dotenv.main.DotEnv` | دالة |
| `دوتينف_مين_دوت_ينف_بارس` | `dotenv.main.DotEnv.parse` | دالة |
| `دوتينف_مين_دوت_ينف_جلب` | `dotenv.main.DotEnv.get` | دالة |
| `دوتينف_مين_دوت_ينف_ضبط_اس_ينفيرونمينت_فاريابليس` | `dotenv.main.DotEnv.set_as_environment_variables` | دالة |
| `دوتينف_مين_دوت_ينف_قاموس` | `dotenv.main.DotEnv.dict` | دالة |
| `دوتينف_مين_دوتينف_قيم` | `dotenv.main.dotenv_values` | دالة |
| `دوتينف_مين_ريسولف_فاريابليس` | `dotenv.main.resolve_variables` | دالة |
| `دوتينف_مين_ريوريت` | `dotenv.main.rewrite` | دالة |
| `دوتينف_مين_ضبط_مفتاح` | `dotenv.main.set_key` | دالة |
| `دوتينف_مين_ونسيت_مفتاح` | `dotenv.main.unset_key` | دالة |
| `دوتينف_مين_ويث_وارن_فور_ينفاليد_أسطر` | `dotenv.main.with_warn_for_invalid_lines` | دالة |
