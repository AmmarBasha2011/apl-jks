Last updated: 2026-12-02

# مكتبة jks للغة APL

مخازن مفاتيح جافا. كلمات عربية للغة APL تلف حزمة Python الحقيقية `jks`.

## التثبيت

```
عمار مكتبة تحميل jks
```

أو من داخل مشروعك:

```apl
استورد jks
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `jks`، فلازم تكون متسطبة:

```
pip install pyjks
```

## الكلمات اللي بتضيفها

**100 عنصراً عربياً** (الدوال: 77، الثوابت: 23).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `جي_كي_إس_بكس_بكس_تروستيد_سيرت_ينتري` | `jks.bks.BksTrustedCertEntry` | دالة |
| `جي_كي_إس_بكس_بكس_سيكريت_مفتاح_ينتري` | `jks.bks.BksSecretKeyEntry` | دالة |
| `جي_كي_إس_بكس_بكس_سيكريت_مفتاح_ينتري_ديكريبت` | `jks.bks.BksSecretKeyEntry.decrypt` | دالة |
| `جي_كي_إس_بكس_بكس_سيكريت_مفتاح_ينتري_يس_ديكريبتيد` | `jks.bks.BksSecretKeyEntry.is_decrypted` | دالة |
| `جي_كي_إس_بكس_بكس_سيليد_مفتاح_ينتري` | `jks.bks.BksSealedKeyEntry` | دالة |
| `جي_كي_إس_بكس_بكس_سيليد_مفتاح_ينتري_ديكريبت` | `jks.bks.BksSealedKeyEntry.decrypt` | دالة |
| `جي_كي_إس_بكس_بكس_سيليد_مفتاح_ينتري_يس_ديكريبتيد` | `jks.bks.BksSealedKeyEntry.is_decrypted` | دالة |
| `جي_كي_إس_بكس_بكس_مفتاح_ستور` | `jks.bks.BksKeyStore` | دالة |
| `جي_كي_إس_بكس_بكس_مفتاح_ستور_لودس` | `jks.bks.BksKeyStore.loads` | دالة |
| `جي_كي_إس_بكس_بكس_مفتاح_ينتري` | `jks.bks.BksKeyEntry` | دالة |
| `جي_كي_إس_بكس_بكس_مفتاح_ينتري_ديكريبت` | `jks.bks.BksKeyEntry.decrypt` | دالة |
| `جي_كي_إس_بكس_بكس_مفتاح_ينتري_نوع_2_نص` | `jks.bks.BksKeyEntry.type2str` | دالة |
| `جي_كي_إس_بكس_بكس_مفتاح_ينتري_يس_ديكريبتيد` | `jks.bks.BksKeyEntry.is_decrypted` | دالة |
| `جي_كي_إس_بكس_مجرد_بكس_ينتري` | `jks.bks.AbstractBksEntry` | دالة |
| `جي_كي_إس_بكس_وبير_مفتاح_ستور` | `jks.bks.UberKeyStore` | دالة |
| `جي_كي_إس_بكس_وبير_مفتاح_ستور_لودس` | `jks.bks.UberKeyStore.loads` | دالة |
| `جي_كي_إس_جكس_بريفات_مفتاح_ينتري` | `jks.jks.PrivateKeyEntry` | دالة |
| `جي_كي_إس_جكس_بريفات_مفتاح_ينتري_جديد` | `jks.jks.PrivateKeyEntry.new` | دالة |
| `جي_كي_إس_جكس_بريفات_مفتاح_ينتري_ديكريبت` | `jks.jks.PrivateKeyEntry.decrypt` | دالة |
| `جي_كي_إس_جكس_بريفات_مفتاح_ينتري_يس_ديكريبتيد` | `jks.jks.PrivateKeyEntry.is_decrypted` | دالة |
| `جي_كي_إس_جكس_بريفات_مفتاح_ينتري_ينكريبت` | `jks.jks.PrivateKeyEntry.encrypt` | دالة |
| `جي_كي_إس_جكس_تروستيد_سيرت_ينتري` | `jks.jks.TrustedCertEntry` | دالة |
| `جي_كي_إس_جكس_تروستيد_سيرت_ينتري_جديد` | `jks.jks.TrustedCertEntry.new` | دالة |
| `جي_كي_إس_جكس_تروستيد_سيرت_ينتري_ديكريبت` | `jks.jks.TrustedCertEntry.decrypt` | دالة |
| `جي_كي_إس_جكس_تروستيد_سيرت_ينتري_يس_ديكريبتيد` | `jks.jks.TrustedCertEntry.is_decrypted` | دالة |
| `جي_كي_إس_جكس_تروستيد_سيرت_ينتري_ينكريبت` | `jks.jks.TrustedCertEntry.encrypt` | دالة |
| `جي_كي_إس_جكس_سيكريت_مفتاح_ينتري` | `jks.jks.SecretKeyEntry` | دالة |
| `جي_كي_إس_جكس_سيكريت_مفتاح_ينتري_جديد` | `jks.jks.SecretKeyEntry.new` | دالة |
| `جي_كي_إس_جكس_سيكريت_مفتاح_ينتري_ديكريبت` | `jks.jks.SecretKeyEntry.decrypt` | دالة |
| `جي_كي_إس_جكس_سيكريت_مفتاح_ينتري_يس_ديكريبتيد` | `jks.jks.SecretKeyEntry.is_decrypted` | دالة |
| `جي_كي_إس_جكس_سيكريت_مفتاح_ينتري_ينكريبت` | `jks.jks.SecretKeyEntry.encrypt` | دالة |
| `جي_كي_إس_جكس_مفتاح_ستور` | `jks.jks.KeyStore` | دالة |
| `جي_كي_إس_جكس_مفتاح_ستور_جديد` | `jks.jks.KeyStore.new` | دالة |
| `جي_كي_إس_جكس_مفتاح_ستور_سافيس` | `jks.jks.KeyStore.saves` | دالة |
| `جي_كي_إس_جكس_مفتاح_ستور_لودس` | `jks.jks.KeyStore.loads` | دالة |
| `جي_كي_إس_رفك_2898_PBE_باراميتير` | `jks.rfc2898.PBEParameter` | دالة |
| `جي_كي_إس_رفك_7292_بكس_12_PBE_بارامس` | `jks.rfc7292.Pkcs12PBEParams` | دالة |
| `جي_كي_إس_رفك_7292_ديريف_مفتاح` | `jks.rfc7292.derive_key` | دالة |
| `جي_كي_إس_رفك_7292_ديكريبت_PBE_ويث_SHA_اند_3_مفتاح_تريبل_ديسكبك` | `jks.rfc7292.decrypt_PBEWithSHAAnd3KeyTripleDESCBC` | دالة |
| `جي_كي_إس_رفك_7292_ديكريبت_PBE_ويث_SHA_اند_توفيش_CBC` | `jks.rfc7292.decrypt_PBEWithSHAAndTwofishCBC` | دالة |
| `جي_كي_إس_رفك_7292_ينكريبت_PBE_ويث_SHA_اند_توفيش_CBC` | `jks.rfc7292.encrypt_PBEWithSHAAndTwofishCBC` | دالة |
| `جي_كي_إس_سون_كريبتو_جك_ب_ديكريبت` | `jks.sun_crypto.jce_pbe_decrypt` | دالة |
| `جي_كي_إس_سون_كريبتو_جكس_بكي_ديكريبت` | `jks.sun_crypto.jks_pkey_decrypt` | دالة |
| `جي_كي_إس_سون_كريبتو_جكس_بكي_ينكريبت` | `jks.sun_crypto.jks_pkey_encrypt` | دالة |
| `جي_كي_إس_وتيل_أضف_بكس_7_بادينج` | `jks.util.add_pkcs7_padding` | دالة |
| `جي_كي_إس_وتيل_اس_بيم` | `jks.util.as_pem` | دالة |
| `جي_كي_إس_وتيل_اس_هيكس` | `jks.util.as_hex` | دالة |
| `جي_كي_إس_وتيل_باد_بادينج_استثناء` | `jks.util.BadPaddingException` | دالة |
| `جي_كي_إس_وتيل_باد_بيانات_طول_استثناء` | `jks.util.BadDataLengthException` | دالة |
| `جي_كي_إس_وتيل_باد_كيستور_فورمات_استثناء` | `jks.util.BadKeystoreFormatException` | دالة |
| `جي_كي_إس_وتيل_باد_هاش_تشيك_استثناء` | `jks.util.BadHashCheckException` | دالة |
| `جي_كي_إس_وتيل_برينت_بيم` | `jks.util.print_pem` | دالة |
| `جي_كي_إس_وتيل_بكي_اس_بيم` | `jks.util.pkey_as_pem` | دالة |
| `جي_كي_إس_وتيل_بيتسترينج_إلى_بايتات` | `jks.util.bitstring_to_bytes` | دالة |
| `جي_كي_إس_وتيل_دوبليكات_الياس_استثناء` | `jks.util.DuplicateAliasException` | دالة |
| `جي_كي_إس_وتيل_ديكريبتيون_فيلور_استثناء` | `jks.util.DecryptionFailureException` | دالة |
| `جي_كي_إس_وتيل_ستريب_بكس_5_بادينج` | `jks.util.strip_pkcs5_padding` | دالة |
| `جي_كي_إس_وتيل_ستريب_بكس_7_بادينج` | `jks.util.strip_pkcs7_padding` | دالة |
| `جي_كي_إس_وتيل_كسور_بيتيريس` | `jks.util.xor_bytearrays` | دالة |
| `جي_كي_إس_وتيل_كيستور_استثناء` | `jks.util.KeystoreException` | دالة |
| `جي_كي_إس_وتيل_كيستور_سيجناتور_استثناء` | `jks.util.KeystoreSignatureException` | دالة |
| `جي_كي_إس_وتيل_مجرد_كيستور` | `jks.util.AbstractKeystore` | دالة |
| `جي_كي_إس_وتيل_مجرد_كيستور_حمّل` | `jks.util.AbstractKeystore.load` | دالة |
| `جي_كي_إس_وتيل_مجرد_كيستور_ساف` | `jks.util.AbstractKeystore.save` | دالة |
| `جي_كي_إس_وتيل_مجرد_كيستور_ينتري` | `jks.util.AbstractKeystoreEntry` | دالة |
| `جي_كي_إس_وتيل_مجرد_كيستور_ينتري_جديد` | `jks.util.AbstractKeystoreEntry.new` | دالة |
| `جي_كي_إس_وتيل_مجرد_كيستور_ينتري_ديكريبت` | `jks.util.AbstractKeystoreEntry.decrypt` | دالة |
| `جي_كي_إس_وتيل_مجرد_كيستور_ينتري_يس_ديكريبتيد` | `jks.util.AbstractKeystoreEntry.is_decrypted` | دالة |
| `جي_كي_إس_وتيل_مجرد_كيستور_ينتري_ينكريبت` | `jks.util.AbstractKeystoreEntry.encrypt` | دالة |
| `جي_كي_إس_وتيل_نوت_يت_ديكريبتيد_استثناء` | `jks.util.NotYetDecryptedException` | دالة |
| `جي_كي_إس_وتيل_ونسوبورتيد_كيستور_فيرسيون_استثناء` | `jks.util.UnsupportedKeystoreVersionException` | دالة |
| `جي_كي_إس_وتيل_ونسوبورتيد_كيستور_نوع_استثناء` | `jks.util.UnsupportedKeystoreTypeException` | دالة |
| `جي_كي_إس_وتيل_ونسوبورتيد_كيستور_ينتري_نوع_استثناء` | `jks.util.UnsupportedKeystoreEntryTypeException` | دالة |
| `جي_كي_إس_وتيل_ونسوبورتيد_مفتاح_فورمات_استثناء` | `jks.util.UnsupportedKeyFormatException` | دالة |
| `جي_كي_إس_وتيل_ونيكسبيكتيد_الجوريثم_استثناء` | `jks.util.UnexpectedAlgorithmException` | دالة |
| `جي_كي_إس_وتيل_ونيكسبيكتيد_جافا_نوع_استثناء` | `jks.util.UnexpectedJavaTypeException` | دالة |
| `جي_كي_إس_وتيل_ونيكسبيكتيد_مفتاح_ينكودينج_استثناء` | `jks.util.UnexpectedKeyEncodingException` | دالة |
| `جي_كي_إس_ENTRY_TYPE_KEY` | `jks.ENTRY_TYPE_KEY` | ثابت |
| `جي_كي_إس_ENTRY_TYPE_سيرتيفيكات` | `jks.ENTRY_TYPE_CERTIFICATE` | ثابت |
| `جي_كي_إس_ENTRY_TYPE_سيكريت` | `jks.ENTRY_TYPE_SECRET` | ثابت |
| `جي_كي_إس_ENTRY_TYPE_سيليد` | `jks.ENTRY_TYPE_SEALED` | ثابت |
| `جي_كي_إس_KEY_TYPE_بريفات` | `jks.KEY_TYPE_PRIVATE` | ثابت |
| `جي_كي_إس_KEY_TYPE_بوبليك` | `jks.KEY_TYPE_PUBLIC` | ثابت |
| `جي_كي_إس_KEY_TYPE_سيكريت` | `jks.KEY_TYPE_SECRET` | ثابت |
| `جي_كي_إس_MAGIC_رقم_JCEKS` | `jks.MAGIC_NUMBER_JCEKS` | ثابت |
| `جي_كي_إس_MAGIC_رقم_JKS` | `jks.MAGIC_NUMBER_JKS` | ثابت |
| `جي_كي_إس_بكس_ENTRY_TYPE_KEY` | `jks.bks.ENTRY_TYPE_KEY` | ثابت |
| `جي_كي_إس_بكس_ENTRY_TYPE_سيرتيفيكات` | `jks.bks.ENTRY_TYPE_CERTIFICATE` | ثابت |
| `جي_كي_إس_بكس_ENTRY_TYPE_سيكريت` | `jks.bks.ENTRY_TYPE_SECRET` | ثابت |
| `جي_كي_إس_بكس_ENTRY_TYPE_سيليد` | `jks.bks.ENTRY_TYPE_SEALED` | ثابت |
| `جي_كي_إس_بكس_KEY_TYPE_بريفات` | `jks.bks.KEY_TYPE_PRIVATE` | ثابت |
| `جي_كي_إس_بكس_KEY_TYPE_بوبليك` | `jks.bks.KEY_TYPE_PUBLIC` | ثابت |
| `جي_كي_إس_بكس_KEY_TYPE_سيكريت` | `jks.bks.KEY_TYPE_SECRET` | ثابت |
| `جي_كي_إس_جكس_MAGIC_رقم_JCEKS` | `jks.jks.MAGIC_NUMBER_JCEKS` | ثابت |
| `جي_كي_إس_جكس_MAGIC_رقم_JKS` | `jks.jks.MAGIC_NUMBER_JKS` | ثابت |
| `جي_كي_إس_جكس_سيجناتور_وهيتينينج` | `jks.jks.SIGNATURE_WHITENING` | ثابت |
| `جي_كي_إس_رفك_7292_بوربوس_IV_ماتيريال` | `jks.rfc7292.PURPOSE_IV_MATERIAL` | ثابت |
| `جي_كي_إس_رفك_7292_بوربوس_KEY_ماتيريال` | `jks.rfc7292.PURPOSE_KEY_MATERIAL` | ثابت |
| `جي_كي_إس_رفك_7292_بوربوس_MAC_ماتيريال` | `jks.rfc7292.PURPOSE_MAC_MATERIAL` | ثابت |
| `جي_كي_إس_سيجناتور_وهيتينينج` | `jks.SIGNATURE_WHITENING` | ثابت |
