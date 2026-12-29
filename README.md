Last updated: 2026-12-15

# مكتبة benchmark_tests للغة APL

مكتبة benchmark_tests للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `benchmark_tests`.

## التثبيت

```
عمار مكتبة تحميل benchmark_tests
```

أو من داخل مشروعك:

```apl
استورد benchmark_tests
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `benchmark_tests`، فلازم تكون متسطبة:

```
pip install mongita
```

## الكلمات اللي بتضيفها

**105 عنصراً عربياً** (الدوال: 95، الثوابت: 10).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بينتشمارك_تيستس_مونجيتا_اقرأ_كونسيرن_اقرأ_كونسيرن` | `benchmark_tests.mongita.read_concern.ReadConcern` | دالة |
| `بينتشمارك_تيستس_مونجيتا_اكتب_كونسيرن_اكتب_كونسيرن` | `benchmark_tests.mongita.write_concern.WriteConcern` | دالة |
| `بينتشمارك_تيستس_مونجيتا_داتاباس_داتاباس` | `benchmark_tests.mongita.database.Database` | دالة |
| `بينتشمارك_تيستس_مونجيتا_داتاباس_داتاباس_أسقط_كوليكتيون` | `benchmark_tests.mongita.database.Database.drop_collection` | دالة |
| `بينتشمارك_تيستس_مونجيتا_داتاباس_داتاباس_قائمة_كوليكتيون_ناميس` | `benchmark_tests.mongita.database.Database.list_collection_names` | دالة |
| `بينتشمارك_تيستس_مونجيتا_داتاباس_داتاباس_قائمة_كوليكتيونس` | `benchmark_tests.mongita.database.Database.list_collections` | دالة |
| `بينتشمارك_تيستس_مونجيتا_ريسولتس_أدرج_كثير_نتيجة` | `benchmark_tests.mongita.results.InsertManyResult` | دالة |
| `بينتشمارك_تيستس_مونجيتا_ريسولتس_أدرج_واحد_نتيجة` | `benchmark_tests.mongita.results.InsertOneResult` | دالة |
| `بينتشمارك_تيستس_مونجيتا_ريسولتس_احذف_نتيجة` | `benchmark_tests.mongita.results.DeleteResult` | دالة |
| `بينتشمارك_تيستس_مونجيتا_ريسولتس_حدّث_نتيجة` | `benchmark_tests.mongita.results.UpdateResult` | دالة |
| `بينتشمارك_تيستس_مونجيتا_كورسور_كورسور` | `benchmark_tests.mongita.cursor.Cursor` | دالة |
| `بينتشمارك_تيستس_مونجيتا_كورسور_كورسور_أغلق` | `benchmark_tests.mongita.cursor.Cursor.close` | دالة |
| `بينتشمارك_تيستس_مونجيتا_كورسور_كورسور_التالي` | `benchmark_tests.mongita.cursor.Cursor.next` | دالة |
| `بينتشمارك_تيستس_مونجيتا_كورسور_كورسور_حد` | `benchmark_tests.mongita.cursor.Cursor.limit` | دالة |
| `بينتشمارك_تيستس_مونجيتا_كورسور_كورسور_رتّب` | `benchmark_tests.mongita.cursor.Cursor.sort` | دالة |
| `بينتشمارك_تيستس_مونجيتا_كورسور_كورسور_سكيب` | `benchmark_tests.mongita.cursor.Cursor.skip` | دالة |
| `بينتشمارك_تيستس_مونجيتا_كورسور_كورسور_كلون` | `benchmark_tests.mongita.cursor.Cursor.clone` | دالة |
| `بينتشمارك_تيستس_مونجيتا_كوليكتيون_كوليكتيون` | `benchmark_tests.mongita.collection.Collection` | دالة |
| `بينتشمارك_تيستس_مونجيتا_كوليكتيون_كوليكتيون_أدرج_كثير` | `benchmark_tests.mongita.collection.Collection.insert_many` | دالة |
| `بينتشمارك_تيستس_مونجيتا_كوليكتيون_كوليكتيون_أدرج_واحد` | `benchmark_tests.mongita.collection.Collection.insert_one` | دالة |
| `بينتشمارك_تيستس_مونجيتا_كوليكتيون_كوليكتيون_أسقط_فهرس` | `benchmark_tests.mongita.collection.Collection.drop_index` | دالة |
| `بينتشمارك_تيستس_مونجيتا_كوليكتيون_كوليكتيون_إنشاء_فهرس` | `benchmark_tests.mongita.collection.Collection.create_index` | دالة |
| `بينتشمارك_تيستس_مونجيتا_كوليكتيون_كوليكتيون_احذف_كثير` | `benchmark_tests.mongita.collection.Collection.delete_many` | دالة |
| `بينتشمارك_تيستس_مونجيتا_كوليكتيون_كوليكتيون_احذف_واحد` | `benchmark_tests.mongita.collection.Collection.delete_one` | دالة |
| `بينتشمارك_تيستس_مونجيتا_كوليكتيون_كوليكتيون_جد` | `benchmark_tests.mongita.collection.Collection.find` | دالة |
| `بينتشمارك_تيستس_مونجيتا_كوليكتيون_كوليكتيون_جد_واحد` | `benchmark_tests.mongita.collection.Collection.find_one` | دالة |
| `بينتشمارك_تيستس_مونجيتا_كوليكتيون_كوليكتيون_حدّث_كثير` | `benchmark_tests.mongita.collection.Collection.update_many` | دالة |
| `بينتشمارك_تيستس_مونجيتا_كوليكتيون_كوليكتيون_حدّث_واحد` | `benchmark_tests.mongita.collection.Collection.update_one` | دالة |
| `بينتشمارك_تيستس_مونجيتا_كوليكتيون_كوليكتيون_ريبلاك_واحد` | `benchmark_tests.mongita.collection.Collection.replace_one` | دالة |
| `بينتشمارك_تيستس_مونجيتا_كوليكتيون_كوليكتيون_عدد_دوكومينتس` | `benchmark_tests.mongita.collection.Collection.count_documents` | دالة |
| `بينتشمارك_تيستس_مونجيتا_كوليكتيون_كوليكتيون_فهرس_ينفورماتيون` | `benchmark_tests.mongita.collection.Collection.index_information` | دالة |
| `بينتشمارك_تيستس_مونجيتا_كوليكتيون_كوليكتيون_مميز` | `benchmark_tests.mongita.collection.Collection.distinct` | دالة |
| `بينتشمارك_تيستس_مونجيتا_كوليكتيون_كوليكتيون_ويث_خيارات` | `benchmark_tests.mongita.collection.Collection.with_options` | دالة |
| `بينتشمارك_تيستس_مونجيتا_كوماند_كورسور_كوماند_كورسور` | `benchmark_tests.mongita.command_cursor.CommandCursor` | دالة |
| `بينتشمارك_تيستس_مونجيتا_كوماند_كورسور_كوماند_كورسور_أغلق` | `benchmark_tests.mongita.command_cursor.CommandCursor.close` | دالة |
| `بينتشمارك_تيستس_مونجيتا_كوماند_كورسور_كوماند_كورسور_التالي` | `benchmark_tests.mongita.command_cursor.CommandCursor.next` | دالة |
| `بينتشمارك_تيستس_مونجيتا_كومون_سوبورت_اليرت` | `benchmark_tests.mongita.common.support_alert` | دالة |
| `بينتشمارك_تيستس_مونجيتا_كومون_سيكور_فيلينام` | `benchmark_tests.mongita.common.secure_filename` | دالة |
| `بينتشمارك_تيستس_مونجيتا_كومون_ميتا_ستوراج_وبجيكت` | `benchmark_tests.mongita.common.MetaStorageObject` | دالة |
| `بينتشمارك_تيستس_مونجيتا_كومون_ميتا_ستوراج_وبجيكت_إلى_ستوراج` | `benchmark_tests.mongita.common.MetaStorageObject.to_storage` | دالة |
| `بينتشمارك_تيستس_مونجيتا_كومون_ميتا_ستوراج_وبجيكت_ديكود_ينديكسيس` | `benchmark_tests.mongita.common.MetaStorageObject.decode_indexes` | دالة |
| `بينتشمارك_تيستس_مونجيتا_كومون_ميتا_ستوراج_وبجيكت_فروم_ستوراج` | `benchmark_tests.mongita.common.MetaStorageObject.from_storage` | دالة |
| `بينتشمارك_تيستس_مونجيتا_كومون_وك_اسم` | `benchmark_tests.mongita.common.ok_name` | دالة |
| `بينتشمارك_تيستس_مونجيتا_مونجيتا_كلينت_مونجيتا_كلينت` | `benchmark_tests.mongita.mongita_client.MongitaClient` | دالة |
| `بينتشمارك_تيستس_مونجيتا_مونجيتا_كلينت_مونجيتا_كلينت_أسقط_داتاباس` | `benchmark_tests.mongita.mongita_client.MongitaClient.drop_database` | دالة |
| `بينتشمارك_تيستس_مونجيتا_مونجيتا_كلينت_مونجيتا_كلينت_أغلق` | `benchmark_tests.mongita.mongita_client.MongitaClient.close` | دالة |
| `بينتشمارك_تيستس_مونجيتا_مونجيتا_كلينت_مونجيتا_كلينت_ديسك` | `benchmark_tests.mongita.mongita_client.MongitaClientDisk` | دالة |
| `بينتشمارك_تيستس_مونجيتا_مونجيتا_كلينت_مونجيتا_كلينت_قائمة_داتاباس_ناميس` | `benchmark_tests.mongita.mongita_client.MongitaClient.list_database_names` | دالة |
| `بينتشمارك_تيستس_مونجيتا_مونجيتا_كلينت_مونجيتا_كلينت_قائمة_داتاباسيس` | `benchmark_tests.mongita.mongita_client.MongitaClient.list_databases` | دالة |
| `بينتشمارك_تيستس_مونجيتا_مونجيتا_كلينت_مونجيتا_كلينت_ميموري` | `benchmark_tests.mongita.mongita_client.MongitaClientMemory` | دالة |
| `بينتشمارك_تيستس_مونجيتا_يرورس_دوبليكات_مفتاح_خطأ` | `benchmark_tests.mongita.errors.DuplicateKeyError` | دالة |
| `بينتشمارك_تيستس_مونجيتا_يرورس_مونجيتا_خطأ` | `benchmark_tests.mongita.errors.MongitaError` | دالة |
| `بينتشمارك_تيستس_مونجيتا_يرورس_مونجيتا_نوت_يمبليمينتيد_خطأ` | `benchmark_tests.mongita.errors.MongitaNotImplementedError` | دالة |
| `بينتشمارك_تيستس_مونجيتا_يرورس_مونجيتا_نوت_يمبليمينتيد_خطأ_إنشاء` | `benchmark_tests.mongita.errors.MongitaNotImplementedError.create` | دالة |
| `بينتشمارك_تيستس_مونجيتا_يرورس_مونجيتا_نوت_يمبليمينتيد_خطأ_إنشاء_ديبر` | `benchmark_tests.mongita.errors.MongitaNotImplementedError.create_depr` | دالة |
| `بينتشمارك_تيستس_مونجيتا_يرورس_مونجيتا_نوت_يمبليمينتيد_خطأ_إنشاء_كلينت` | `benchmark_tests.mongita.errors.MongitaNotImplementedError.create_client` | دالة |
| `بينتشمارك_تيستس_مونجيتا_يرورس_وبيراتيون_فيلور` | `benchmark_tests.mongita.errors.OperationFailure` | دالة |
| `بينتشمارك_تيستس_مونجيتا_يرورس_ينفاليد_اسم` | `benchmark_tests.mongita.errors.InvalidName` | دالة |
| `بينتشمارك_تيستس_مونجيتا_يرورس_ينفاليد_وبيراتيون` | `benchmark_tests.mongita.errors.InvalidOperation` | دالة |
| `بينتشمارك_تيستس_مونجيتا_ينجينيس_ديسك_ينجين_ديسك_ينجين` | `benchmark_tests.mongita.engines.disk_engine.DiskEngine` | دالة |
| `بينتشمارك_تيستس_مونجيتا_ينجينيس_ديسك_ينجين_ديسك_ينجين_أغلق` | `benchmark_tests.mongita.engines.disk_engine.DiskEngine.close` | دالة |
| `بينتشمارك_تيستس_مونجيتا_ينجينيس_ديسك_ينجين_ديسك_ينجين_إنشاء` | `benchmark_tests.mongita.engines.disk_engine.DiskEngine.create` | دالة |
| `بينتشمارك_تيستس_مونجيتا_ينجينيس_ديسك_ينجين_ديسك_ينجين_إنشاء_مسار` | `benchmark_tests.mongita.engines.disk_engine.DiskEngine.create_path` | دالة |
| `بينتشمارك_تيستس_مونجيتا_ينجينيس_ديسك_ينجين_ديسك_ينجين_احذف_دوك` | `benchmark_tests.mongita.engines.disk_engine.DiskEngine.delete_doc` | دالة |
| `بينتشمارك_تيستس_مونجيتا_ينجينيس_ديسك_ينجين_ديسك_ينجين_احذف_دير` | `benchmark_tests.mongita.engines.disk_engine.DiskEngine.delete_dir` | دالة |
| `بينتشمارك_تيستس_مونجيتا_ينجينيس_ديسك_ينجين_ديسك_ينجين_بوت_دوك` | `benchmark_tests.mongita.engines.disk_engine.DiskEngine.put_doc` | دالة |
| `بينتشمارك_تيستس_مونجيتا_ينجينيس_ديسك_ينجين_ديسك_ينجين_بوت_ميتاداتا` | `benchmark_tests.mongita.engines.disk_engine.DiskEngine.put_metadata` | دالة |
| `بينتشمارك_تيستس_مونجيتا_ينجينيس_ديسك_ينجين_ديسك_ينجين_جلب_دوك` | `benchmark_tests.mongita.engines.disk_engine.DiskEngine.get_doc` | دالة |
| `بينتشمارك_تيستس_مونجيتا_ينجينيس_ديسك_ينجين_ديسك_ينجين_جلب_ميتاداتا` | `benchmark_tests.mongita.engines.disk_engine.DiskEngine.get_metadata` | دالة |
| `بينتشمارك_تيستس_مونجيتا_ينجينيس_ديسك_ينجين_ديسك_ينجين_دوك_يكسيستس` | `benchmark_tests.mongita.engines.disk_engine.DiskEngine.doc_exists` | دالة |
| `بينتشمارك_تيستس_مونجيتا_ينجينيس_ديسك_ينجين_ديسك_ينجين_قائمة_يدس` | `benchmark_tests.mongita.engines.disk_engine.DiskEngine.list_ids` | دالة |
| `بينتشمارك_تيستس_مونجيتا_ينجينيس_ميموري_ينجين_ميموري_ينجين` | `benchmark_tests.mongita.engines.memory_engine.MemoryEngine` | دالة |
| `بينتشمارك_تيستس_مونجيتا_ينجينيس_ميموري_ينجين_ميموري_ينجين_أغلق` | `benchmark_tests.mongita.engines.memory_engine.MemoryEngine.close` | دالة |
| `بينتشمارك_تيستس_مونجيتا_ينجينيس_ميموري_ينجين_ميموري_ينجين_إنشاء` | `benchmark_tests.mongita.engines.memory_engine.MemoryEngine.create` | دالة |
| `بينتشمارك_تيستس_مونجيتا_ينجينيس_ميموري_ينجين_ميموري_ينجين_إنشاء_مسار` | `benchmark_tests.mongita.engines.memory_engine.MemoryEngine.create_path` | دالة |
| `بينتشمارك_تيستس_مونجيتا_ينجينيس_ميموري_ينجين_ميموري_ينجين_احذف_دوك` | `benchmark_tests.mongita.engines.memory_engine.MemoryEngine.delete_doc` | دالة |
| `بينتشمارك_تيستس_مونجيتا_ينجينيس_ميموري_ينجين_ميموري_ينجين_احذف_دير` | `benchmark_tests.mongita.engines.memory_engine.MemoryEngine.delete_dir` | دالة |
| `بينتشمارك_تيستس_مونجيتا_ينجينيس_ميموري_ينجين_ميموري_ينجين_بوت_دوك` | `benchmark_tests.mongita.engines.memory_engine.MemoryEngine.put_doc` | دالة |
| `بينتشمارك_تيستس_مونجيتا_ينجينيس_ميموري_ينجين_ميموري_ينجين_بوت_ميتاداتا` | `benchmark_tests.mongita.engines.memory_engine.MemoryEngine.put_metadata` | دالة |
| `بينتشمارك_تيستس_مونجيتا_ينجينيس_ميموري_ينجين_ميموري_ينجين_جلب_دوك` | `benchmark_tests.mongita.engines.memory_engine.MemoryEngine.get_doc` | دالة |
| `بينتشمارك_تيستس_مونجيتا_ينجينيس_ميموري_ينجين_ميموري_ينجين_جلب_ميتاداتا` | `benchmark_tests.mongita.engines.memory_engine.MemoryEngine.get_metadata` | دالة |
| `بينتشمارك_تيستس_مونجيتا_ينجينيس_ميموري_ينجين_ميموري_ينجين_دوك_يكسيستس` | `benchmark_tests.mongita.engines.memory_engine.MemoryEngine.doc_exists` | دالة |
| `بينتشمارك_تيستس_مونجيتا_ينجينيس_ميموري_ينجين_ميموري_ينجين_قائمة_يدس` | `benchmark_tests.mongita.engines.memory_engine.MemoryEngine.list_ids` | دالة |
| `بينتشمارك_تيستس_مونجيتا_ينجينيس_ينجين_كومون_ينجين` | `benchmark_tests.mongita.engines.engine_common.Engine` | دالة |
| `بينتشمارك_تيستس_مونجيتا_ينجينيس_ينجين_كومون_ينجين_أغلق` | `benchmark_tests.mongita.engines.engine_common.Engine.close` | دالة |
| `بينتشمارك_تيستس_مونجيتا_ينجينيس_ينجين_كومون_ينجين_إنشاء_مسار` | `benchmark_tests.mongita.engines.engine_common.Engine.create_path` | دالة |
| `بينتشمارك_تيستس_مونجيتا_ينجينيس_ينجين_كومون_ينجين_احذف_دوك` | `benchmark_tests.mongita.engines.engine_common.Engine.delete_doc` | دالة |
| `بينتشمارك_تيستس_مونجيتا_ينجينيس_ينجين_كومون_ينجين_احذف_دير` | `benchmark_tests.mongita.engines.engine_common.Engine.delete_dir` | دالة |
| `بينتشمارك_تيستس_مونجيتا_ينجينيس_ينجين_كومون_ينجين_بوت_دوك` | `benchmark_tests.mongita.engines.engine_common.Engine.put_doc` | دالة |
| `بينتشمارك_تيستس_مونجيتا_ينجينيس_ينجين_كومون_ينجين_بوت_ميتاداتا` | `benchmark_tests.mongita.engines.engine_common.Engine.put_metadata` | دالة |
| `بينتشمارك_تيستس_مونجيتا_ينجينيس_ينجين_كومون_ينجين_جد_واحد_يد` | `benchmark_tests.mongita.engines.engine_common.Engine.find_one_id` | دالة |
| `بينتشمارك_تيستس_مونجيتا_ينجينيس_ينجين_كومون_ينجين_جلب_دوك` | `benchmark_tests.mongita.engines.engine_common.Engine.get_doc` | دالة |
| `بينتشمارك_تيستس_مونجيتا_ينجينيس_ينجين_كومون_ينجين_جلب_ميتاداتا` | `benchmark_tests.mongita.engines.engine_common.Engine.get_metadata` | دالة |
| `بينتشمارك_تيستس_مونجيتا_ينجينيس_ينجين_كومون_ينجين_دوك_يكسيستس` | `benchmark_tests.mongita.engines.engine_common.Engine.doc_exists` | دالة |
| `بينتشمارك_تيستس_مونجيتا_ينجينيس_ينجين_كومون_ينجين_قائمة_يدس` | `benchmark_tests.mongita.engines.engine_common.Engine.list_ids` | دالة |
| `بينتشمارك_تيستس_مونجيتا_اسيندينج` | `benchmark_tests.mongita.ASCENDING` | ثابت |
| `بينتشمارك_تيستس_مونجيتا_ديسيندينج` | `benchmark_tests.mongita.DESCENDING` | ثابت |
| `بينتشمارك_تيستس_مونجيتا_فيرسيون` | `benchmark_tests.mongita.VERSION` | ثابت |
| `بينتشمارك_تيستس_مونجيتا_كورسور_اسيندينج` | `benchmark_tests.mongita.cursor.ASCENDING` | ثابت |
| `بينتشمارك_تيستس_مونجيتا_كورسور_ديسيندينج` | `benchmark_tests.mongita.cursor.DESCENDING` | ثابت |
| `بينتشمارك_تيستس_مونجيتا_كوليكتيون_اسيندينج` | `benchmark_tests.mongita.collection.ASCENDING` | ثابت |
| `بينتشمارك_تيستس_مونجيتا_كوليكتيون_ديسيندينج` | `benchmark_tests.mongita.collection.DESCENDING` | ثابت |
| `بينتشمارك_تيستس_مونجيتا_كومون_اسيندينج` | `benchmark_tests.mongita.common.ASCENDING` | ثابت |
| `بينتشمارك_تيستس_مونجيتا_كومون_ديسيندينج` | `benchmark_tests.mongita.common.DESCENDING` | ثابت |
| `بينتشمارك_تيستس_مونجيتا_مونجيتا_كلينت_افتراضي_ستوراج_DIR` | `benchmark_tests.mongita.mongita_client.DEFAULT_STORAGE_DIR` | ثابت |
