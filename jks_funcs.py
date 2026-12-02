"""مولّد تلقائياً — مكتبة jks لـ APL.

مخازن مفاتيح جافا.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية jks، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

JKS_FUNCS = {
    "جي_كي_إس_بكس_بكس_تروستيد_سيرت_ينتري": "jks.bks.BksTrustedCertEntry",
    "جي_كي_إس_بكس_بكس_سيكريت_مفتاح_ينتري": "jks.bks.BksSecretKeyEntry",
    "جي_كي_إس_بكس_بكس_سيكريت_مفتاح_ينتري_ديكريبت": "jks.bks.BksSecretKeyEntry.decrypt",
    "جي_كي_إس_بكس_بكس_سيكريت_مفتاح_ينتري_يس_ديكريبتيد": "jks.bks.BksSecretKeyEntry.is_decrypted",
    "جي_كي_إس_بكس_بكس_سيليد_مفتاح_ينتري": "jks.bks.BksSealedKeyEntry",
    "جي_كي_إس_بكس_بكس_سيليد_مفتاح_ينتري_ديكريبت": "jks.bks.BksSealedKeyEntry.decrypt",
    "جي_كي_إس_بكس_بكس_سيليد_مفتاح_ينتري_يس_ديكريبتيد": "jks.bks.BksSealedKeyEntry.is_decrypted",
    "جي_كي_إس_بكس_بكس_مفتاح_ستور": "jks.bks.BksKeyStore",
    "جي_كي_إس_بكس_بكس_مفتاح_ستور_لودس": "jks.bks.BksKeyStore.loads",
    "جي_كي_إس_بكس_بكس_مفتاح_ينتري": "jks.bks.BksKeyEntry",
    "جي_كي_إس_بكس_بكس_مفتاح_ينتري_ديكريبت": "jks.bks.BksKeyEntry.decrypt",
    "جي_كي_إس_بكس_بكس_مفتاح_ينتري_نوع_2_نص": "jks.bks.BksKeyEntry.type2str",
    "جي_كي_إس_بكس_بكس_مفتاح_ينتري_يس_ديكريبتيد": "jks.bks.BksKeyEntry.is_decrypted",
    "جي_كي_إس_بكس_مجرد_بكس_ينتري": "jks.bks.AbstractBksEntry",
    "جي_كي_إس_بكس_وبير_مفتاح_ستور": "jks.bks.UberKeyStore",
    "جي_كي_إس_بكس_وبير_مفتاح_ستور_لودس": "jks.bks.UberKeyStore.loads",
    "جي_كي_إس_جكس_بريفات_مفتاح_ينتري": "jks.jks.PrivateKeyEntry",
    "جي_كي_إس_جكس_بريفات_مفتاح_ينتري_جديد": "jks.jks.PrivateKeyEntry.new",
    "جي_كي_إس_جكس_بريفات_مفتاح_ينتري_ديكريبت": "jks.jks.PrivateKeyEntry.decrypt",
    "جي_كي_إس_جكس_بريفات_مفتاح_ينتري_يس_ديكريبتيد": "jks.jks.PrivateKeyEntry.is_decrypted",
    "جي_كي_إس_جكس_بريفات_مفتاح_ينتري_ينكريبت": "jks.jks.PrivateKeyEntry.encrypt",
    "جي_كي_إس_جكس_تروستيد_سيرت_ينتري": "jks.jks.TrustedCertEntry",
    "جي_كي_إس_جكس_تروستيد_سيرت_ينتري_جديد": "jks.jks.TrustedCertEntry.new",
    "جي_كي_إس_جكس_تروستيد_سيرت_ينتري_ديكريبت": "jks.jks.TrustedCertEntry.decrypt",
    "جي_كي_إس_جكس_تروستيد_سيرت_ينتري_يس_ديكريبتيد": "jks.jks.TrustedCertEntry.is_decrypted",
    "جي_كي_إس_جكس_تروستيد_سيرت_ينتري_ينكريبت": "jks.jks.TrustedCertEntry.encrypt",
    "جي_كي_إس_جكس_سيكريت_مفتاح_ينتري": "jks.jks.SecretKeyEntry",
    "جي_كي_إس_جكس_سيكريت_مفتاح_ينتري_جديد": "jks.jks.SecretKeyEntry.new",
    "جي_كي_إس_جكس_سيكريت_مفتاح_ينتري_ديكريبت": "jks.jks.SecretKeyEntry.decrypt",
    "جي_كي_إس_جكس_سيكريت_مفتاح_ينتري_يس_ديكريبتيد": "jks.jks.SecretKeyEntry.is_decrypted",
    "جي_كي_إس_جكس_سيكريت_مفتاح_ينتري_ينكريبت": "jks.jks.SecretKeyEntry.encrypt",
    "جي_كي_إس_جكس_مفتاح_ستور": "jks.jks.KeyStore",
    "جي_كي_إس_جكس_مفتاح_ستور_جديد": "jks.jks.KeyStore.new",
    "جي_كي_إس_جكس_مفتاح_ستور_سافيس": "jks.jks.KeyStore.saves",
    "جي_كي_إس_جكس_مفتاح_ستور_لودس": "jks.jks.KeyStore.loads",
    "جي_كي_إس_رفك_2898_PBE_باراميتير": "jks.rfc2898.PBEParameter",
    "جي_كي_إس_رفك_7292_بكس_12_PBE_بارامس": "jks.rfc7292.Pkcs12PBEParams",
    "جي_كي_إس_رفك_7292_ديريف_مفتاح": "jks.rfc7292.derive_key",
    "جي_كي_إس_رفك_7292_ديكريبت_PBE_ويث_SHA_اند_3_مفتاح_تريبل_ديسكبك": "jks.rfc7292.decrypt_PBEWithSHAAnd3KeyTripleDESCBC",
    "جي_كي_إس_رفك_7292_ديكريبت_PBE_ويث_SHA_اند_توفيش_CBC": "jks.rfc7292.decrypt_PBEWithSHAAndTwofishCBC",
    "جي_كي_إس_رفك_7292_ينكريبت_PBE_ويث_SHA_اند_توفيش_CBC": "jks.rfc7292.encrypt_PBEWithSHAAndTwofishCBC",
    "جي_كي_إس_سون_كريبتو_جك_ب_ديكريبت": "jks.sun_crypto.jce_pbe_decrypt",
    "جي_كي_إس_سون_كريبتو_جكس_بكي_ديكريبت": "jks.sun_crypto.jks_pkey_decrypt",
    "جي_كي_إس_سون_كريبتو_جكس_بكي_ينكريبت": "jks.sun_crypto.jks_pkey_encrypt",
    "جي_كي_إس_وتيل_أضف_بكس_7_بادينج": "jks.util.add_pkcs7_padding",
    "جي_كي_إس_وتيل_اس_بيم": "jks.util.as_pem",
    "جي_كي_إس_وتيل_اس_هيكس": "jks.util.as_hex",
    "جي_كي_إس_وتيل_باد_بادينج_استثناء": "jks.util.BadPaddingException",
    "جي_كي_إس_وتيل_باد_بيانات_طول_استثناء": "jks.util.BadDataLengthException",
    "جي_كي_إس_وتيل_باد_كيستور_فورمات_استثناء": "jks.util.BadKeystoreFormatException",
    "جي_كي_إس_وتيل_باد_هاش_تشيك_استثناء": "jks.util.BadHashCheckException",
    "جي_كي_إس_وتيل_برينت_بيم": "jks.util.print_pem",
    "جي_كي_إس_وتيل_بكي_اس_بيم": "jks.util.pkey_as_pem",
    "جي_كي_إس_وتيل_بيتسترينج_إلى_بايتات": "jks.util.bitstring_to_bytes",
    "جي_كي_إس_وتيل_دوبليكات_الياس_استثناء": "jks.util.DuplicateAliasException",
    "جي_كي_إس_وتيل_ديكريبتيون_فيلور_استثناء": "jks.util.DecryptionFailureException",
    "جي_كي_إس_وتيل_ستريب_بكس_5_بادينج": "jks.util.strip_pkcs5_padding",
    "جي_كي_إس_وتيل_ستريب_بكس_7_بادينج": "jks.util.strip_pkcs7_padding",
    "جي_كي_إس_وتيل_كسور_بيتيريس": "jks.util.xor_bytearrays",
    "جي_كي_إس_وتيل_كيستور_استثناء": "jks.util.KeystoreException",
    "جي_كي_إس_وتيل_كيستور_سيجناتور_استثناء": "jks.util.KeystoreSignatureException",
    "جي_كي_إس_وتيل_مجرد_كيستور": "jks.util.AbstractKeystore",
    "جي_كي_إس_وتيل_مجرد_كيستور_حمّل": "jks.util.AbstractKeystore.load",
    "جي_كي_إس_وتيل_مجرد_كيستور_ساف": "jks.util.AbstractKeystore.save",
    "جي_كي_إس_وتيل_مجرد_كيستور_ينتري": "jks.util.AbstractKeystoreEntry",
    "جي_كي_إس_وتيل_مجرد_كيستور_ينتري_جديد": "jks.util.AbstractKeystoreEntry.new",
    "جي_كي_إس_وتيل_مجرد_كيستور_ينتري_ديكريبت": "jks.util.AbstractKeystoreEntry.decrypt",
    "جي_كي_إس_وتيل_مجرد_كيستور_ينتري_يس_ديكريبتيد": "jks.util.AbstractKeystoreEntry.is_decrypted",
    "جي_كي_إس_وتيل_مجرد_كيستور_ينتري_ينكريبت": "jks.util.AbstractKeystoreEntry.encrypt",
    "جي_كي_إس_وتيل_نوت_يت_ديكريبتيد_استثناء": "jks.util.NotYetDecryptedException",
    "جي_كي_إس_وتيل_ونسوبورتيد_كيستور_فيرسيون_استثناء": "jks.util.UnsupportedKeystoreVersionException",
    "جي_كي_إس_وتيل_ونسوبورتيد_كيستور_نوع_استثناء": "jks.util.UnsupportedKeystoreTypeException",
    "جي_كي_إس_وتيل_ونسوبورتيد_كيستور_ينتري_نوع_استثناء": "jks.util.UnsupportedKeystoreEntryTypeException",
    "جي_كي_إس_وتيل_ونسوبورتيد_مفتاح_فورمات_استثناء": "jks.util.UnsupportedKeyFormatException",
    "جي_كي_إس_وتيل_ونيكسبيكتيد_الجوريثم_استثناء": "jks.util.UnexpectedAlgorithmException",
    "جي_كي_إس_وتيل_ونيكسبيكتيد_جافا_نوع_استثناء": "jks.util.UnexpectedJavaTypeException",
    "جي_كي_إس_وتيل_ونيكسبيكتيد_مفتاح_ينكودينج_استثناء": "jks.util.UnexpectedKeyEncodingException",
}

JKS_CONSTS = {
    "جي_كي_إس_ENTRY_TYPE_KEY": "jks.ENTRY_TYPE_KEY",
    "جي_كي_إس_ENTRY_TYPE_سيرتيفيكات": "jks.ENTRY_TYPE_CERTIFICATE",
    "جي_كي_إس_ENTRY_TYPE_سيكريت": "jks.ENTRY_TYPE_SECRET",
    "جي_كي_إس_ENTRY_TYPE_سيليد": "jks.ENTRY_TYPE_SEALED",
    "جي_كي_إس_KEY_TYPE_بريفات": "jks.KEY_TYPE_PRIVATE",
    "جي_كي_إس_KEY_TYPE_بوبليك": "jks.KEY_TYPE_PUBLIC",
    "جي_كي_إس_KEY_TYPE_سيكريت": "jks.KEY_TYPE_SECRET",
    "جي_كي_إس_MAGIC_رقم_JCEKS": "jks.MAGIC_NUMBER_JCEKS",
    "جي_كي_إس_MAGIC_رقم_JKS": "jks.MAGIC_NUMBER_JKS",
    "جي_كي_إس_بكس_ENTRY_TYPE_KEY": "jks.bks.ENTRY_TYPE_KEY",
    "جي_كي_إس_بكس_ENTRY_TYPE_سيرتيفيكات": "jks.bks.ENTRY_TYPE_CERTIFICATE",
    "جي_كي_إس_بكس_ENTRY_TYPE_سيكريت": "jks.bks.ENTRY_TYPE_SECRET",
    "جي_كي_إس_بكس_ENTRY_TYPE_سيليد": "jks.bks.ENTRY_TYPE_SEALED",
    "جي_كي_إس_بكس_KEY_TYPE_بريفات": "jks.bks.KEY_TYPE_PRIVATE",
    "جي_كي_إس_بكس_KEY_TYPE_بوبليك": "jks.bks.KEY_TYPE_PUBLIC",
    "جي_كي_إس_بكس_KEY_TYPE_سيكريت": "jks.bks.KEY_TYPE_SECRET",
    "جي_كي_إس_جكس_MAGIC_رقم_JCEKS": "jks.jks.MAGIC_NUMBER_JCEKS",
    "جي_كي_إس_جكس_MAGIC_رقم_JKS": "jks.jks.MAGIC_NUMBER_JKS",
    "جي_كي_إس_جكس_سيجناتور_وهيتينينج": "jks.jks.SIGNATURE_WHITENING",
    "جي_كي_إس_رفك_7292_بوربوس_IV_ماتيريال": "jks.rfc7292.PURPOSE_IV_MATERIAL",
    "جي_كي_إس_رفك_7292_بوربوس_KEY_ماتيريال": "jks.rfc7292.PURPOSE_KEY_MATERIAL",
    "جي_كي_إس_رفك_7292_بوربوس_MAC_ماتيريال": "jks.rfc7292.PURPOSE_MAC_MATERIAL",
    "جي_كي_إس_سيجناتور_وهيتينينج": "jks.SIGNATURE_WHITENING",
}

IMPORT_MODULES = ['jks', 'jks.bks', 'jks.jks', 'jks.rfc2898', 'jks.rfc7292', 'jks.sun_crypto', 'jks.util']
IMPORT_CHECK = r"(?<![\w.])(?:jks)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

JKS_HELP = [
    "# jks - مخازن مفاتيح جافا",
]

_JKS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _jks_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in JKS_CONSTS:
        return JKS_CONSTS[word]
    if word in JKS_FUNCS:
        return JKS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def JKS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _JKS_TOKEN.sub(_jks_replace, text)
