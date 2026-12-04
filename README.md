# مكتبة recordlinkage للغة APL

مكتبة recordlinkage للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `recordlinkage`.

## التثبيت

```
عمار مكتبة تحميل recordlinkage
```

أو من داخل مشروعك:

```apl
استورد recordlinkage
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `recordlinkage`، فلازم تكون متسطبة:

```
pip install recordlinkage
```

## الكلمات اللي بتضيفها

**185 عنصراً عربياً** (الدوال: 179، الثوابت: 6).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ريكوردلينكاج_أساس_أساس_فهرس` | `recordlinkage.base.BaseIndex` | دالة |
| `ريكوردلينكاج_أساس_أساس_فهرس_أضف` | `recordlinkage.base.BaseIndex.add` | دالة |
| `ريكوردلينكاج_أساس_أساس_فهرس_الجوريثم` | `recordlinkage.base.BaseIndexAlgorithm` | دالة |
| `ريكوردلينكاج_أساس_أساس_فهرس_الجوريثم_فهرس` | `recordlinkage.base.BaseIndexAlgorithm.index` | دالة |
| `ريكوردلينكاج_أساس_أساس_فهرس_الجوريثم_فيت` | `recordlinkage.base.BaseIndexAlgorithm.fit` | دالة |
| `ريكوردلينكاج_أساس_أساس_فهرس_فهرس` | `recordlinkage.base.BaseIndex.index` | دالة |
| `ريكوردلينكاج_أساس_أساس_كلاسيفير` | `recordlinkage.base.BaseClassifier` | دالة |
| `ريكوردلينكاج_أساس_أساس_كلاسيفير_بروب` | `recordlinkage.base.BaseClassifier.prob` | دالة |
| `ريكوردلينكاج_أساس_أساس_كلاسيفير_بريديكت` | `recordlinkage.base.BaseClassifier.predict` | دالة |
| `ريكوردلينكاج_أساس_أساس_كلاسيفير_فيت` | `recordlinkage.base.BaseClassifier.fit` | دالة |
| `ريكوردلينكاج_أساس_أساس_كلاسيفير_فيت_بريديكت` | `recordlinkage.base.BaseClassifier.fit_predict` | دالة |
| `ريكوردلينكاج_أساس_أساس_كلاسيفير_ليرن` | `recordlinkage.base.BaseClassifier.learn` | دالة |
| `ريكوردلينكاج_أساس_أساس_كومبار` | `recordlinkage.base.BaseCompare` | دالة |
| `ريكوردلينكاج_أساس_أساس_كومبار_أضف` | `recordlinkage.base.BaseCompare.add` | دالة |
| `ريكوردلينكاج_أساس_أساس_كومبار_امسح_ميموري` | `recordlinkage.base.BaseCompare.clear_memory` | دالة |
| `ريكوردلينكاج_أساس_أساس_كومبار_فيتور` | `recordlinkage.base.BaseCompareFeature` | دالة |
| `ريكوردلينكاج_أساس_أساس_كومبار_فيتور_كومبوت` | `recordlinkage.base.BaseCompareFeature.compute` | دالة |
| `ريكوردلينكاج_أساس_أساس_كومبار_كومبار` | `recordlinkage.base.BaseCompare.compare` | دالة |
| `ريكوردلينكاج_أساس_أساس_كومبار_كومبار_فيكتوريزيد` | `recordlinkage.base.BaseCompare.compare_vectorized` | دالة |
| `ريكوردلينكاج_أساس_أساس_كومبار_كومبوت` | `recordlinkage.base.BaseCompare.compute` | دالة |
| `ريكوردلينكاج_أساس_مقطع_بانداس` | `recordlinkage.base.chunk_pandas` | دالة |
| `ريكوردلينكاج_أنواع_هل_بانداس_2_د_مولتينديكس` | `recordlinkage.types.is_pandas_2d_multiindex` | دالة |
| `ريكوردلينكاج_أنواع_هل_بانداس_ليك` | `recordlinkage.types.is_pandas_like` | دالة |
| `ريكوردلينكاج_أنواع_هل_بانداس_مولتينديكس` | `recordlinkage.types.is_pandas_multiindex` | دالة |
| `ريكوردلينكاج_أنواع_هل_تسلسل` | `recordlinkage.types.is_sequence` | دالة |
| `ريكوردلينكاج_أنواع_هل_رقم` | `recordlinkage.types.is_number` | دالة |
| `ريكوردلينكاج_أنواع_هل_ري` | `recordlinkage.types.is_re` | دالة |
| `ريكوردلينكاج_أنواع_هل_ري_كومبيلابل` | `recordlinkage.types.is_re_compilable` | دالة |
| `ريكوردلينكاج_أنواع_هل_قائمة_ليك` | `recordlinkage.types.is_list_like` | دالة |
| `ريكوردلينكاج_أنواع_هل_قاموس_ليك` | `recordlinkage.types.is_dict_like` | دالة |
| `ريكوردلينكاج_أنواع_هل_مكرر` | `recordlinkage.types.is_iterator` | دالة |
| `ريكوردلينكاج_أنواع_هل_ناميد_صف` | `recordlinkage.types.is_named_tuple` | دالة |
| `ريكوردلينكاج_أنواع_هل_نص_ليك` | `recordlinkage.types.is_string_like` | دالة |
| `ريكوردلينكاج_أنواع_هل_نومبي_ليك` | `recordlinkage.types.is_numpy_like` | دالة |
| `ريكوردلينكاج_أنواع_هل_هاشابل` | `recordlinkage.types.is_hashable` | دالة |
| `ريكوردلينكاج_إعداد_إعداد_بريفيكس` | `recordlinkage.config.config_prefix` | دالة |
| `ريكوردلينكاج_إعداد_ب_خيارات_قائمة` | `recordlinkage.config.pp_options_list` | دالة |
| `ريكوردلينكاج_إعداد_جلب_افتراضي_فال` | `recordlinkage.config.get_default_val` | دالة |
| `ريكوردلينكاج_إعداد_خيار_خطأ` | `recordlinkage.config.OptionError` | دالة |
| `ريكوردلينكاج_إعداد_خيار_كونتيكست` | `recordlinkage.config.option_context` | دالة |
| `ريكوردلينكاج_إعداد_ديبريكات_خيار` | `recordlinkage.config.deprecate_option` | دالة |
| `ريكوردلينكاج_إعداد_ديبريكاتيد_خيار` | `recordlinkage.config.DeprecatedOption` | دالة |
| `ريكوردلينكاج_إعداد_ريجيستير_خيار` | `recordlinkage.config.register_option` | دالة |
| `ريكوردلينكاج_إعداد_ريجيستيريد_خيار` | `recordlinkage.config.RegisteredOption` | دالة |
| `ريكوردلينكاج_إعداد_قاموس_غلاف` | `recordlinkage.config.DictWrapper` | دالة |
| `ريكوردلينكاج_إعداد_كالابل_ديناميك_دوك` | `recordlinkage.config.CallableDynamicDoc` | دالة |
| `ريكوردلينكاج_إعداد_لماب` | `recordlinkage.config.lmap` | دالة |
| `ريكوردلينكاج_إعداد_هل_كالابل` | `recordlinkage.config.is_callable` | دالة |
| `ريكوردلينكاج_إعداد_هل_نوع_فاكتوري` | `recordlinkage.config.is_type_factory` | دالة |
| `ريكوردلينكاج_إعداد_هل_واحد_من_فاكتوري` | `recordlinkage.config.is_one_of_factory` | دالة |
| `ريكوردلينكاج_إعداد_هل_ينستانك_فاكتوري` | `recordlinkage.config.is_instance_factory` | دالة |
| `ريكوردلينكاج_إعداد_و` | `recordlinkage.config.u` | دالة |
| `ريكوردلينكاج_ابي_فهرس` | `recordlinkage.api.Index` | دالة |
| `ريكوردلينكاج_ابي_فهرس_بلوك` | `recordlinkage.api.Index.block` | دالة |
| `ريكوردلينكاج_ابي_فهرس_سورتيدنيغباورهود` | `recordlinkage.api.Index.sortedneighbourhood` | دالة |
| `ريكوردلينكاج_ابي_فهرس_عشوائي` | `recordlinkage.api.Index.random` | دالة |
| `ريكوردلينكاج_ابي_فهرس_فول` | `recordlinkage.api.Index.full` | دالة |
| `ريكوردلينكاج_ابي_كومبار` | `recordlinkage.api.Compare` | دالة |
| `ريكوردلينكاج_ابي_كومبار_تاريخ` | `recordlinkage.api.Compare.date` | دالة |
| `ريكوردلينكاج_ابي_كومبار_جيو` | `recordlinkage.api.Compare.geo` | دالة |
| `ريكوردلينكاج_ابي_كومبار_نص` | `recordlinkage.api.Compare.string` | دالة |
| `ريكوردلينكاج_ابي_كومبار_نوميريك` | `recordlinkage.api.Compare.numeric` | دالة |
| `ريكوردلينكاج_ابي_كومبار_يكساكت` | `recordlinkage.api.Compare.exact` | دالة |
| `ريكوردلينكاج_ادابتيرس_SK_ليرن_ادابتير` | `recordlinkage.adapters.SKLearnAdapter` | دالة |
| `ريكوردلينكاج_ادابتيرس_كيراس_ادابتير` | `recordlinkage.adapters.KerasAdapter` | دالة |
| `ريكوردلينكاج_الجوريثمس_نب_سكليرن_ECM` | `recordlinkage.algorithms.nb_sklearn.ECM` | دالة |
| `ريكوردلينكاج_الجوريثمس_نب_سكليرن_ECM_ضبط_سكور_ريكويست` | `recordlinkage.algorithms.nb_sklearn.ECM.set_score_request` | دالة |
| `ريكوردلينكاج_الجوريثمس_نب_سكليرن_ECM_فيت` | `recordlinkage.algorithms.nb_sklearn.ECM.fit` | دالة |
| `ريكوردلينكاج_الجوريثمس_نب_سكليرن_أساس_NB` | `recordlinkage.algorithms.nb_sklearn.BaseNB` | دالة |
| `ريكوردلينكاج_الجوريثمس_نب_سكليرن_أساس_NB_بريديكت` | `recordlinkage.algorithms.nb_sklearn.BaseNB.predict` | دالة |
| `ريكوردلينكاج_الجوريثمس_نب_سكليرن_أساس_NB_بريديكت_بروبا` | `recordlinkage.algorithms.nb_sklearn.BaseNB.predict_proba` | دالة |
| `ريكوردلينكاج_الجوريثمس_نب_سكليرن_أساس_NB_بريديكت_سجل_بروبا` | `recordlinkage.algorithms.nb_sklearn.BaseNB.predict_log_proba` | دالة |
| `ريكوردلينكاج_الجوريثمس_نب_سكليرن_أساس_NB_ضبط_سكور_ريكويست` | `recordlinkage.algorithms.nb_sklearn.BaseNB.set_score_request` | دالة |
| `ريكوردلينكاج_الجوريثمس_نب_سكليرن_تشيك_هل_فيتيد` | `recordlinkage.algorithms.nb_sklearn.check_is_fitted` | دالة |
| `ريكوردلينكاج_الجوريثمس_نب_سكليرن_ساف_سبارس_دوت` | `recordlinkage.algorithms.nb_sklearn.safe_sparse_dot` | دالة |
| `ريكوردلينكاج_الجوريثمس_نب_سكليرن_فريد_روس_كاونتس` | `recordlinkage.algorithms.nb_sklearn.unique_rows_counts` | دالة |
| `ريكوردلينكاج_الجوريثمس_نب_سكليرن_نيف_بيس` | `recordlinkage.algorithms.nb_sklearn.NaiveBayes` | دالة |
| `ريكوردلينكاج_الجوريثمس_نب_سكليرن_نيف_بيس_ضبط_سكور_ريكويست` | `recordlinkage.algorithms.nb_sklearn.NaiveBayes.set_score_request` | دالة |
| `ريكوردلينكاج_الجوريثمس_نب_سكليرن_نيف_بيس_ضبط_فيت_ريكويست` | `recordlinkage.algorithms.nb_sklearn.NaiveBayes.set_fit_request` | دالة |
| `ريكوردلينكاج_الجوريثمس_نب_سكليرن_نيف_بيس_فيت` | `recordlinkage.algorithms.nb_sklearn.NaiveBayes.fit` | دالة |
| `ريكوردلينكاج_الجوريثمس_نص_الأطول_كومون_سوبسترينج_سيميلاريتي` | `recordlinkage.algorithms.string.longest_common_substring_similarity` | دالة |
| `ريكوردلينكاج_الجوريثمس_نص_جارو_سيميلاريتي` | `recordlinkage.algorithms.string.jaro_similarity` | دالة |
| `ريكوردلينكاج_الجوريثمس_نص_جاروينكلير_سيميلاريتي` | `recordlinkage.algorithms.string.jarowinkler_similarity` | دالة |
| `ريكوردلينكاج_الجوريثمس_نص_داميراو_ليفينشتين_سيميلاريتي` | `recordlinkage.algorithms.string.damerau_levenshtein_similarity` | دالة |
| `ريكوردلينكاج_الجوريثمس_نص_سميث_واتيرمان_سيميلاريتي` | `recordlinkage.algorithms.string.smith_waterman_similarity` | دالة |
| `ريكوردلينكاج_الجوريثمس_نص_قجرام_سيميلاريتي` | `recordlinkage.algorithms.string.qgram_similarity` | دالة |
| `ريكوردلينكاج_الجوريثمس_نص_كوسين_سيميلاريتي` | `recordlinkage.algorithms.string.cosine_similarity` | دالة |
| `ريكوردلينكاج_الجوريثمس_نص_ليفينشتين_سيميلاريتي` | `recordlinkage.algorithms.string.levenshtein_similarity` | دالة |
| `ريكوردلينكاج_الجوريثمس_ينديكسينج_عشوائي_أزواج_ويث_ريبلاسيمينت` | `recordlinkage.algorithms.indexing.random_pairs_with_replacement` | دالة |
| `ريكوردلينكاج_الجوريثمس_ينديكسينج_عشوائي_أزواج_ويثاوت_ريبلاسيمينت` | `recordlinkage.algorithms.indexing.random_pairs_without_replacement` | دالة |
| `ريكوردلينكاج_الجوريثمس_ينديكسينج_عشوائي_أزواج_ويثاوت_ريبلاسيمينت_لو_ميموري` | `recordlinkage.algorithms.indexing.random_pairs_without_replacement_low_memory` | دالة |
| `ريكوردلينكاج_انوتاتيون_اقرأ_انوتاتيون_ملف` | `recordlinkage.annotation.read_annotation_file` | دالة |
| `ريكوردلينكاج_انوتاتيون_اكتب_انوتاتيون_ملف` | `recordlinkage.annotation.write_annotation_file` | دالة |
| `ريكوردلينكاج_انوتاتيون_انوتاتيون_غلاف` | `recordlinkage.annotation.AnnotationWrapper` | دالة |
| `ريكوردلينكاج_انوتاتيون_انوتاتيون_غلاف_إلى_ملف` | `recordlinkage.annotation.AnnotationWrapper.to_file` | دالة |
| `ريكوردلينكاج_انوتاتيون_انوتاتيون_نتيجة` | `recordlinkage.annotation.AnnotationResult` | دالة |
| `ريكوردلينكاج_انوتاتيون_انوتاتيون_نتيجة_فروم_قاموس` | `recordlinkage.annotation.AnnotationResult.from_dict` | دالة |
| `ريكوردلينكاج_انوتاتيون_انوتاتيون_نتيجة_فروم_ملف` | `recordlinkage.annotation.AnnotationResult.from_file` | دالة |
| `ريكوردلينكاج_بريبروسيسينج_كلينينج_فونينومبيرس` | `recordlinkage.preprocessing.cleaning.phonenumbers` | دالة |
| `ريكوردلينكاج_بريبروسيسينج_كلينينج_قيمة_وكورينك` | `recordlinkage.preprocessing.cleaning.value_occurence` | دالة |
| `ريكوردلينكاج_بريبروسيسينج_كلينينج_كلين` | `recordlinkage.preprocessing.cleaning.clean` | دالة |
| `ريكوردلينكاج_بريبروسيسينج_ينكودينج_فونيتيك` | `recordlinkage.preprocessing.encoding.phonetic` | دالة |
| `ريكوردلينكاج_داتاسيتس_جينيرات_بيناري_فيكتورس` | `recordlinkage.datasets.generate.binary_vectors` | دالة |
| `ريكوردلينكاج_داتاسيتس_فيبرل_حمّل_فيبرل_1` | `recordlinkage.datasets.febrl.load_febrl1` | دالة |
| `ريكوردلينكاج_داتاسيتس_فيبرل_حمّل_فيبرل_2` | `recordlinkage.datasets.febrl.load_febrl2` | دالة |
| `ريكوردلينكاج_داتاسيتس_فيبرل_حمّل_فيبرل_3` | `recordlinkage.datasets.febrl.load_febrl3` | دالة |
| `ريكوردلينكاج_داتاسيتس_فيبرل_حمّل_فيبرل_4` | `recordlinkage.datasets.febrl.load_febrl4` | دالة |
| `ريكوردلينكاج_داتاسيتس_يكستيرنال_امسح_بيانات_هوم` | `recordlinkage.datasets.external.clear_data_home` | دالة |
| `ريكوردلينكاج_داتاسيتس_يكستيرنال_جلب_بيانات_هوم` | `recordlinkage.datasets.external.get_data_home` | دالة |
| `ريكوردلينكاج_داتاسيتس_يكستيرنال_حمّل_كريبسريجيستير` | `recordlinkage.datasets.external.load_krebsregister` | دالة |
| `ريكوردلينكاج_رل_تسجيل_جلب_فيربوسيتي` | `recordlinkage.rl_logging.get_verbosity` | دالة |
| `ريكوردلينكاج_رل_تسجيل_ضبط_فيربوسيتي` | `recordlinkage.rl_logging.set_verbosity` | دالة |
| `ريكوردلينكاج_ستاندارديس_فونيتيك` | `recordlinkage.standardise.phonetic` | دالة |
| `ريكوردلينكاج_ستاندارديس_فونينومبيرس` | `recordlinkage.standardise.phonenumbers` | دالة |
| `ريكوردلينكاج_ستاندارديس_قيمة_وكورينك` | `recordlinkage.standardise.value_occurence` | دالة |
| `ريكوردلينكاج_ستاندارديس_كلين` | `recordlinkage.standardise.clean` | دالة |
| `ريكوردلينكاج_فهرس_بلوك` | `recordlinkage.index.Block` | دالة |
| `ريكوردلينكاج_فهرس_عشوائي` | `recordlinkage.index.Random` | دالة |
| `ريكوردلينكاج_فهرس_فول` | `recordlinkage.index.Full` | دالة |
| `ريكوردلينكاج_فهرس_مرتب_نيغباورهود` | `recordlinkage.index.SortedNeighbourhood` | دالة |
| `ريكوردلينكاج_كلاسيفيرس_ECM_كلاسيفير` | `recordlinkage.classifiers.ECMClassifier` | دالة |
| `ريكوردلينكاج_كلاسيفيرس_ECM_كلاسيفير_فيت` | `recordlinkage.classifiers.ECMClassifier.fit` | دالة |
| `ريكوردلينكاج_كلاسيفيرس_K_مينس_كلاسيفير` | `recordlinkage.classifiers.KMeansClassifier` | دالة |
| `ريكوردلينكاج_كلاسيفيرس_K_مينس_كلاسيفير_بروب` | `recordlinkage.classifiers.KMeansClassifier.prob` | دالة |
| `ريكوردلينكاج_كلاسيفيرس_SVM_كلاسيفير` | `recordlinkage.classifiers.SVMClassifier` | دالة |
| `ريكوردلينكاج_كلاسيفيرس_SVM_كلاسيفير_بروب` | `recordlinkage.classifiers.SVMClassifier.prob` | دالة |
| `ريكوردلينكاج_كلاسيفيرس_فيليجي_سونتير` | `recordlinkage.classifiers.FellegiSunter` | دالة |
| `ريكوردلينكاج_كلاسيفيرس_لوجيستيك_ريجريسيون_كلاسيفير` | `recordlinkage.classifiers.LogisticRegressionClassifier` | دالة |
| `ريكوردلينكاج_كلاسيفيرس_نيف_بيس_كلاسيفير` | `recordlinkage.classifiers.NaiveBayesClassifier` | دالة |
| `ريكوردلينكاج_كلاسيفيرس_نيف_بيس_كلاسيفير_فيت` | `recordlinkage.classifiers.NaiveBayesClassifier.fit` | دالة |
| `ريكوردلينكاج_كومبار_تاريخ` | `recordlinkage.compare.Date` | دالة |
| `ريكوردلينكاج_كومبار_جيوجرافيك` | `recordlinkage.compare.Geographic` | دالة |
| `ريكوردلينكاج_كومبار_فاريابل` | `recordlinkage.compare.Variable` | دالة |
| `ريكوردلينكاج_كومبار_فاريابل_A` | `recordlinkage.compare.VariableA` | دالة |
| `ريكوردلينكاج_كومبار_فاريابل_B` | `recordlinkage.compare.VariableB` | دالة |
| `ريكوردلينكاج_كومبار_فريكوينسي` | `recordlinkage.compare.Frequency` | دالة |
| `ريكوردلينكاج_كومبار_فريكوينسي_A` | `recordlinkage.compare.FrequencyA` | دالة |
| `ريكوردلينكاج_كومبار_فريكوينسي_B` | `recordlinkage.compare.FrequencyB` | دالة |
| `ريكوردلينكاج_كومبار_نص` | `recordlinkage.compare.String` | دالة |
| `ريكوردلينكاج_كومبار_نوميريك` | `recordlinkage.compare.Numeric` | دالة |
| `ريكوردلينكاج_كومبار_يكساكت` | `recordlinkage.compare.Exact` | دالة |
| `ريكوردلينكاج_كونتريب_فهرس_نيغباورهودبلوك_نيغباورهودبلوك_نيغباورهود_بلوك` | `recordlinkage.contrib.index.neighbourhoodblock.neighbourhoodblock.NeighbourhoodBlock` | دالة |
| `ريكوردلينكاج_كونتريب_كومبار_عشوائي_عشوائي_عشوائي_ديسكريت` | `recordlinkage.contrib.compare.random.random.RandomDiscrete` | دالة |
| `ريكوردلينكاج_كونتريب_كومبار_عشوائي_عشوائي_عشوائي_ديسكريت_كومبوت` | `recordlinkage.contrib.compare.random.random.RandomDiscrete.compute` | دالة |
| `ريكوردلينكاج_كونتريب_كومبار_عشوائي_عشوائي_عشوائي_كونتينواوس` | `recordlinkage.contrib.compare.random.random.RandomContinuous` | دالة |
| `ريكوردلينكاج_كونتريب_كومبار_عشوائي_عشوائي_عشوائي_كونتينواوس_كومبوت` | `recordlinkage.contrib.compare.random.random.RandomContinuous.compute` | دالة |
| `ريكوردلينكاج_ميسوريس_أقصى_أزواج` | `recordlinkage.measures.max_pairs` | دالة |
| `ريكوردلينكاج_ميسوريس_اكوراسي` | `recordlinkage.measures.accuracy` | دالة |
| `ريكوردلينكاج_ميسوريس_بريسيسيون` | `recordlinkage.measures.precision` | دالة |
| `ريكوردلينكاج_ميسوريس_خطأ_بوسيتيفيس` | `recordlinkage.measures.false_positives` | دالة |
| `ريكوردلينكاج_ميسوريس_خطأ_نيجاتيفيس` | `recordlinkage.measures.false_negatives` | دالة |
| `ريكوردلينكاج_ميسوريس_ريدوكتيون_راتيو` | `recordlinkage.measures.reduction_ratio` | دالة |
| `ريكوردلينكاج_ميسوريس_ريكال` | `recordlinkage.measures.recall` | دالة |
| `ريكوردلينكاج_ميسوريس_سبيسيفيسيتي` | `recordlinkage.measures.specificity` | دالة |
| `ريكوردلينكاج_ميسوريس_صحيح_بوسيتيفيس` | `recordlinkage.measures.true_positives` | دالة |
| `ريكوردلينكاج_ميسوريس_صحيح_نيجاتيفيس` | `recordlinkage.measures.true_negatives` | دالة |
| `ريكوردلينكاج_ميسوريس_فسكور` | `recordlinkage.measures.fscore` | دالة |
| `ريكوردلينكاج_ميسوريس_فول_فهرس_حجم` | `recordlinkage.measures.full_index_size` | دالة |
| `ريكوردلينكاج_ميسوريس_كونفوسيون_ماتريكس` | `recordlinkage.measures.confusion_matrix` | دالة |
| `ريكوردلينكاج_نيتورك_كونيكتيد_كومبونينتس` | `recordlinkage.network.ConnectedComponents` | دالة |
| `ريكوردلينكاج_نيتورك_كونيكتيد_كومبونينتس_كومبوت` | `recordlinkage.network.ConnectedComponents.compute` | دالة |
| `ريكوردلينكاج_نيتورك_واحد_إلى_كثير_لينكينج` | `recordlinkage.network.OneToManyLinking` | دالة |
| `ريكوردلينكاج_نيتورك_واحد_إلى_كثير_لينكينج_كومبوت` | `recordlinkage.network.OneToManyLinking.compute` | دالة |
| `ريكوردلينكاج_نيتورك_واحد_إلى_واحد_لينكينج` | `recordlinkage.network.OneToOneLinking` | دالة |
| `ريكوردلينكاج_نيتورك_واحد_إلى_واحد_لينكينج_كومبوت` | `recordlinkage.network.OneToOneLinking.compute` | دالة |
| `ريكوردلينكاج_وتيلس_جلب_طول` | `recordlinkage.utils.get_length` | دالة |
| `ريكوردلينكاج_وتيلس_ديبريكاتيون_هيلبير` | `recordlinkage.utils.DeprecationHelper` | دالة |
| `ريكوردلينكاج_وتيلس_ريتورن_نوع_ديبريكاتور` | `recordlinkage.utils.return_type_deprecator` | دالة |
| `ريكوردلينكاج_وتيلس_فرام_ينديكسينج` | `recordlinkage.utils.frame_indexing` | دالة |
| `ريكوردلينكاج_وتيلس_فريد` | `recordlinkage.utils.unique` | دالة |
| `ريكوردلينكاج_وتيلس_فهرس_خطأ` | `recordlinkage.utils.IndexError` | دالة |
| `ريكوردلينكاج_وتيلس_فهرس_قسّم` | `recordlinkage.utils.index_split` | دالة |
| `ريكوردلينكاج_وتيلس_فيلنا` | `recordlinkage.utils.fillna` | دالة |
| `ريكوردلينكاج_وتيلس_قسّم_فهرس` | `recordlinkage.utils.split_index` | دالة |
| `ريكوردلينكاج_وتيلس_ليرنينج_خطأ` | `recordlinkage.utils.LearningError` | دالة |
| `ريكوردلينكاج_وتيلس_ليستيفي` | `recordlinkage.utils.listify` | دالة |
| `ريكوردلينكاج_وتيلس_مولتي_فهرس_إلى_فرام` | `recordlinkage.utils.multi_index_to_frame` | دالة |
| `ريكوردلينكاج_وتيلس_ميرج_ديكتس` | `recordlinkage.utils.merge_dicts` | دالة |
| `ريكوردلينكاج_وتيلس_هل_لابيل_داتافرام` | `recordlinkage.utils.is_label_dataframe` | دالة |
| `ريكوردلينكاج_انوتاتيون_ستشيما_فيرسيون_لاتيست` | `recordlinkage.annotation.SCHEMA_VERSION_LATEST` | ثابت |
| `ريكوردلينكاج_رل_تسجيل_DEBUG` | `recordlinkage.rl_logging.DEBUG` | ثابت |
| `ريكوردلينكاج_رل_تسجيل_ERROR` | `recordlinkage.rl_logging.ERROR` | ثابت |
| `ريكوردلينكاج_رل_تسجيل_FATAL` | `recordlinkage.rl_logging.FATAL` | ثابت |
| `ريكوردلينكاج_رل_تسجيل_INFO` | `recordlinkage.rl_logging.INFO` | ثابت |
| `ريكوردلينكاج_رل_تسجيل_WARN` | `recordlinkage.rl_logging.WARN` | ثابت |
