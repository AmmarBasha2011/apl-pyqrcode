"""مولّد تلقائياً — مكتبة pyqrcode لـ APL.

مكتبة pyqrcode للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pyqrcode، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYQRCODE_FUNCS = {
    "بيقركود_QR_كود": "pyqrcode.QRCode",
    "بيقركود_QR_كود_بنج": "pyqrcode.QRCode.png",
    "بيقركود_QR_كود_بنج_اس_أساس_64_نص": "pyqrcode.QRCode.png_as_base64_str",
    "بيقركود_QR_كود_تيرمينال": "pyqrcode.QRCode.terminal",
    "بيقركود_QR_كود_جلب_بنج_حجم": "pyqrcode.QRCode.get_png_size",
    "بيقركود_QR_كود_سفج": "pyqrcode.QRCode.svg",
    "بيقركود_QR_كود_شو": "pyqrcode.QRCode.show",
    "بيقركود_QR_كود_كسبم": "pyqrcode.QRCode.xbm",
    "بيقركود_QR_كود_نص": "pyqrcode.QRCode.text",
    "بيقركود_QR_كود_يبس": "pyqrcode.QRCode.eps",
    "بيقركود_إنشاء": "pyqrcode.create",
    "بيقركود_بويلدير_QR_كود_بويلدير": "pyqrcode.builder.QRCodeBuilder",
    "بيقركود_بويلدير_QR_كود_بويلدير_أضف_بوسيتيون_باتيرن": "pyqrcode.builder.QRCodeBuilder.add_position_pattern",
    "بيقركود_بويلدير_QR_كود_بويلدير_أضف_بيانات": "pyqrcode.builder.QRCodeBuilder.add_data",
    "بيقركود_بويلدير_QR_كود_بويلدير_أضف_ديتيكتيون_باتيرن": "pyqrcode.builder.QRCodeBuilder.add_detection_pattern",
    "بيقركود_بويلدير_QR_كود_بويلدير_أضف_فيرسيون_باتيرن": "pyqrcode.builder.QRCodeBuilder.add_version_pattern",
    "بيقركود_بويلدير_QR_كود_بويلدير_أضف_كلمات": "pyqrcode.builder.QRCodeBuilder.add_words",
    "بيقركود_بويلدير_QR_كود_بويلدير_أضف_نوع_باتيرن": "pyqrcode.builder.QRCodeBuilder.add_type_pattern",
    "بيقركود_بويلدير_QR_كود_بويلدير_بيناري_نص": "pyqrcode.builder.QRCodeBuilder.binary_string",
    "بيقركود_بويلدير_QR_كود_بويلدير_تشوس_بيست_ماسك": "pyqrcode.builder.QRCodeBuilder.choose_best_mask",
    "بيقركود_بويلدير_QR_كود_بويلدير_تيرمينات_بيتس": "pyqrcode.builder.QRCodeBuilder.terminate_bits",
    "بيقركود_بويلدير_QR_كود_بويلدير_جراوبير": "pyqrcode.builder.QRCodeBuilder.grouper",
    "بيقركود_بويلدير_QR_كود_بويلدير_جلب_بيانات_طول": "pyqrcode.builder.QRCodeBuilder.get_data_length",
    "بيقركود_بويلدير_QR_كود_بويلدير_ديليميت_كلمات": "pyqrcode.builder.QRCodeBuilder.delimit_words",
    "بيقركود_بويلدير_QR_كود_بويلدير_ماك_خطأ_بلوك": "pyqrcode.builder.QRCodeBuilder.make_error_block",
    "بيقركود_بويلدير_QR_كود_بويلدير_ماك_كود": "pyqrcode.builder.QRCodeBuilder.make_code",
    "بيقركود_بويلدير_QR_كود_بويلدير_ماك_ماسكس": "pyqrcode.builder.QRCodeBuilder.make_masks",
    "بيقركود_بويلدير_QR_كود_بويلدير_ينكود": "pyqrcode.builder.QRCodeBuilder.encode",
    "بيقركود_بويلدير_QR_كود_بويلدير_ينكود_الفانوميريك": "pyqrcode.builder.QRCodeBuilder.encode_alphanumeric",
    "بيقركود_بويلدير_QR_كود_بويلدير_ينكود_بايتات": "pyqrcode.builder.QRCodeBuilder.encode_bytes",
    "بيقركود_بويلدير_QR_كود_بويلدير_ينكود_كانجي": "pyqrcode.builder.QRCodeBuilder.encode_kanji",
    "بيقركود_بويلدير_QR_كود_بويلدير_ينكود_نوميريك": "pyqrcode.builder.QRCodeBuilder.encode_numeric",
}

PYQRCODE_CONSTS = {
}

IMPORT_MODULES = ['pyqrcode', 'pyqrcode.builder']
IMPORT_CHECK = r"(?<![\w.])(?:pyqrcode)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYQRCODE_HELP = [
    "# pyqrcode - مكتبة pyqrcode للغة APL",
]

_PYQRCODE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyqrcode_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYQRCODE_CONSTS:
        return PYQRCODE_CONSTS[word]
    if word in PYQRCODE_FUNCS:
        return PYQRCODE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYQRCODE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYQRCODE_TOKEN.sub(_pyqrcode_replace, text)
