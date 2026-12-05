"""مولّد تلقائياً — مكتبة paramtools لـ APL.

مكتبة paramtools للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية paramtools، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PARAMTOOLS_FUNCS = {
    "بارامتولس_باراميتيرس_باراميتير_شريحة": "paramtools.parameters.ParameterSlice",
    "بارامتولس_باراميتيرس_باراميتيرس": "paramtools.parameters.Parameters",
    "بارامتولس_باراميتيرس_باراميتيرس_إلى_اري": "paramtools.parameters.Parameters.to_array",
    "بارامتولس_باراميتيرس_باراميتيرس_إلى_قاموس": "paramtools.parameters.Parameters.to_dict",
    "بارامتولس_باراميتيرس_باراميتيرس_احذف": "paramtools.parameters.Parameters.delete",
    "بارامتولس_باراميتيرس_باراميتيرس_ادجوست": "paramtools.parameters.Parameters.adjust",
    "بارامتولس_باراميتيرس_باراميتيرس_اقرأ_بارامس": "paramtools.parameters.Parameters.read_params",
    "بارامتولس_باراميتيرس_باراميتيرس_امسح_حالة": "paramtools.parameters.Parameters.clear_state",
    "بارامتولس_باراميتيرس_باراميتيرس_بارس_لابيلس": "paramtools.parameters.Parameters.parse_labels",
    "بارامتولس_باراميتيرس_باراميتيرس_ترانساكتيون": "paramtools.parameters.Parameters.transaction",
    "بارامتولس_باراميتيرس_باراميتيرس_جلب_ديفاولتس": "paramtools.parameters.Parameters.get_defaults",
    "بارامتولس_باراميتيرس_باراميتيرس_جلب_فهرس_معدل": "paramtools.parameters.Parameters.get_index_rate",
    "بارامتولس_باراميتيرس_باراميتيرس_رتّب_قيم": "paramtools.parameters.Parameters.sort_values",
    "بارامتولس_باراميتيرس_باراميتيرس_سبيسيفيكاتيون": "paramtools.parameters.Parameters.specification",
    "بارامتولس_باراميتيرس_باراميتيرس_سيليكت_جت": "paramtools.parameters.Parameters.select_gt",
    "بارامتولس_باراميتيرس_باراميتيرس_سيليكت_جت_2": "paramtools.parameters.Parameters.select_gte",
    "بارامتولس_باراميتيرس_باراميتيرس_سيليكت_لت": "paramtools.parameters.Parameters.select_lt",
    "بارامتولس_باراميتيرس_باراميتيرس_سيليكت_لت_2": "paramtools.parameters.Parameters.select_lte",
    "بارامتولس_باراميتيرس_باراميتيرس_سيليكت_ني": "paramtools.parameters.Parameters.select_ne",
    "بارامتولس_باراميتيرس_باراميتيرس_سيليكت_يق": "paramtools.parameters.Parameters.select_eq",
    "بارامتولس_باراميتيرس_باراميتيرس_ضبط_حالة": "paramtools.parameters.Parameters.set_state",
    "بارامتولس_باراميتيرس_باراميتيرس_عرض_حالة": "paramtools.parameters.Parameters.view_state",
    "بارامتولس_باراميتيرس_باراميتيرس_عناصر": "paramtools.parameters.Parameters.items",
    "بارامتولس_باراميتيرس_باراميتيرس_فاليدات": "paramtools.parameters.Parameters.validate",
    "بارامتولس_باراميتيرس_باراميتيرس_فروم_اري": "paramtools.parameters.Parameters.from_array",
    "بارامتولس_باراميتيرس_باراميتيرس_فرّغ": "paramtools.parameters.Parameters.dump",
    "بارامتولس_باراميتيرس_باراميتيرس_مدّد": "paramtools.parameters.Parameters.extend",
    "بارامتولس_باراميتيرس_باراميتيرس_مدّد_فونك": "paramtools.parameters.Parameters.extend_func",
    "بارامتولس_باراميتيرس_باراميتيرس_مفاتيح": "paramtools.parameters.Parameters.keys",
    "بارامتولس_ستشيما_أساس_بارام_ستشيما": "paramtools.schema.BaseParamSchema",
    "بارامتولس_ستشيما_أساس_فاليداتور_ستشيما": "paramtools.schema.BaseValidatorSchema",
    "بارامتولس_ستشيما_أساس_فاليداتور_ستشيما_حمّل": "paramtools.schema.BaseValidatorSchema.load",
    "بارامتولس_ستشيما_أساس_فاليداتور_ستشيما_فاليدات_بارام": "paramtools.schema.BaseValidatorSchema.validate_param",
    "بارامتولس_ستشيما_أساس_فاليداتور_ستشيما_فاليدات_بارامس": "paramtools.schema.BaseValidatorSchema.validate_params",
    "بارامتولس_ستشيما_أساس_فاليداتور_ستشيما_فاليدات_فقط": "paramtools.schema.BaseValidatorSchema.validate_only",
    "بارامتولس_ستشيما_أساس_فاليداتور_ستشيما_فاليداتورس": "paramtools.schema.BaseValidatorSchema.validators",
    "بارامتولس_ستشيما_أساس_فاليداتور_ستشيما_فيلد": "paramtools.schema.BaseValidatorSchema.field",
    "بارامتولس_ستشيما_أساس_فاليداتور_ستشيما_فيلد_دالة_مفتاح": "paramtools.schema.BaseValidatorSchema.field_keyfunc",
    "بارامتولس_ستشيما_بارتيال_فيلد": "paramtools.schema.PartialField",
    "بارامتولس_ستشيما_تشويك_ستشيما": "paramtools.schema.ChoiceSchema",
    "بارامتولس_ستشيما_جلب_بارام_ستشيما": "paramtools.schema.get_param_schema",
    "بارامتولس_ستشيما_جلب_نوع": "paramtools.schema.get_type",
    "بارامتولس_ستشيما_ريجيستير_كوستوم_نوع": "paramtools.schema.register_custom_type",
    "بارامتولس_ستشيما_فاكتوري_ستشيما_فاكتوري": "paramtools.schema_factory.SchemaFactory",
    "بارامتولس_ستشيما_فاكتوري_ستشيما_فاكتوري_ستشيماس": "paramtools.schema_factory.SchemaFactory.schemas",
    "بارامتولس_ستشيما_قيمة_فاليداتور_ستشيما": "paramtools.schema.ValueValidatorSchema",
    "بارامتولس_ستشيما_قيمة_وبجيكت": "paramtools.schema.ValueObject",
    "بارامتولس_ستشيما_لابيل_ستشيما": "paramtools.schema.LabelSchema",
    "بارامتولس_ستشيما_ماك_اديتيونال_ميمبيرس": "paramtools.schema.make_additional_members",
    "بارامتولس_ستشيما_ماك_ستشيما": "paramtools.schema.make_schema",
    "بارامتولس_ستشيما_مدى_ستشيما": "paramtools.schema.RangeSchema",
    "بارامتولس_ستشيما_هل_ستشيما": "paramtools.schema.IsSchema",
    "بارامتولس_ستشيما_هل_ستشيما_جوست_واحد": "paramtools.schema.IsSchema.just_one",
    "بارامتولس_ستشيما_هل_فيلد_كلاس_ليك": "paramtools.schema.is_field_class_like",
    "بارامتولس_ستشيما_هل_فيلد_ينستانك_ليك": "paramtools.schema.is_field_instance_like",
    "بارامتولس_ستشيما_وبيراتورس_ستشيما": "paramtools.schema.OperatorsSchema",
    "بارامتولس_ستشيما_وهين_ستشيما": "paramtools.schema.WhenSchema",
    "بارامتولس_ستشيما_يمبتي_ستشيما": "paramtools.schema.EmptySchema",
    "بارامتولس_قيم_اتحاد": "paramtools.values.union",
    "بارامتولس_قيم_افتراضي_كمب_فونك": "paramtools.values.default_cmp_func",
    "بارامتولس_قيم_تقاطع": "paramtools.values.intersection",
    "بارامتولس_قيم_شريحة": "paramtools.values.Slice",
    "بارامتولس_قيم_قيم": "paramtools.values.Values",
    "بارامتولس_قيم_قيم_أضف": "paramtools.values.Values.add",
    "بارامتولس_قيم_قيم_احذف": "paramtools.values.Values.delete",
    "بارامتولس_قيم_قيم_بويلد_سكلس": "paramtools.values.Values.build_skls",
    "بارامتولس_قيم_قيم_جت": "paramtools.values.Values.gt",
    "بارامتولس_قيم_قيم_جت_2": "paramtools.values.Values.gte",
    "بارامتولس_قيم_قيم_جلب_دالة_مفتاح": "paramtools.values.Values.get_keyfunc",
    "بارامتولس_قيم_قيم_حدّث_سكلس": "paramtools.values.Values.update_skls",
    "بارامتولس_قيم_قيم_لت": "paramtools.values.Values.lt",
    "بارامتولس_قيم_قيم_لت_2": "paramtools.values.Values.lte",
    "بارامتولس_قيم_قيم_ميسينج": "paramtools.values.Values.missing",
    "بارامتولس_قيم_قيم_ني": "paramtools.values.Values.ne",
    "بارامتولس_قيم_قيم_يسين": "paramtools.values.Values.isin",
    "بارامتولس_قيم_قيم_يق": "paramtools.values.Values.eq",
    "بارامتولس_قيم_قيمة_أساس": "paramtools.values.ValueBase",
    "بارامتولس_قيم_قيمة_أساس_جت": "paramtools.values.ValueBase.gt",
    "بارامتولس_قيم_قيمة_أساس_جت_2": "paramtools.values.ValueBase.gte",
    "بارامتولس_قيم_قيمة_أساس_لت": "paramtools.values.ValueBase.lt",
    "بارامتولس_قيم_قيمة_أساس_لت_2": "paramtools.values.ValueBase.lte",
    "بارامتولس_قيم_قيمة_أساس_ني": "paramtools.values.ValueBase.ne",
    "بارامتولس_قيم_قيمة_أساس_يسين": "paramtools.values.ValueBase.isin",
    "بارامتولس_قيم_قيمة_أساس_يق": "paramtools.values.ValueBase.eq",
    "بارامتولس_قيم_قيمة_عنصر": "paramtools.values.ValueItem",
    "بارامتولس_قيم_كويري_نتيجة": "paramtools.values.QueryResult",
    "بارامتولس_قيم_كويري_نتيجة_احذف": "paramtools.values.QueryResult.delete",
    "بارامتولس_قيم_كويري_نتيجة_اس_قيم": "paramtools.values.QueryResult.as_values",
    "بارامتولس_قيم_كويري_نتيجة_توليست": "paramtools.values.QueryResult.tolist",
    "بارامتولس_قيم_كويري_نتيجة_جت": "paramtools.values.QueryResult.gt",
    "بارامتولس_قيم_كويري_نتيجة_جت_2": "paramtools.values.QueryResult.gte",
    "بارامتولس_قيم_كويري_نتيجة_لت": "paramtools.values.QueryResult.lt",
    "بارامتولس_قيم_كويري_نتيجة_لت_2": "paramtools.values.QueryResult.lte",
    "بارامتولس_قيم_كويري_نتيجة_ني": "paramtools.values.QueryResult.ne",
    "بارامتولس_قيم_كويري_نتيجة_يسين": "paramtools.values.QueryResult.isin",
    "بارامتولس_قيم_كويري_نتيجة_يق": "paramtools.values.QueryResult.eq",
    "بارامتولس_كونتريب_فاليدات_تاريخ_مدى": "paramtools.contrib.validate.DateRange",
    "بارامتولس_كونتريب_فاليدات_تاريخ_مدى_جريد": "paramtools.contrib.validate.DateRange.grid",
    "بارامتولس_كونتريب_فاليدات_تاريخ_مدى_ساف_ديسيرياليز": "paramtools.contrib.validate.DateRange.safe_deserialize",
    "بارامتولس_كونتريب_فاليدات_فاليداتيون_خطأ": "paramtools.contrib.validate.ValidationError",
    "بارامتولس_كونتريب_فاليدات_مدى": "paramtools.contrib.validate.Range",
    "بارامتولس_كونتريب_فاليدات_مدى_جريد": "paramtools.contrib.validate.Range.grid",
    "بارامتولس_كونتريب_فاليدات_مدى_فاليدات_قيمة_وبجيكتس": "paramtools.contrib.validate.Range.validate_value_objects",
    "بارامتولس_كونتريب_فاليدات_مدى_كمب_فونكس": "paramtools.contrib.validate.Range.cmp_funcs",
    "بارامتولس_كونتريب_فاليدات_واحد_من": "paramtools.contrib.validate.OneOf",
    "بارامتولس_كونتريب_فاليدات_واحد_من_جريد": "paramtools.contrib.validate.OneOf.grid",
    "بارامتولس_كونتريب_فاليدات_واحد_من_كمب_فونكس": "paramtools.contrib.validate.OneOf.cmp_funcs",
    "بارامتولس_كونتريب_فاليدات_وهين": "paramtools.contrib.validate.When",
    "بارامتولس_كونتريب_فاليدات_وهين_ابلي_فاليداتور": "paramtools.contrib.validate.When.apply_validator",
    "بارامتولس_كونتريب_فاليدات_وهين_جريد": "paramtools.contrib.validate.When.grid",
    "بارامتولس_كونتريب_فاليدات_وهين_كمب_فونكس": "paramtools.contrib.validate.When.cmp_funcs",
    "بارامتولس_كونتريب_فاليدات_وهين_يفالوات_هل_قيمة": "paramtools.contrib.validate.When.evaluate_is_value",
    "بارامتولس_كونتريب_فيلدس_بولين": "paramtools.contrib.fields.Boolean",
    "بارامتولس_كونتريب_فيلدس_تاريخ": "paramtools.contrib.fields.Date",
    "بارامتولس_كونتريب_فيلدس_صحيح_64": "paramtools.contrib.fields.Int64",
    "بارامتولس_كونتريب_فيلدس_عشري": "paramtools.contrib.fields.Float",
    "بارامتولس_كونتريب_فيلدس_عشري_64": "paramtools.contrib.fields.Float64",
    "بارامتولس_كونتريب_فيلدس_منطقي": "paramtools.contrib.fields.Bool_",
    "بارامتولس_كونتريب_فيلدس_ميش_فيلد_ميكسين": "paramtools.contrib.fields.MeshFieldMixin",
    "بارامتولس_كونتريب_فيلدس_ميش_فيلد_ميكسين_جريد": "paramtools.contrib.fields.MeshFieldMixin.grid",
    "بارامتولس_كونتريب_فيلدس_ميش_فيلد_ميكسين_كمب_فونكس": "paramtools.contrib.fields.MeshFieldMixin.cmp_funcs",
    "بارامتولس_كونتريب_فيلدس_نص": "paramtools.contrib.fields.Str",
    "بارامتولس_كونتريب_فيلدس_نوم_بي_سيرياليز_ميكسين": "paramtools.contrib.fields.NumPySerializeMixin",
    "بارامتولس_كونتريب_فيلدس_نوم_بي_سيرياليز_ميكسين_كمب_فونكس": "paramtools.contrib.fields.NumPySerializeMixin.cmp_funcs",
    "بارامتولس_كونتريب_فيلدس_نيستيد": "paramtools.contrib.fields.Nested",
    "بارامتولس_كونتريب_فيلدس_نيستيد_جسون_كمب_فونك": "paramtools.contrib.fields.Nested.json_cmp_func",
    "بارامتولس_كونتريب_فيلدس_نيستيد_كمب_فونكس": "paramtools.contrib.fields.Nested.cmp_funcs",
    "بارامتولس_كونتريب_فيلدس_ينتيجير": "paramtools.contrib.fields.Integer",
    "بارامتولس_مرتب_مفتاح_قائمة_مرتب_مفتاح_قائمة": "paramtools.sorted_key_list.SortedKeyList",
    "بارامتولس_مرتب_مفتاح_قائمة_مرتب_مفتاح_قائمة_أضف": "paramtools.sorted_key_list.SortedKeyList.add",
    "بارامتولس_مرتب_مفتاح_قائمة_مرتب_مفتاح_قائمة_استثناء": "paramtools.sorted_key_list.SortedKeyListException",
    "بارامتولس_مرتب_مفتاح_قائمة_مرتب_مفتاح_قائمة_جت": "paramtools.sorted_key_list.SortedKeyList.gt",
    "بارامتولس_مرتب_مفتاح_قائمة_مرتب_مفتاح_قائمة_جت_2": "paramtools.sorted_key_list.SortedKeyList.gte",
    "بارامتولس_مرتب_مفتاح_قائمة_مرتب_مفتاح_قائمة_لت": "paramtools.sorted_key_list.SortedKeyList.lt",
    "بارامتولس_مرتب_مفتاح_قائمة_مرتب_مفتاح_قائمة_لت_2": "paramtools.sorted_key_list.SortedKeyList.lte",
    "بارامتولس_مرتب_مفتاح_قائمة_مرتب_مفتاح_قائمة_نتيجة": "paramtools.sorted_key_list.SortedKeyListResult",
    "بارامتولس_مرتب_مفتاح_قائمة_مرتب_مفتاح_قائمة_ني": "paramtools.sorted_key_list.SortedKeyList.ne",
    "بارامتولس_مرتب_مفتاح_قائمة_مرتب_مفتاح_قائمة_يق": "paramtools.sorted_key_list.SortedKeyList.eq",
    "بارامتولس_وتيلس_احذف_كومينتس": "paramtools.utils.remove_comments",
    "بارامتولس_وتيلس_اقرأ_جسون": "paramtools.utils.read_json",
    "بارامتولس_وتيلس_جريد_رتّب": "paramtools.utils.grid_sort",
    "بارامتولس_وتيلس_جلب_ليفيس": "paramtools.utils.get_leaves",
    "بارامتولس_وتيلس_جلب_يكسامبل_باثس": "paramtools.utils.get_example_paths",
    "بارامتولس_وتيلس_رافيل": "paramtools.utils.ravel",
    "بارامتولس_وتيلس_صفّي_لابيلس": "paramtools.utils.filter_labels",
    "بارامتولس_وتيلس_كونسيستينت_لابيلس": "paramtools.utils.consistent_labels",
    "بارامتولس_وتيلس_ليف_جيتير": "paramtools.utils.LeafGetter",
    "بارامتولس_وتيلس_ليف_جيتير_جلب": "paramtools.utils.LeafGetter.get",
    "بارامتولس_وتيلس_ماك_لابيل_نص": "paramtools.utils.make_label_str",
    "بارامتولس_وتيلس_هاشابل_قيمة_وبجيكت": "paramtools.utils.hashable_value_object",
    "بارامتولس_وتيلس_ينسور_قيمة_وبجيكت": "paramtools.utils.ensure_value_object",
    "بارامتولس_يكسيبتيونس_بارام_تولس_خطأ": "paramtools.exceptions.ParamToolsError",
    "بارامتولس_يكسيبتيونس_باراميتير_اسم_كوليسيون_استثناء": "paramtools.exceptions.ParameterNameCollisionException",
    "بارامتولس_يكسيبتيونس_باراميتير_حدّث_استثناء": "paramtools.exceptions.ParameterUpdateException",
    "بارامتولس_يكسيبتيونس_سبارس_قيمة_وبجيكتس_استثناء": "paramtools.exceptions.SparseValueObjectsException",
    "بارامتولس_يكسيبتيونس_فاليداتيون_خطأ": "paramtools.exceptions.ValidationError",
    "بارامتولس_يكسيبتيونس_ونكنون_نوع_استثناء": "paramtools.exceptions.UnknownTypeException",
    "بارامتولس_يكسيبتيونس_ينكونسيستينت_لابيلس_استثناء": "paramtools.exceptions.InconsistentLabelsException",
}

PARAMTOOLS_CONSTS = {
    "بارامتولس_ستشيما_ريسيونكنونوبتيون": "paramtools.schema.RAISEUNKNOWNOPTION",
}

IMPORT_MODULES = ['paramtools', 'paramtools.contrib.fields', 'paramtools.contrib.validate', 'paramtools.exceptions', 'paramtools.parameters', 'paramtools.schema', 'paramtools.schema_factory', 'paramtools.select', 'paramtools.sorted_key_list', 'paramtools.utils', 'paramtools.values']
IMPORT_CHECK = r"(?<![\w.])(?:paramtools)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PARAMTOOLS_HELP = [
    "# paramtools - مكتبة paramtools للغة APL",
]

_PARAMTOOLS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _paramtools_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PARAMTOOLS_CONSTS:
        return PARAMTOOLS_CONSTS[word]
    if word in PARAMTOOLS_FUNCS:
        return PARAMTOOLS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PARAMTOOLS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PARAMTOOLS_TOKEN.sub(_paramtools_replace, text)
