# مكتبة paramtools للغة APL

مكتبة paramtools للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `paramtools`.

## التثبيت

```
عمار مكتبة تحميل paramtools
```

أو من داخل مشروعك:

```apl
استورد paramtools
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `paramtools`، فلازم تكون متسطبة:

```
pip install paramtools
```

## الكلمات اللي بتضيفها

**159 عنصراً عربياً** (الدوال: 158، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بارامتولس_باراميتيرس_باراميتير_شريحة` | `paramtools.parameters.ParameterSlice` | دالة |
| `بارامتولس_باراميتيرس_باراميتيرس` | `paramtools.parameters.Parameters` | دالة |
| `بارامتولس_باراميتيرس_باراميتيرس_إلى_اري` | `paramtools.parameters.Parameters.to_array` | دالة |
| `بارامتولس_باراميتيرس_باراميتيرس_إلى_قاموس` | `paramtools.parameters.Parameters.to_dict` | دالة |
| `بارامتولس_باراميتيرس_باراميتيرس_احذف` | `paramtools.parameters.Parameters.delete` | دالة |
| `بارامتولس_باراميتيرس_باراميتيرس_ادجوست` | `paramtools.parameters.Parameters.adjust` | دالة |
| `بارامتولس_باراميتيرس_باراميتيرس_اقرأ_بارامس` | `paramtools.parameters.Parameters.read_params` | دالة |
| `بارامتولس_باراميتيرس_باراميتيرس_امسح_حالة` | `paramtools.parameters.Parameters.clear_state` | دالة |
| `بارامتولس_باراميتيرس_باراميتيرس_بارس_لابيلس` | `paramtools.parameters.Parameters.parse_labels` | دالة |
| `بارامتولس_باراميتيرس_باراميتيرس_ترانساكتيون` | `paramtools.parameters.Parameters.transaction` | دالة |
| `بارامتولس_باراميتيرس_باراميتيرس_جلب_ديفاولتس` | `paramtools.parameters.Parameters.get_defaults` | دالة |
| `بارامتولس_باراميتيرس_باراميتيرس_جلب_فهرس_معدل` | `paramtools.parameters.Parameters.get_index_rate` | دالة |
| `بارامتولس_باراميتيرس_باراميتيرس_رتّب_قيم` | `paramtools.parameters.Parameters.sort_values` | دالة |
| `بارامتولس_باراميتيرس_باراميتيرس_سبيسيفيكاتيون` | `paramtools.parameters.Parameters.specification` | دالة |
| `بارامتولس_باراميتيرس_باراميتيرس_سيليكت_جت` | `paramtools.parameters.Parameters.select_gt` | دالة |
| `بارامتولس_باراميتيرس_باراميتيرس_سيليكت_جت_2` | `paramtools.parameters.Parameters.select_gte` | دالة |
| `بارامتولس_باراميتيرس_باراميتيرس_سيليكت_لت` | `paramtools.parameters.Parameters.select_lt` | دالة |
| `بارامتولس_باراميتيرس_باراميتيرس_سيليكت_لت_2` | `paramtools.parameters.Parameters.select_lte` | دالة |
| `بارامتولس_باراميتيرس_باراميتيرس_سيليكت_ني` | `paramtools.parameters.Parameters.select_ne` | دالة |
| `بارامتولس_باراميتيرس_باراميتيرس_سيليكت_يق` | `paramtools.parameters.Parameters.select_eq` | دالة |
| `بارامتولس_باراميتيرس_باراميتيرس_ضبط_حالة` | `paramtools.parameters.Parameters.set_state` | دالة |
| `بارامتولس_باراميتيرس_باراميتيرس_عرض_حالة` | `paramtools.parameters.Parameters.view_state` | دالة |
| `بارامتولس_باراميتيرس_باراميتيرس_عناصر` | `paramtools.parameters.Parameters.items` | دالة |
| `بارامتولس_باراميتيرس_باراميتيرس_فاليدات` | `paramtools.parameters.Parameters.validate` | دالة |
| `بارامتولس_باراميتيرس_باراميتيرس_فروم_اري` | `paramtools.parameters.Parameters.from_array` | دالة |
| `بارامتولس_باراميتيرس_باراميتيرس_فرّغ` | `paramtools.parameters.Parameters.dump` | دالة |
| `بارامتولس_باراميتيرس_باراميتيرس_مدّد` | `paramtools.parameters.Parameters.extend` | دالة |
| `بارامتولس_باراميتيرس_باراميتيرس_مدّد_فونك` | `paramtools.parameters.Parameters.extend_func` | دالة |
| `بارامتولس_باراميتيرس_باراميتيرس_مفاتيح` | `paramtools.parameters.Parameters.keys` | دالة |
| `بارامتولس_ستشيما_أساس_بارام_ستشيما` | `paramtools.schema.BaseParamSchema` | دالة |
| `بارامتولس_ستشيما_أساس_فاليداتور_ستشيما` | `paramtools.schema.BaseValidatorSchema` | دالة |
| `بارامتولس_ستشيما_أساس_فاليداتور_ستشيما_حمّل` | `paramtools.schema.BaseValidatorSchema.load` | دالة |
| `بارامتولس_ستشيما_أساس_فاليداتور_ستشيما_فاليدات_بارام` | `paramtools.schema.BaseValidatorSchema.validate_param` | دالة |
| `بارامتولس_ستشيما_أساس_فاليداتور_ستشيما_فاليدات_بارامس` | `paramtools.schema.BaseValidatorSchema.validate_params` | دالة |
| `بارامتولس_ستشيما_أساس_فاليداتور_ستشيما_فاليدات_فقط` | `paramtools.schema.BaseValidatorSchema.validate_only` | دالة |
| `بارامتولس_ستشيما_أساس_فاليداتور_ستشيما_فاليداتورس` | `paramtools.schema.BaseValidatorSchema.validators` | دالة |
| `بارامتولس_ستشيما_أساس_فاليداتور_ستشيما_فيلد` | `paramtools.schema.BaseValidatorSchema.field` | دالة |
| `بارامتولس_ستشيما_أساس_فاليداتور_ستشيما_فيلد_دالة_مفتاح` | `paramtools.schema.BaseValidatorSchema.field_keyfunc` | دالة |
| `بارامتولس_ستشيما_بارتيال_فيلد` | `paramtools.schema.PartialField` | دالة |
| `بارامتولس_ستشيما_تشويك_ستشيما` | `paramtools.schema.ChoiceSchema` | دالة |
| `بارامتولس_ستشيما_جلب_بارام_ستشيما` | `paramtools.schema.get_param_schema` | دالة |
| `بارامتولس_ستشيما_جلب_نوع` | `paramtools.schema.get_type` | دالة |
| `بارامتولس_ستشيما_ريجيستير_كوستوم_نوع` | `paramtools.schema.register_custom_type` | دالة |
| `بارامتولس_ستشيما_فاكتوري_ستشيما_فاكتوري` | `paramtools.schema_factory.SchemaFactory` | دالة |
| `بارامتولس_ستشيما_فاكتوري_ستشيما_فاكتوري_ستشيماس` | `paramtools.schema_factory.SchemaFactory.schemas` | دالة |
| `بارامتولس_ستشيما_قيمة_فاليداتور_ستشيما` | `paramtools.schema.ValueValidatorSchema` | دالة |
| `بارامتولس_ستشيما_قيمة_وبجيكت` | `paramtools.schema.ValueObject` | دالة |
| `بارامتولس_ستشيما_لابيل_ستشيما` | `paramtools.schema.LabelSchema` | دالة |
| `بارامتولس_ستشيما_ماك_اديتيونال_ميمبيرس` | `paramtools.schema.make_additional_members` | دالة |
| `بارامتولس_ستشيما_ماك_ستشيما` | `paramtools.schema.make_schema` | دالة |
| `بارامتولس_ستشيما_مدى_ستشيما` | `paramtools.schema.RangeSchema` | دالة |
| `بارامتولس_ستشيما_هل_ستشيما` | `paramtools.schema.IsSchema` | دالة |
| `بارامتولس_ستشيما_هل_ستشيما_جوست_واحد` | `paramtools.schema.IsSchema.just_one` | دالة |
| `بارامتولس_ستشيما_هل_فيلد_كلاس_ليك` | `paramtools.schema.is_field_class_like` | دالة |
| `بارامتولس_ستشيما_هل_فيلد_ينستانك_ليك` | `paramtools.schema.is_field_instance_like` | دالة |
| `بارامتولس_ستشيما_وبيراتورس_ستشيما` | `paramtools.schema.OperatorsSchema` | دالة |
| `بارامتولس_ستشيما_وهين_ستشيما` | `paramtools.schema.WhenSchema` | دالة |
| `بارامتولس_ستشيما_يمبتي_ستشيما` | `paramtools.schema.EmptySchema` | دالة |
| `بارامتولس_قيم_اتحاد` | `paramtools.values.union` | دالة |
| `بارامتولس_قيم_افتراضي_كمب_فونك` | `paramtools.values.default_cmp_func` | دالة |
| `بارامتولس_قيم_تقاطع` | `paramtools.values.intersection` | دالة |
| `بارامتولس_قيم_شريحة` | `paramtools.values.Slice` | دالة |
| `بارامتولس_قيم_قيم` | `paramtools.values.Values` | دالة |
| `بارامتولس_قيم_قيم_أضف` | `paramtools.values.Values.add` | دالة |
| `بارامتولس_قيم_قيم_احذف` | `paramtools.values.Values.delete` | دالة |
| `بارامتولس_قيم_قيم_بويلد_سكلس` | `paramtools.values.Values.build_skls` | دالة |
| `بارامتولس_قيم_قيم_جت` | `paramtools.values.Values.gt` | دالة |
| `بارامتولس_قيم_قيم_جت_2` | `paramtools.values.Values.gte` | دالة |
| `بارامتولس_قيم_قيم_جلب_دالة_مفتاح` | `paramtools.values.Values.get_keyfunc` | دالة |
| `بارامتولس_قيم_قيم_حدّث_سكلس` | `paramtools.values.Values.update_skls` | دالة |
| `بارامتولس_قيم_قيم_لت` | `paramtools.values.Values.lt` | دالة |
| `بارامتولس_قيم_قيم_لت_2` | `paramtools.values.Values.lte` | دالة |
| `بارامتولس_قيم_قيم_ميسينج` | `paramtools.values.Values.missing` | دالة |
| `بارامتولس_قيم_قيم_ني` | `paramtools.values.Values.ne` | دالة |
| `بارامتولس_قيم_قيم_يسين` | `paramtools.values.Values.isin` | دالة |
| `بارامتولس_قيم_قيم_يق` | `paramtools.values.Values.eq` | دالة |
| `بارامتولس_قيم_قيمة_أساس` | `paramtools.values.ValueBase` | دالة |
| `بارامتولس_قيم_قيمة_أساس_جت` | `paramtools.values.ValueBase.gt` | دالة |
| `بارامتولس_قيم_قيمة_أساس_جت_2` | `paramtools.values.ValueBase.gte` | دالة |
| `بارامتولس_قيم_قيمة_أساس_لت` | `paramtools.values.ValueBase.lt` | دالة |
| `بارامتولس_قيم_قيمة_أساس_لت_2` | `paramtools.values.ValueBase.lte` | دالة |
| `بارامتولس_قيم_قيمة_أساس_ني` | `paramtools.values.ValueBase.ne` | دالة |
| `بارامتولس_قيم_قيمة_أساس_يسين` | `paramtools.values.ValueBase.isin` | دالة |
| `بارامتولس_قيم_قيمة_أساس_يق` | `paramtools.values.ValueBase.eq` | دالة |
| `بارامتولس_قيم_قيمة_عنصر` | `paramtools.values.ValueItem` | دالة |
| `بارامتولس_قيم_كويري_نتيجة` | `paramtools.values.QueryResult` | دالة |
| `بارامتولس_قيم_كويري_نتيجة_احذف` | `paramtools.values.QueryResult.delete` | دالة |
| `بارامتولس_قيم_كويري_نتيجة_اس_قيم` | `paramtools.values.QueryResult.as_values` | دالة |
| `بارامتولس_قيم_كويري_نتيجة_توليست` | `paramtools.values.QueryResult.tolist` | دالة |
| `بارامتولس_قيم_كويري_نتيجة_جت` | `paramtools.values.QueryResult.gt` | دالة |
| `بارامتولس_قيم_كويري_نتيجة_جت_2` | `paramtools.values.QueryResult.gte` | دالة |
| `بارامتولس_قيم_كويري_نتيجة_لت` | `paramtools.values.QueryResult.lt` | دالة |
| `بارامتولس_قيم_كويري_نتيجة_لت_2` | `paramtools.values.QueryResult.lte` | دالة |
| `بارامتولس_قيم_كويري_نتيجة_ني` | `paramtools.values.QueryResult.ne` | دالة |
| `بارامتولس_قيم_كويري_نتيجة_يسين` | `paramtools.values.QueryResult.isin` | دالة |
| `بارامتولس_قيم_كويري_نتيجة_يق` | `paramtools.values.QueryResult.eq` | دالة |
| `بارامتولس_كونتريب_فاليدات_تاريخ_مدى` | `paramtools.contrib.validate.DateRange` | دالة |
| `بارامتولس_كونتريب_فاليدات_تاريخ_مدى_جريد` | `paramtools.contrib.validate.DateRange.grid` | دالة |
| `بارامتولس_كونتريب_فاليدات_تاريخ_مدى_ساف_ديسيرياليز` | `paramtools.contrib.validate.DateRange.safe_deserialize` | دالة |
| `بارامتولس_كونتريب_فاليدات_فاليداتيون_خطأ` | `paramtools.contrib.validate.ValidationError` | دالة |
| `بارامتولس_كونتريب_فاليدات_مدى` | `paramtools.contrib.validate.Range` | دالة |
| `بارامتولس_كونتريب_فاليدات_مدى_جريد` | `paramtools.contrib.validate.Range.grid` | دالة |
| `بارامتولس_كونتريب_فاليدات_مدى_فاليدات_قيمة_وبجيكتس` | `paramtools.contrib.validate.Range.validate_value_objects` | دالة |
| `بارامتولس_كونتريب_فاليدات_مدى_كمب_فونكس` | `paramtools.contrib.validate.Range.cmp_funcs` | دالة |
| `بارامتولس_كونتريب_فاليدات_واحد_من` | `paramtools.contrib.validate.OneOf` | دالة |
| `بارامتولس_كونتريب_فاليدات_واحد_من_جريد` | `paramtools.contrib.validate.OneOf.grid` | دالة |
| `بارامتولس_كونتريب_فاليدات_واحد_من_كمب_فونكس` | `paramtools.contrib.validate.OneOf.cmp_funcs` | دالة |
| `بارامتولس_كونتريب_فاليدات_وهين` | `paramtools.contrib.validate.When` | دالة |
| `بارامتولس_كونتريب_فاليدات_وهين_ابلي_فاليداتور` | `paramtools.contrib.validate.When.apply_validator` | دالة |
| `بارامتولس_كونتريب_فاليدات_وهين_جريد` | `paramtools.contrib.validate.When.grid` | دالة |
| `بارامتولس_كونتريب_فاليدات_وهين_كمب_فونكس` | `paramtools.contrib.validate.When.cmp_funcs` | دالة |
| `بارامتولس_كونتريب_فاليدات_وهين_يفالوات_هل_قيمة` | `paramtools.contrib.validate.When.evaluate_is_value` | دالة |
| `بارامتولس_كونتريب_فيلدس_بولين` | `paramtools.contrib.fields.Boolean` | دالة |
| `بارامتولس_كونتريب_فيلدس_تاريخ` | `paramtools.contrib.fields.Date` | دالة |
| `بارامتولس_كونتريب_فيلدس_صحيح_64` | `paramtools.contrib.fields.Int64` | دالة |
| `بارامتولس_كونتريب_فيلدس_عشري` | `paramtools.contrib.fields.Float` | دالة |
| `بارامتولس_كونتريب_فيلدس_عشري_64` | `paramtools.contrib.fields.Float64` | دالة |
| `بارامتولس_كونتريب_فيلدس_منطقي` | `paramtools.contrib.fields.Bool_` | دالة |
| `بارامتولس_كونتريب_فيلدس_ميش_فيلد_ميكسين` | `paramtools.contrib.fields.MeshFieldMixin` | دالة |
| `بارامتولس_كونتريب_فيلدس_ميش_فيلد_ميكسين_جريد` | `paramtools.contrib.fields.MeshFieldMixin.grid` | دالة |
| `بارامتولس_كونتريب_فيلدس_ميش_فيلد_ميكسين_كمب_فونكس` | `paramtools.contrib.fields.MeshFieldMixin.cmp_funcs` | دالة |
| `بارامتولس_كونتريب_فيلدس_نص` | `paramtools.contrib.fields.Str` | دالة |
| `بارامتولس_كونتريب_فيلدس_نوم_بي_سيرياليز_ميكسين` | `paramtools.contrib.fields.NumPySerializeMixin` | دالة |
| `بارامتولس_كونتريب_فيلدس_نوم_بي_سيرياليز_ميكسين_كمب_فونكس` | `paramtools.contrib.fields.NumPySerializeMixin.cmp_funcs` | دالة |
| `بارامتولس_كونتريب_فيلدس_نيستيد` | `paramtools.contrib.fields.Nested` | دالة |
| `بارامتولس_كونتريب_فيلدس_نيستيد_جسون_كمب_فونك` | `paramtools.contrib.fields.Nested.json_cmp_func` | دالة |
| `بارامتولس_كونتريب_فيلدس_نيستيد_كمب_فونكس` | `paramtools.contrib.fields.Nested.cmp_funcs` | دالة |
| `بارامتولس_كونتريب_فيلدس_ينتيجير` | `paramtools.contrib.fields.Integer` | دالة |
| `بارامتولس_مرتب_مفتاح_قائمة_مرتب_مفتاح_قائمة` | `paramtools.sorted_key_list.SortedKeyList` | دالة |
| `بارامتولس_مرتب_مفتاح_قائمة_مرتب_مفتاح_قائمة_أضف` | `paramtools.sorted_key_list.SortedKeyList.add` | دالة |
| `بارامتولس_مرتب_مفتاح_قائمة_مرتب_مفتاح_قائمة_استثناء` | `paramtools.sorted_key_list.SortedKeyListException` | دالة |
| `بارامتولس_مرتب_مفتاح_قائمة_مرتب_مفتاح_قائمة_جت` | `paramtools.sorted_key_list.SortedKeyList.gt` | دالة |
| `بارامتولس_مرتب_مفتاح_قائمة_مرتب_مفتاح_قائمة_جت_2` | `paramtools.sorted_key_list.SortedKeyList.gte` | دالة |
| `بارامتولس_مرتب_مفتاح_قائمة_مرتب_مفتاح_قائمة_لت` | `paramtools.sorted_key_list.SortedKeyList.lt` | دالة |
| `بارامتولس_مرتب_مفتاح_قائمة_مرتب_مفتاح_قائمة_لت_2` | `paramtools.sorted_key_list.SortedKeyList.lte` | دالة |
| `بارامتولس_مرتب_مفتاح_قائمة_مرتب_مفتاح_قائمة_نتيجة` | `paramtools.sorted_key_list.SortedKeyListResult` | دالة |
| `بارامتولس_مرتب_مفتاح_قائمة_مرتب_مفتاح_قائمة_ني` | `paramtools.sorted_key_list.SortedKeyList.ne` | دالة |
| `بارامتولس_مرتب_مفتاح_قائمة_مرتب_مفتاح_قائمة_يق` | `paramtools.sorted_key_list.SortedKeyList.eq` | دالة |
| `بارامتولس_وتيلس_احذف_كومينتس` | `paramtools.utils.remove_comments` | دالة |
| `بارامتولس_وتيلس_اقرأ_جسون` | `paramtools.utils.read_json` | دالة |
| `بارامتولس_وتيلس_جريد_رتّب` | `paramtools.utils.grid_sort` | دالة |
| `بارامتولس_وتيلس_جلب_ليفيس` | `paramtools.utils.get_leaves` | دالة |
| `بارامتولس_وتيلس_جلب_يكسامبل_باثس` | `paramtools.utils.get_example_paths` | دالة |
| `بارامتولس_وتيلس_رافيل` | `paramtools.utils.ravel` | دالة |
| `بارامتولس_وتيلس_صفّي_لابيلس` | `paramtools.utils.filter_labels` | دالة |
| `بارامتولس_وتيلس_كونسيستينت_لابيلس` | `paramtools.utils.consistent_labels` | دالة |
| `بارامتولس_وتيلس_ليف_جيتير` | `paramtools.utils.LeafGetter` | دالة |
| `بارامتولس_وتيلس_ليف_جيتير_جلب` | `paramtools.utils.LeafGetter.get` | دالة |
| `بارامتولس_وتيلس_ماك_لابيل_نص` | `paramtools.utils.make_label_str` | دالة |
| `بارامتولس_وتيلس_هاشابل_قيمة_وبجيكت` | `paramtools.utils.hashable_value_object` | دالة |
| `بارامتولس_وتيلس_ينسور_قيمة_وبجيكت` | `paramtools.utils.ensure_value_object` | دالة |
| `بارامتولس_يكسيبتيونس_بارام_تولس_خطأ` | `paramtools.exceptions.ParamToolsError` | دالة |
| `بارامتولس_يكسيبتيونس_باراميتير_اسم_كوليسيون_استثناء` | `paramtools.exceptions.ParameterNameCollisionException` | دالة |
| `بارامتولس_يكسيبتيونس_باراميتير_حدّث_استثناء` | `paramtools.exceptions.ParameterUpdateException` | دالة |
| `بارامتولس_يكسيبتيونس_سبارس_قيمة_وبجيكتس_استثناء` | `paramtools.exceptions.SparseValueObjectsException` | دالة |
| `بارامتولس_يكسيبتيونس_فاليداتيون_خطأ` | `paramtools.exceptions.ValidationError` | دالة |
| `بارامتولس_يكسيبتيونس_ونكنون_نوع_استثناء` | `paramtools.exceptions.UnknownTypeException` | دالة |
| `بارامتولس_يكسيبتيونس_ينكونسيستينت_لابيلس_استثناء` | `paramtools.exceptions.InconsistentLabelsException` | دالة |
| `بارامتولس_ستشيما_ريسيونكنونوبتيون` | `paramtools.schema.RAISEUNKNOWNOPTION` | ثابت |
