"""مولّد تلقائياً — مكتبة recordlinkage لـ APL.

مكتبة recordlinkage للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية recordlinkage، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

RECORDLINKAGE_FUNCS = {
    "ريكوردلينكاج_أساس_أساس_فهرس": "recordlinkage.base.BaseIndex",
    "ريكوردلينكاج_أساس_أساس_فهرس_أضف": "recordlinkage.base.BaseIndex.add",
    "ريكوردلينكاج_أساس_أساس_فهرس_الجوريثم": "recordlinkage.base.BaseIndexAlgorithm",
    "ريكوردلينكاج_أساس_أساس_فهرس_الجوريثم_فهرس": "recordlinkage.base.BaseIndexAlgorithm.index",
    "ريكوردلينكاج_أساس_أساس_فهرس_الجوريثم_فيت": "recordlinkage.base.BaseIndexAlgorithm.fit",
    "ريكوردلينكاج_أساس_أساس_فهرس_فهرس": "recordlinkage.base.BaseIndex.index",
    "ريكوردلينكاج_أساس_أساس_كلاسيفير": "recordlinkage.base.BaseClassifier",
    "ريكوردلينكاج_أساس_أساس_كلاسيفير_بروب": "recordlinkage.base.BaseClassifier.prob",
    "ريكوردلينكاج_أساس_أساس_كلاسيفير_بريديكت": "recordlinkage.base.BaseClassifier.predict",
    "ريكوردلينكاج_أساس_أساس_كلاسيفير_فيت": "recordlinkage.base.BaseClassifier.fit",
    "ريكوردلينكاج_أساس_أساس_كلاسيفير_فيت_بريديكت": "recordlinkage.base.BaseClassifier.fit_predict",
    "ريكوردلينكاج_أساس_أساس_كلاسيفير_ليرن": "recordlinkage.base.BaseClassifier.learn",
    "ريكوردلينكاج_أساس_أساس_كومبار": "recordlinkage.base.BaseCompare",
    "ريكوردلينكاج_أساس_أساس_كومبار_أضف": "recordlinkage.base.BaseCompare.add",
    "ريكوردلينكاج_أساس_أساس_كومبار_امسح_ميموري": "recordlinkage.base.BaseCompare.clear_memory",
    "ريكوردلينكاج_أساس_أساس_كومبار_فيتور": "recordlinkage.base.BaseCompareFeature",
    "ريكوردلينكاج_أساس_أساس_كومبار_فيتور_كومبوت": "recordlinkage.base.BaseCompareFeature.compute",
    "ريكوردلينكاج_أساس_أساس_كومبار_كومبار": "recordlinkage.base.BaseCompare.compare",
    "ريكوردلينكاج_أساس_أساس_كومبار_كومبار_فيكتوريزيد": "recordlinkage.base.BaseCompare.compare_vectorized",
    "ريكوردلينكاج_أساس_أساس_كومبار_كومبوت": "recordlinkage.base.BaseCompare.compute",
    "ريكوردلينكاج_أساس_مقطع_بانداس": "recordlinkage.base.chunk_pandas",
    "ريكوردلينكاج_أنواع_هل_بانداس_2_د_مولتينديكس": "recordlinkage.types.is_pandas_2d_multiindex",
    "ريكوردلينكاج_أنواع_هل_بانداس_ليك": "recordlinkage.types.is_pandas_like",
    "ريكوردلينكاج_أنواع_هل_بانداس_مولتينديكس": "recordlinkage.types.is_pandas_multiindex",
    "ريكوردلينكاج_أنواع_هل_تسلسل": "recordlinkage.types.is_sequence",
    "ريكوردلينكاج_أنواع_هل_رقم": "recordlinkage.types.is_number",
    "ريكوردلينكاج_أنواع_هل_ري": "recordlinkage.types.is_re",
    "ريكوردلينكاج_أنواع_هل_ري_كومبيلابل": "recordlinkage.types.is_re_compilable",
    "ريكوردلينكاج_أنواع_هل_قائمة_ليك": "recordlinkage.types.is_list_like",
    "ريكوردلينكاج_أنواع_هل_قاموس_ليك": "recordlinkage.types.is_dict_like",
    "ريكوردلينكاج_أنواع_هل_مكرر": "recordlinkage.types.is_iterator",
    "ريكوردلينكاج_أنواع_هل_ناميد_صف": "recordlinkage.types.is_named_tuple",
    "ريكوردلينكاج_أنواع_هل_نص_ليك": "recordlinkage.types.is_string_like",
    "ريكوردلينكاج_أنواع_هل_نومبي_ليك": "recordlinkage.types.is_numpy_like",
    "ريكوردلينكاج_أنواع_هل_هاشابل": "recordlinkage.types.is_hashable",
    "ريكوردلينكاج_إعداد_إعداد_بريفيكس": "recordlinkage.config.config_prefix",
    "ريكوردلينكاج_إعداد_ب_خيارات_قائمة": "recordlinkage.config.pp_options_list",
    "ريكوردلينكاج_إعداد_جلب_افتراضي_فال": "recordlinkage.config.get_default_val",
    "ريكوردلينكاج_إعداد_خيار_خطأ": "recordlinkage.config.OptionError",
    "ريكوردلينكاج_إعداد_خيار_كونتيكست": "recordlinkage.config.option_context",
    "ريكوردلينكاج_إعداد_ديبريكات_خيار": "recordlinkage.config.deprecate_option",
    "ريكوردلينكاج_إعداد_ديبريكاتيد_خيار": "recordlinkage.config.DeprecatedOption",
    "ريكوردلينكاج_إعداد_ريجيستير_خيار": "recordlinkage.config.register_option",
    "ريكوردلينكاج_إعداد_ريجيستيريد_خيار": "recordlinkage.config.RegisteredOption",
    "ريكوردلينكاج_إعداد_قاموس_غلاف": "recordlinkage.config.DictWrapper",
    "ريكوردلينكاج_إعداد_كالابل_ديناميك_دوك": "recordlinkage.config.CallableDynamicDoc",
    "ريكوردلينكاج_إعداد_لماب": "recordlinkage.config.lmap",
    "ريكوردلينكاج_إعداد_هل_كالابل": "recordlinkage.config.is_callable",
    "ريكوردلينكاج_إعداد_هل_نوع_فاكتوري": "recordlinkage.config.is_type_factory",
    "ريكوردلينكاج_إعداد_هل_واحد_من_فاكتوري": "recordlinkage.config.is_one_of_factory",
    "ريكوردلينكاج_إعداد_هل_ينستانك_فاكتوري": "recordlinkage.config.is_instance_factory",
    "ريكوردلينكاج_إعداد_و": "recordlinkage.config.u",
    "ريكوردلينكاج_ابي_فهرس": "recordlinkage.api.Index",
    "ريكوردلينكاج_ابي_فهرس_بلوك": "recordlinkage.api.Index.block",
    "ريكوردلينكاج_ابي_فهرس_سورتيدنيغباورهود": "recordlinkage.api.Index.sortedneighbourhood",
    "ريكوردلينكاج_ابي_فهرس_عشوائي": "recordlinkage.api.Index.random",
    "ريكوردلينكاج_ابي_فهرس_فول": "recordlinkage.api.Index.full",
    "ريكوردلينكاج_ابي_كومبار": "recordlinkage.api.Compare",
    "ريكوردلينكاج_ابي_كومبار_تاريخ": "recordlinkage.api.Compare.date",
    "ريكوردلينكاج_ابي_كومبار_جيو": "recordlinkage.api.Compare.geo",
    "ريكوردلينكاج_ابي_كومبار_نص": "recordlinkage.api.Compare.string",
    "ريكوردلينكاج_ابي_كومبار_نوميريك": "recordlinkage.api.Compare.numeric",
    "ريكوردلينكاج_ابي_كومبار_يكساكت": "recordlinkage.api.Compare.exact",
    "ريكوردلينكاج_ادابتيرس_SK_ليرن_ادابتير": "recordlinkage.adapters.SKLearnAdapter",
    "ريكوردلينكاج_ادابتيرس_كيراس_ادابتير": "recordlinkage.adapters.KerasAdapter",
    "ريكوردلينكاج_الجوريثمس_نب_سكليرن_ECM": "recordlinkage.algorithms.nb_sklearn.ECM",
    "ريكوردلينكاج_الجوريثمس_نب_سكليرن_ECM_ضبط_سكور_ريكويست": "recordlinkage.algorithms.nb_sklearn.ECM.set_score_request",
    "ريكوردلينكاج_الجوريثمس_نب_سكليرن_ECM_فيت": "recordlinkage.algorithms.nb_sklearn.ECM.fit",
    "ريكوردلينكاج_الجوريثمس_نب_سكليرن_أساس_NB": "recordlinkage.algorithms.nb_sklearn.BaseNB",
    "ريكوردلينكاج_الجوريثمس_نب_سكليرن_أساس_NB_بريديكت": "recordlinkage.algorithms.nb_sklearn.BaseNB.predict",
    "ريكوردلينكاج_الجوريثمس_نب_سكليرن_أساس_NB_بريديكت_بروبا": "recordlinkage.algorithms.nb_sklearn.BaseNB.predict_proba",
    "ريكوردلينكاج_الجوريثمس_نب_سكليرن_أساس_NB_بريديكت_سجل_بروبا": "recordlinkage.algorithms.nb_sklearn.BaseNB.predict_log_proba",
    "ريكوردلينكاج_الجوريثمس_نب_سكليرن_أساس_NB_ضبط_سكور_ريكويست": "recordlinkage.algorithms.nb_sklearn.BaseNB.set_score_request",
    "ريكوردلينكاج_الجوريثمس_نب_سكليرن_تشيك_هل_فيتيد": "recordlinkage.algorithms.nb_sklearn.check_is_fitted",
    "ريكوردلينكاج_الجوريثمس_نب_سكليرن_ساف_سبارس_دوت": "recordlinkage.algorithms.nb_sklearn.safe_sparse_dot",
    "ريكوردلينكاج_الجوريثمس_نب_سكليرن_فريد_روس_كاونتس": "recordlinkage.algorithms.nb_sklearn.unique_rows_counts",
    "ريكوردلينكاج_الجوريثمس_نب_سكليرن_نيف_بيس": "recordlinkage.algorithms.nb_sklearn.NaiveBayes",
    "ريكوردلينكاج_الجوريثمس_نب_سكليرن_نيف_بيس_ضبط_سكور_ريكويست": "recordlinkage.algorithms.nb_sklearn.NaiveBayes.set_score_request",
    "ريكوردلينكاج_الجوريثمس_نب_سكليرن_نيف_بيس_ضبط_فيت_ريكويست": "recordlinkage.algorithms.nb_sklearn.NaiveBayes.set_fit_request",
    "ريكوردلينكاج_الجوريثمس_نب_سكليرن_نيف_بيس_فيت": "recordlinkage.algorithms.nb_sklearn.NaiveBayes.fit",
    "ريكوردلينكاج_الجوريثمس_نص_الأطول_كومون_سوبسترينج_سيميلاريتي": "recordlinkage.algorithms.string.longest_common_substring_similarity",
    "ريكوردلينكاج_الجوريثمس_نص_جارو_سيميلاريتي": "recordlinkage.algorithms.string.jaro_similarity",
    "ريكوردلينكاج_الجوريثمس_نص_جاروينكلير_سيميلاريتي": "recordlinkage.algorithms.string.jarowinkler_similarity",
    "ريكوردلينكاج_الجوريثمس_نص_داميراو_ليفينشتين_سيميلاريتي": "recordlinkage.algorithms.string.damerau_levenshtein_similarity",
    "ريكوردلينكاج_الجوريثمس_نص_سميث_واتيرمان_سيميلاريتي": "recordlinkage.algorithms.string.smith_waterman_similarity",
    "ريكوردلينكاج_الجوريثمس_نص_قجرام_سيميلاريتي": "recordlinkage.algorithms.string.qgram_similarity",
    "ريكوردلينكاج_الجوريثمس_نص_كوسين_سيميلاريتي": "recordlinkage.algorithms.string.cosine_similarity",
    "ريكوردلينكاج_الجوريثمس_نص_ليفينشتين_سيميلاريتي": "recordlinkage.algorithms.string.levenshtein_similarity",
    "ريكوردلينكاج_الجوريثمس_ينديكسينج_عشوائي_أزواج_ويث_ريبلاسيمينت": "recordlinkage.algorithms.indexing.random_pairs_with_replacement",
    "ريكوردلينكاج_الجوريثمس_ينديكسينج_عشوائي_أزواج_ويثاوت_ريبلاسيمينت": "recordlinkage.algorithms.indexing.random_pairs_without_replacement",
    "ريكوردلينكاج_الجوريثمس_ينديكسينج_عشوائي_أزواج_ويثاوت_ريبلاسيمينت_لو_ميموري": "recordlinkage.algorithms.indexing.random_pairs_without_replacement_low_memory",
    "ريكوردلينكاج_انوتاتيون_اقرأ_انوتاتيون_ملف": "recordlinkage.annotation.read_annotation_file",
    "ريكوردلينكاج_انوتاتيون_اكتب_انوتاتيون_ملف": "recordlinkage.annotation.write_annotation_file",
    "ريكوردلينكاج_انوتاتيون_انوتاتيون_غلاف": "recordlinkage.annotation.AnnotationWrapper",
    "ريكوردلينكاج_انوتاتيون_انوتاتيون_غلاف_إلى_ملف": "recordlinkage.annotation.AnnotationWrapper.to_file",
    "ريكوردلينكاج_انوتاتيون_انوتاتيون_نتيجة": "recordlinkage.annotation.AnnotationResult",
    "ريكوردلينكاج_انوتاتيون_انوتاتيون_نتيجة_فروم_قاموس": "recordlinkage.annotation.AnnotationResult.from_dict",
    "ريكوردلينكاج_انوتاتيون_انوتاتيون_نتيجة_فروم_ملف": "recordlinkage.annotation.AnnotationResult.from_file",
    "ريكوردلينكاج_بريبروسيسينج_كلينينج_فونينومبيرس": "recordlinkage.preprocessing.cleaning.phonenumbers",
    "ريكوردلينكاج_بريبروسيسينج_كلينينج_قيمة_وكورينك": "recordlinkage.preprocessing.cleaning.value_occurence",
    "ريكوردلينكاج_بريبروسيسينج_كلينينج_كلين": "recordlinkage.preprocessing.cleaning.clean",
    "ريكوردلينكاج_بريبروسيسينج_ينكودينج_فونيتيك": "recordlinkage.preprocessing.encoding.phonetic",
    "ريكوردلينكاج_داتاسيتس_جينيرات_بيناري_فيكتورس": "recordlinkage.datasets.generate.binary_vectors",
    "ريكوردلينكاج_داتاسيتس_فيبرل_حمّل_فيبرل_1": "recordlinkage.datasets.febrl.load_febrl1",
    "ريكوردلينكاج_داتاسيتس_فيبرل_حمّل_فيبرل_2": "recordlinkage.datasets.febrl.load_febrl2",
    "ريكوردلينكاج_داتاسيتس_فيبرل_حمّل_فيبرل_3": "recordlinkage.datasets.febrl.load_febrl3",
    "ريكوردلينكاج_داتاسيتس_فيبرل_حمّل_فيبرل_4": "recordlinkage.datasets.febrl.load_febrl4",
    "ريكوردلينكاج_داتاسيتس_يكستيرنال_امسح_بيانات_هوم": "recordlinkage.datasets.external.clear_data_home",
    "ريكوردلينكاج_داتاسيتس_يكستيرنال_جلب_بيانات_هوم": "recordlinkage.datasets.external.get_data_home",
    "ريكوردلينكاج_داتاسيتس_يكستيرنال_حمّل_كريبسريجيستير": "recordlinkage.datasets.external.load_krebsregister",
    "ريكوردلينكاج_رل_تسجيل_جلب_فيربوسيتي": "recordlinkage.rl_logging.get_verbosity",
    "ريكوردلينكاج_رل_تسجيل_ضبط_فيربوسيتي": "recordlinkage.rl_logging.set_verbosity",
    "ريكوردلينكاج_ستاندارديس_فونيتيك": "recordlinkage.standardise.phonetic",
    "ريكوردلينكاج_ستاندارديس_فونينومبيرس": "recordlinkage.standardise.phonenumbers",
    "ريكوردلينكاج_ستاندارديس_قيمة_وكورينك": "recordlinkage.standardise.value_occurence",
    "ريكوردلينكاج_ستاندارديس_كلين": "recordlinkage.standardise.clean",
    "ريكوردلينكاج_فهرس_بلوك": "recordlinkage.index.Block",
    "ريكوردلينكاج_فهرس_عشوائي": "recordlinkage.index.Random",
    "ريكوردلينكاج_فهرس_فول": "recordlinkage.index.Full",
    "ريكوردلينكاج_فهرس_مرتب_نيغباورهود": "recordlinkage.index.SortedNeighbourhood",
    "ريكوردلينكاج_كلاسيفيرس_ECM_كلاسيفير": "recordlinkage.classifiers.ECMClassifier",
    "ريكوردلينكاج_كلاسيفيرس_ECM_كلاسيفير_فيت": "recordlinkage.classifiers.ECMClassifier.fit",
    "ريكوردلينكاج_كلاسيفيرس_K_مينس_كلاسيفير": "recordlinkage.classifiers.KMeansClassifier",
    "ريكوردلينكاج_كلاسيفيرس_K_مينس_كلاسيفير_بروب": "recordlinkage.classifiers.KMeansClassifier.prob",
    "ريكوردلينكاج_كلاسيفيرس_SVM_كلاسيفير": "recordlinkage.classifiers.SVMClassifier",
    "ريكوردلينكاج_كلاسيفيرس_SVM_كلاسيفير_بروب": "recordlinkage.classifiers.SVMClassifier.prob",
    "ريكوردلينكاج_كلاسيفيرس_فيليجي_سونتير": "recordlinkage.classifiers.FellegiSunter",
    "ريكوردلينكاج_كلاسيفيرس_لوجيستيك_ريجريسيون_كلاسيفير": "recordlinkage.classifiers.LogisticRegressionClassifier",
    "ريكوردلينكاج_كلاسيفيرس_نيف_بيس_كلاسيفير": "recordlinkage.classifiers.NaiveBayesClassifier",
    "ريكوردلينكاج_كلاسيفيرس_نيف_بيس_كلاسيفير_فيت": "recordlinkage.classifiers.NaiveBayesClassifier.fit",
    "ريكوردلينكاج_كومبار_تاريخ": "recordlinkage.compare.Date",
    "ريكوردلينكاج_كومبار_جيوجرافيك": "recordlinkage.compare.Geographic",
    "ريكوردلينكاج_كومبار_فاريابل": "recordlinkage.compare.Variable",
    "ريكوردلينكاج_كومبار_فاريابل_A": "recordlinkage.compare.VariableA",
    "ريكوردلينكاج_كومبار_فاريابل_B": "recordlinkage.compare.VariableB",
    "ريكوردلينكاج_كومبار_فريكوينسي": "recordlinkage.compare.Frequency",
    "ريكوردلينكاج_كومبار_فريكوينسي_A": "recordlinkage.compare.FrequencyA",
    "ريكوردلينكاج_كومبار_فريكوينسي_B": "recordlinkage.compare.FrequencyB",
    "ريكوردلينكاج_كومبار_نص": "recordlinkage.compare.String",
    "ريكوردلينكاج_كومبار_نوميريك": "recordlinkage.compare.Numeric",
    "ريكوردلينكاج_كومبار_يكساكت": "recordlinkage.compare.Exact",
    "ريكوردلينكاج_كونتريب_فهرس_نيغباورهودبلوك_نيغباورهودبلوك_نيغباورهود_بلوك": "recordlinkage.contrib.index.neighbourhoodblock.neighbourhoodblock.NeighbourhoodBlock",
    "ريكوردلينكاج_كونتريب_كومبار_عشوائي_عشوائي_عشوائي_ديسكريت": "recordlinkage.contrib.compare.random.random.RandomDiscrete",
    "ريكوردلينكاج_كونتريب_كومبار_عشوائي_عشوائي_عشوائي_ديسكريت_كومبوت": "recordlinkage.contrib.compare.random.random.RandomDiscrete.compute",
    "ريكوردلينكاج_كونتريب_كومبار_عشوائي_عشوائي_عشوائي_كونتينواوس": "recordlinkage.contrib.compare.random.random.RandomContinuous",
    "ريكوردلينكاج_كونتريب_كومبار_عشوائي_عشوائي_عشوائي_كونتينواوس_كومبوت": "recordlinkage.contrib.compare.random.random.RandomContinuous.compute",
    "ريكوردلينكاج_ميسوريس_أقصى_أزواج": "recordlinkage.measures.max_pairs",
    "ريكوردلينكاج_ميسوريس_اكوراسي": "recordlinkage.measures.accuracy",
    "ريكوردلينكاج_ميسوريس_بريسيسيون": "recordlinkage.measures.precision",
    "ريكوردلينكاج_ميسوريس_خطأ_بوسيتيفيس": "recordlinkage.measures.false_positives",
    "ريكوردلينكاج_ميسوريس_خطأ_نيجاتيفيس": "recordlinkage.measures.false_negatives",
    "ريكوردلينكاج_ميسوريس_ريدوكتيون_راتيو": "recordlinkage.measures.reduction_ratio",
    "ريكوردلينكاج_ميسوريس_ريكال": "recordlinkage.measures.recall",
    "ريكوردلينكاج_ميسوريس_سبيسيفيسيتي": "recordlinkage.measures.specificity",
    "ريكوردلينكاج_ميسوريس_صحيح_بوسيتيفيس": "recordlinkage.measures.true_positives",
    "ريكوردلينكاج_ميسوريس_صحيح_نيجاتيفيس": "recordlinkage.measures.true_negatives",
    "ريكوردلينكاج_ميسوريس_فسكور": "recordlinkage.measures.fscore",
    "ريكوردلينكاج_ميسوريس_فول_فهرس_حجم": "recordlinkage.measures.full_index_size",
    "ريكوردلينكاج_ميسوريس_كونفوسيون_ماتريكس": "recordlinkage.measures.confusion_matrix",
    "ريكوردلينكاج_نيتورك_كونيكتيد_كومبونينتس": "recordlinkage.network.ConnectedComponents",
    "ريكوردلينكاج_نيتورك_كونيكتيد_كومبونينتس_كومبوت": "recordlinkage.network.ConnectedComponents.compute",
    "ريكوردلينكاج_نيتورك_واحد_إلى_كثير_لينكينج": "recordlinkage.network.OneToManyLinking",
    "ريكوردلينكاج_نيتورك_واحد_إلى_كثير_لينكينج_كومبوت": "recordlinkage.network.OneToManyLinking.compute",
    "ريكوردلينكاج_نيتورك_واحد_إلى_واحد_لينكينج": "recordlinkage.network.OneToOneLinking",
    "ريكوردلينكاج_نيتورك_واحد_إلى_واحد_لينكينج_كومبوت": "recordlinkage.network.OneToOneLinking.compute",
    "ريكوردلينكاج_وتيلس_جلب_طول": "recordlinkage.utils.get_length",
    "ريكوردلينكاج_وتيلس_ديبريكاتيون_هيلبير": "recordlinkage.utils.DeprecationHelper",
    "ريكوردلينكاج_وتيلس_ريتورن_نوع_ديبريكاتور": "recordlinkage.utils.return_type_deprecator",
    "ريكوردلينكاج_وتيلس_فرام_ينديكسينج": "recordlinkage.utils.frame_indexing",
    "ريكوردلينكاج_وتيلس_فريد": "recordlinkage.utils.unique",
    "ريكوردلينكاج_وتيلس_فهرس_خطأ": "recordlinkage.utils.IndexError",
    "ريكوردلينكاج_وتيلس_فهرس_قسّم": "recordlinkage.utils.index_split",
    "ريكوردلينكاج_وتيلس_فيلنا": "recordlinkage.utils.fillna",
    "ريكوردلينكاج_وتيلس_قسّم_فهرس": "recordlinkage.utils.split_index",
    "ريكوردلينكاج_وتيلس_ليرنينج_خطأ": "recordlinkage.utils.LearningError",
    "ريكوردلينكاج_وتيلس_ليستيفي": "recordlinkage.utils.listify",
    "ريكوردلينكاج_وتيلس_مولتي_فهرس_إلى_فرام": "recordlinkage.utils.multi_index_to_frame",
    "ريكوردلينكاج_وتيلس_ميرج_ديكتس": "recordlinkage.utils.merge_dicts",
    "ريكوردلينكاج_وتيلس_هل_لابيل_داتافرام": "recordlinkage.utils.is_label_dataframe",
}

RECORDLINKAGE_CONSTS = {
    "ريكوردلينكاج_انوتاتيون_ستشيما_فيرسيون_لاتيست": "recordlinkage.annotation.SCHEMA_VERSION_LATEST",
    "ريكوردلينكاج_رل_تسجيل_DEBUG": "recordlinkage.rl_logging.DEBUG",
    "ريكوردلينكاج_رل_تسجيل_ERROR": "recordlinkage.rl_logging.ERROR",
    "ريكوردلينكاج_رل_تسجيل_FATAL": "recordlinkage.rl_logging.FATAL",
    "ريكوردلينكاج_رل_تسجيل_INFO": "recordlinkage.rl_logging.INFO",
    "ريكوردلينكاج_رل_تسجيل_WARN": "recordlinkage.rl_logging.WARN",
}

IMPORT_MODULES = ['recordlinkage', 'recordlinkage.adapters', 'recordlinkage.algorithms.indexing', 'recordlinkage.algorithms.nb_sklearn', 'recordlinkage.algorithms.string', 'recordlinkage.annotation', 'recordlinkage.api', 'recordlinkage.base', 'recordlinkage.classifiers', 'recordlinkage.compare', 'recordlinkage.config', 'recordlinkage.contrib.compare.random.random', 'recordlinkage.contrib.index.neighbourhoodblock.neighbourhoodblock', 'recordlinkage.datasets.external', 'recordlinkage.datasets.febrl', 'recordlinkage.datasets.generate', 'recordlinkage.index', 'recordlinkage.measures', 'recordlinkage.network', 'recordlinkage.preprocessing.cleaning', 'recordlinkage.preprocessing.encoding', 'recordlinkage.rl_logging', 'recordlinkage.standardise', 'recordlinkage.types', 'recordlinkage.utils']
IMPORT_CHECK = r"(?<![\w.])(?:recordlinkage)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

RECORDLINKAGE_HELP = [
    "# recordlinkage - مكتبة recordlinkage للغة APL",
]

_RECORDLINKAGE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _recordlinkage_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in RECORDLINKAGE_CONSTS:
        return RECORDLINKAGE_CONSTS[word]
    if word in RECORDLINKAGE_FUNCS:
        return RECORDLINKAGE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def RECORDLINKAGE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _RECORDLINKAGE_TOKEN.sub(_recordlinkage_replace, text)
