"""مولّد تلقائياً — مكتبة benchmark_tests لـ APL.

مكتبة benchmark_tests للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية benchmark_tests، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BENCHMARK_TESTS_FUNCS = {
    "بينتشمارك_تيستس_مونجيتا_اقرأ_كونسيرن_اقرأ_كونسيرن": "benchmark_tests.mongita.read_concern.ReadConcern",
    "بينتشمارك_تيستس_مونجيتا_اكتب_كونسيرن_اكتب_كونسيرن": "benchmark_tests.mongita.write_concern.WriteConcern",
    "بينتشمارك_تيستس_مونجيتا_داتاباس_داتاباس": "benchmark_tests.mongita.database.Database",
    "بينتشمارك_تيستس_مونجيتا_داتاباس_داتاباس_أسقط_كوليكتيون": "benchmark_tests.mongita.database.Database.drop_collection",
    "بينتشمارك_تيستس_مونجيتا_داتاباس_داتاباس_قائمة_كوليكتيون_ناميس": "benchmark_tests.mongita.database.Database.list_collection_names",
    "بينتشمارك_تيستس_مونجيتا_داتاباس_داتاباس_قائمة_كوليكتيونس": "benchmark_tests.mongita.database.Database.list_collections",
    "بينتشمارك_تيستس_مونجيتا_ريسولتس_أدرج_كثير_نتيجة": "benchmark_tests.mongita.results.InsertManyResult",
    "بينتشمارك_تيستس_مونجيتا_ريسولتس_أدرج_واحد_نتيجة": "benchmark_tests.mongita.results.InsertOneResult",
    "بينتشمارك_تيستس_مونجيتا_ريسولتس_احذف_نتيجة": "benchmark_tests.mongita.results.DeleteResult",
    "بينتشمارك_تيستس_مونجيتا_ريسولتس_حدّث_نتيجة": "benchmark_tests.mongita.results.UpdateResult",
    "بينتشمارك_تيستس_مونجيتا_كورسور_كورسور": "benchmark_tests.mongita.cursor.Cursor",
    "بينتشمارك_تيستس_مونجيتا_كورسور_كورسور_أغلق": "benchmark_tests.mongita.cursor.Cursor.close",
    "بينتشمارك_تيستس_مونجيتا_كورسور_كورسور_التالي": "benchmark_tests.mongita.cursor.Cursor.next",
    "بينتشمارك_تيستس_مونجيتا_كورسور_كورسور_حد": "benchmark_tests.mongita.cursor.Cursor.limit",
    "بينتشمارك_تيستس_مونجيتا_كورسور_كورسور_رتّب": "benchmark_tests.mongita.cursor.Cursor.sort",
    "بينتشمارك_تيستس_مونجيتا_كورسور_كورسور_سكيب": "benchmark_tests.mongita.cursor.Cursor.skip",
    "بينتشمارك_تيستس_مونجيتا_كورسور_كورسور_كلون": "benchmark_tests.mongita.cursor.Cursor.clone",
    "بينتشمارك_تيستس_مونجيتا_كوليكتيون_كوليكتيون": "benchmark_tests.mongita.collection.Collection",
    "بينتشمارك_تيستس_مونجيتا_كوليكتيون_كوليكتيون_أدرج_كثير": "benchmark_tests.mongita.collection.Collection.insert_many",
    "بينتشمارك_تيستس_مونجيتا_كوليكتيون_كوليكتيون_أدرج_واحد": "benchmark_tests.mongita.collection.Collection.insert_one",
    "بينتشمارك_تيستس_مونجيتا_كوليكتيون_كوليكتيون_أسقط_فهرس": "benchmark_tests.mongita.collection.Collection.drop_index",
    "بينتشمارك_تيستس_مونجيتا_كوليكتيون_كوليكتيون_إنشاء_فهرس": "benchmark_tests.mongita.collection.Collection.create_index",
    "بينتشمارك_تيستس_مونجيتا_كوليكتيون_كوليكتيون_احذف_كثير": "benchmark_tests.mongita.collection.Collection.delete_many",
    "بينتشمارك_تيستس_مونجيتا_كوليكتيون_كوليكتيون_احذف_واحد": "benchmark_tests.mongita.collection.Collection.delete_one",
    "بينتشمارك_تيستس_مونجيتا_كوليكتيون_كوليكتيون_جد": "benchmark_tests.mongita.collection.Collection.find",
    "بينتشمارك_تيستس_مونجيتا_كوليكتيون_كوليكتيون_جد_واحد": "benchmark_tests.mongita.collection.Collection.find_one",
    "بينتشمارك_تيستس_مونجيتا_كوليكتيون_كوليكتيون_حدّث_كثير": "benchmark_tests.mongita.collection.Collection.update_many",
    "بينتشمارك_تيستس_مونجيتا_كوليكتيون_كوليكتيون_حدّث_واحد": "benchmark_tests.mongita.collection.Collection.update_one",
    "بينتشمارك_تيستس_مونجيتا_كوليكتيون_كوليكتيون_ريبلاك_واحد": "benchmark_tests.mongita.collection.Collection.replace_one",
    "بينتشمارك_تيستس_مونجيتا_كوليكتيون_كوليكتيون_عدد_دوكومينتس": "benchmark_tests.mongita.collection.Collection.count_documents",
    "بينتشمارك_تيستس_مونجيتا_كوليكتيون_كوليكتيون_فهرس_ينفورماتيون": "benchmark_tests.mongita.collection.Collection.index_information",
    "بينتشمارك_تيستس_مونجيتا_كوليكتيون_كوليكتيون_مميز": "benchmark_tests.mongita.collection.Collection.distinct",
    "بينتشمارك_تيستس_مونجيتا_كوليكتيون_كوليكتيون_ويث_خيارات": "benchmark_tests.mongita.collection.Collection.with_options",
    "بينتشمارك_تيستس_مونجيتا_كوماند_كورسور_كوماند_كورسور": "benchmark_tests.mongita.command_cursor.CommandCursor",
    "بينتشمارك_تيستس_مونجيتا_كوماند_كورسور_كوماند_كورسور_أغلق": "benchmark_tests.mongita.command_cursor.CommandCursor.close",
    "بينتشمارك_تيستس_مونجيتا_كوماند_كورسور_كوماند_كورسور_التالي": "benchmark_tests.mongita.command_cursor.CommandCursor.next",
    "بينتشمارك_تيستس_مونجيتا_كومون_سوبورت_اليرت": "benchmark_tests.mongita.common.support_alert",
    "بينتشمارك_تيستس_مونجيتا_كومون_سيكور_فيلينام": "benchmark_tests.mongita.common.secure_filename",
    "بينتشمارك_تيستس_مونجيتا_كومون_ميتا_ستوراج_وبجيكت": "benchmark_tests.mongita.common.MetaStorageObject",
    "بينتشمارك_تيستس_مونجيتا_كومون_ميتا_ستوراج_وبجيكت_إلى_ستوراج": "benchmark_tests.mongita.common.MetaStorageObject.to_storage",
    "بينتشمارك_تيستس_مونجيتا_كومون_ميتا_ستوراج_وبجيكت_ديكود_ينديكسيس": "benchmark_tests.mongita.common.MetaStorageObject.decode_indexes",
    "بينتشمارك_تيستس_مونجيتا_كومون_ميتا_ستوراج_وبجيكت_فروم_ستوراج": "benchmark_tests.mongita.common.MetaStorageObject.from_storage",
    "بينتشمارك_تيستس_مونجيتا_كومون_وك_اسم": "benchmark_tests.mongita.common.ok_name",
    "بينتشمارك_تيستس_مونجيتا_مونجيتا_كلينت_مونجيتا_كلينت": "benchmark_tests.mongita.mongita_client.MongitaClient",
    "بينتشمارك_تيستس_مونجيتا_مونجيتا_كلينت_مونجيتا_كلينت_أسقط_داتاباس": "benchmark_tests.mongita.mongita_client.MongitaClient.drop_database",
    "بينتشمارك_تيستس_مونجيتا_مونجيتا_كلينت_مونجيتا_كلينت_أغلق": "benchmark_tests.mongita.mongita_client.MongitaClient.close",
    "بينتشمارك_تيستس_مونجيتا_مونجيتا_كلينت_مونجيتا_كلينت_ديسك": "benchmark_tests.mongita.mongita_client.MongitaClientDisk",
    "بينتشمارك_تيستس_مونجيتا_مونجيتا_كلينت_مونجيتا_كلينت_قائمة_داتاباس_ناميس": "benchmark_tests.mongita.mongita_client.MongitaClient.list_database_names",
    "بينتشمارك_تيستس_مونجيتا_مونجيتا_كلينت_مونجيتا_كلينت_قائمة_داتاباسيس": "benchmark_tests.mongita.mongita_client.MongitaClient.list_databases",
    "بينتشمارك_تيستس_مونجيتا_مونجيتا_كلينت_مونجيتا_كلينت_ميموري": "benchmark_tests.mongita.mongita_client.MongitaClientMemory",
    "بينتشمارك_تيستس_مونجيتا_يرورس_دوبليكات_مفتاح_خطأ": "benchmark_tests.mongita.errors.DuplicateKeyError",
    "بينتشمارك_تيستس_مونجيتا_يرورس_مونجيتا_خطأ": "benchmark_tests.mongita.errors.MongitaError",
    "بينتشمارك_تيستس_مونجيتا_يرورس_مونجيتا_نوت_يمبليمينتيد_خطأ": "benchmark_tests.mongita.errors.MongitaNotImplementedError",
    "بينتشمارك_تيستس_مونجيتا_يرورس_مونجيتا_نوت_يمبليمينتيد_خطأ_إنشاء": "benchmark_tests.mongita.errors.MongitaNotImplementedError.create",
    "بينتشمارك_تيستس_مونجيتا_يرورس_مونجيتا_نوت_يمبليمينتيد_خطأ_إنشاء_ديبر": "benchmark_tests.mongita.errors.MongitaNotImplementedError.create_depr",
    "بينتشمارك_تيستس_مونجيتا_يرورس_مونجيتا_نوت_يمبليمينتيد_خطأ_إنشاء_كلينت": "benchmark_tests.mongita.errors.MongitaNotImplementedError.create_client",
    "بينتشمارك_تيستس_مونجيتا_يرورس_وبيراتيون_فيلور": "benchmark_tests.mongita.errors.OperationFailure",
    "بينتشمارك_تيستس_مونجيتا_يرورس_ينفاليد_اسم": "benchmark_tests.mongita.errors.InvalidName",
    "بينتشمارك_تيستس_مونجيتا_يرورس_ينفاليد_وبيراتيون": "benchmark_tests.mongita.errors.InvalidOperation",
    "بينتشمارك_تيستس_مونجيتا_ينجينيس_ديسك_ينجين_ديسك_ينجين": "benchmark_tests.mongita.engines.disk_engine.DiskEngine",
    "بينتشمارك_تيستس_مونجيتا_ينجينيس_ديسك_ينجين_ديسك_ينجين_أغلق": "benchmark_tests.mongita.engines.disk_engine.DiskEngine.close",
    "بينتشمارك_تيستس_مونجيتا_ينجينيس_ديسك_ينجين_ديسك_ينجين_إنشاء": "benchmark_tests.mongita.engines.disk_engine.DiskEngine.create",
    "بينتشمارك_تيستس_مونجيتا_ينجينيس_ديسك_ينجين_ديسك_ينجين_إنشاء_مسار": "benchmark_tests.mongita.engines.disk_engine.DiskEngine.create_path",
    "بينتشمارك_تيستس_مونجيتا_ينجينيس_ديسك_ينجين_ديسك_ينجين_احذف_دوك": "benchmark_tests.mongita.engines.disk_engine.DiskEngine.delete_doc",
    "بينتشمارك_تيستس_مونجيتا_ينجينيس_ديسك_ينجين_ديسك_ينجين_احذف_دير": "benchmark_tests.mongita.engines.disk_engine.DiskEngine.delete_dir",
    "بينتشمارك_تيستس_مونجيتا_ينجينيس_ديسك_ينجين_ديسك_ينجين_بوت_دوك": "benchmark_tests.mongita.engines.disk_engine.DiskEngine.put_doc",
    "بينتشمارك_تيستس_مونجيتا_ينجينيس_ديسك_ينجين_ديسك_ينجين_بوت_ميتاداتا": "benchmark_tests.mongita.engines.disk_engine.DiskEngine.put_metadata",
    "بينتشمارك_تيستس_مونجيتا_ينجينيس_ديسك_ينجين_ديسك_ينجين_جلب_دوك": "benchmark_tests.mongita.engines.disk_engine.DiskEngine.get_doc",
    "بينتشمارك_تيستس_مونجيتا_ينجينيس_ديسك_ينجين_ديسك_ينجين_جلب_ميتاداتا": "benchmark_tests.mongita.engines.disk_engine.DiskEngine.get_metadata",
    "بينتشمارك_تيستس_مونجيتا_ينجينيس_ديسك_ينجين_ديسك_ينجين_دوك_يكسيستس": "benchmark_tests.mongita.engines.disk_engine.DiskEngine.doc_exists",
    "بينتشمارك_تيستس_مونجيتا_ينجينيس_ديسك_ينجين_ديسك_ينجين_قائمة_يدس": "benchmark_tests.mongita.engines.disk_engine.DiskEngine.list_ids",
    "بينتشمارك_تيستس_مونجيتا_ينجينيس_ميموري_ينجين_ميموري_ينجين": "benchmark_tests.mongita.engines.memory_engine.MemoryEngine",
    "بينتشمارك_تيستس_مونجيتا_ينجينيس_ميموري_ينجين_ميموري_ينجين_أغلق": "benchmark_tests.mongita.engines.memory_engine.MemoryEngine.close",
    "بينتشمارك_تيستس_مونجيتا_ينجينيس_ميموري_ينجين_ميموري_ينجين_إنشاء": "benchmark_tests.mongita.engines.memory_engine.MemoryEngine.create",
    "بينتشمارك_تيستس_مونجيتا_ينجينيس_ميموري_ينجين_ميموري_ينجين_إنشاء_مسار": "benchmark_tests.mongita.engines.memory_engine.MemoryEngine.create_path",
    "بينتشمارك_تيستس_مونجيتا_ينجينيس_ميموري_ينجين_ميموري_ينجين_احذف_دوك": "benchmark_tests.mongita.engines.memory_engine.MemoryEngine.delete_doc",
    "بينتشمارك_تيستس_مونجيتا_ينجينيس_ميموري_ينجين_ميموري_ينجين_احذف_دير": "benchmark_tests.mongita.engines.memory_engine.MemoryEngine.delete_dir",
    "بينتشمارك_تيستس_مونجيتا_ينجينيس_ميموري_ينجين_ميموري_ينجين_بوت_دوك": "benchmark_tests.mongita.engines.memory_engine.MemoryEngine.put_doc",
    "بينتشمارك_تيستس_مونجيتا_ينجينيس_ميموري_ينجين_ميموري_ينجين_بوت_ميتاداتا": "benchmark_tests.mongita.engines.memory_engine.MemoryEngine.put_metadata",
    "بينتشمارك_تيستس_مونجيتا_ينجينيس_ميموري_ينجين_ميموري_ينجين_جلب_دوك": "benchmark_tests.mongita.engines.memory_engine.MemoryEngine.get_doc",
    "بينتشمارك_تيستس_مونجيتا_ينجينيس_ميموري_ينجين_ميموري_ينجين_جلب_ميتاداتا": "benchmark_tests.mongita.engines.memory_engine.MemoryEngine.get_metadata",
    "بينتشمارك_تيستس_مونجيتا_ينجينيس_ميموري_ينجين_ميموري_ينجين_دوك_يكسيستس": "benchmark_tests.mongita.engines.memory_engine.MemoryEngine.doc_exists",
    "بينتشمارك_تيستس_مونجيتا_ينجينيس_ميموري_ينجين_ميموري_ينجين_قائمة_يدس": "benchmark_tests.mongita.engines.memory_engine.MemoryEngine.list_ids",
    "بينتشمارك_تيستس_مونجيتا_ينجينيس_ينجين_كومون_ينجين": "benchmark_tests.mongita.engines.engine_common.Engine",
    "بينتشمارك_تيستس_مونجيتا_ينجينيس_ينجين_كومون_ينجين_أغلق": "benchmark_tests.mongita.engines.engine_common.Engine.close",
    "بينتشمارك_تيستس_مونجيتا_ينجينيس_ينجين_كومون_ينجين_إنشاء_مسار": "benchmark_tests.mongita.engines.engine_common.Engine.create_path",
    "بينتشمارك_تيستس_مونجيتا_ينجينيس_ينجين_كومون_ينجين_احذف_دوك": "benchmark_tests.mongita.engines.engine_common.Engine.delete_doc",
    "بينتشمارك_تيستس_مونجيتا_ينجينيس_ينجين_كومون_ينجين_احذف_دير": "benchmark_tests.mongita.engines.engine_common.Engine.delete_dir",
    "بينتشمارك_تيستس_مونجيتا_ينجينيس_ينجين_كومون_ينجين_بوت_دوك": "benchmark_tests.mongita.engines.engine_common.Engine.put_doc",
    "بينتشمارك_تيستس_مونجيتا_ينجينيس_ينجين_كومون_ينجين_بوت_ميتاداتا": "benchmark_tests.mongita.engines.engine_common.Engine.put_metadata",
    "بينتشمارك_تيستس_مونجيتا_ينجينيس_ينجين_كومون_ينجين_جد_واحد_يد": "benchmark_tests.mongita.engines.engine_common.Engine.find_one_id",
    "بينتشمارك_تيستس_مونجيتا_ينجينيس_ينجين_كومون_ينجين_جلب_دوك": "benchmark_tests.mongita.engines.engine_common.Engine.get_doc",
    "بينتشمارك_تيستس_مونجيتا_ينجينيس_ينجين_كومون_ينجين_جلب_ميتاداتا": "benchmark_tests.mongita.engines.engine_common.Engine.get_metadata",
    "بينتشمارك_تيستس_مونجيتا_ينجينيس_ينجين_كومون_ينجين_دوك_يكسيستس": "benchmark_tests.mongita.engines.engine_common.Engine.doc_exists",
    "بينتشمارك_تيستس_مونجيتا_ينجينيس_ينجين_كومون_ينجين_قائمة_يدس": "benchmark_tests.mongita.engines.engine_common.Engine.list_ids",
}

BENCHMARK_TESTS_CONSTS = {
    "بينتشمارك_تيستس_مونجيتا_اسيندينج": "benchmark_tests.mongita.ASCENDING",
    "بينتشمارك_تيستس_مونجيتا_ديسيندينج": "benchmark_tests.mongita.DESCENDING",
    "بينتشمارك_تيستس_مونجيتا_فيرسيون": "benchmark_tests.mongita.VERSION",
    "بينتشمارك_تيستس_مونجيتا_كورسور_اسيندينج": "benchmark_tests.mongita.cursor.ASCENDING",
    "بينتشمارك_تيستس_مونجيتا_كورسور_ديسيندينج": "benchmark_tests.mongita.cursor.DESCENDING",
    "بينتشمارك_تيستس_مونجيتا_كوليكتيون_اسيندينج": "benchmark_tests.mongita.collection.ASCENDING",
    "بينتشمارك_تيستس_مونجيتا_كوليكتيون_ديسيندينج": "benchmark_tests.mongita.collection.DESCENDING",
    "بينتشمارك_تيستس_مونجيتا_كومون_اسيندينج": "benchmark_tests.mongita.common.ASCENDING",
    "بينتشمارك_تيستس_مونجيتا_كومون_ديسيندينج": "benchmark_tests.mongita.common.DESCENDING",
    "بينتشمارك_تيستس_مونجيتا_مونجيتا_كلينت_افتراضي_ستوراج_DIR": "benchmark_tests.mongita.mongita_client.DEFAULT_STORAGE_DIR",
}

IMPORT_MODULES = ['benchmark_tests', 'benchmark_tests.mongita', 'benchmark_tests.mongita.collection', 'benchmark_tests.mongita.command_cursor', 'benchmark_tests.mongita.common', 'benchmark_tests.mongita.cursor', 'benchmark_tests.mongita.database', 'benchmark_tests.mongita.engines.disk_engine', 'benchmark_tests.mongita.engines.engine_common', 'benchmark_tests.mongita.engines.memory_engine', 'benchmark_tests.mongita.errors', 'benchmark_tests.mongita.mongita_client', 'benchmark_tests.mongita.mongitasync', 'benchmark_tests.mongita.read_concern', 'benchmark_tests.mongita.results', 'benchmark_tests.mongita.write_concern']
IMPORT_CHECK = r"(?<![\w.])(?:benchmark_tests)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BENCHMARK_TESTS_HELP = [
    "# benchmark_tests - مكتبة benchmark_tests للغة APL",
]

_BENCHMARK_TESTS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _benchmark_tests_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BENCHMARK_TESTS_CONSTS:
        return BENCHMARK_TESTS_CONSTS[word]
    if word in BENCHMARK_TESTS_FUNCS:
        return BENCHMARK_TESTS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BENCHMARK_TESTS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BENCHMARK_TESTS_TOKEN.sub(_benchmark_tests_replace, text)
