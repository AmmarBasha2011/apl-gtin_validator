"""مولّد تلقائياً — مكتبة gtin_validator لـ APL.

مكتبة gtin للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية gtin، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GTIN_VALIDATOR_FUNCS = {
    "جتين_فاليداتور_أضف_تشيك_ديجيت": "gtin.validator.add_check_digit",
    "جتين_فاليداتور_تيست_GTIN_فاليداتور_تيست": "gtin.validator_test.GTINValidatorTest",
    "جتين_فاليداتور_تيست_GTIN_فاليداتور_تيست_تيست_أضف_تشيك_ديجيت_جتين_12_رقم": "gtin.validator_test.GTINValidatorTest.test_add_check_digit_gtin12_number",
    "جتين_فاليداتور_تيست_GTIN_فاليداتور_تيست_تيست_أضف_تشيك_ديجيت_جتين_12_ليدينج_زيروس": "gtin.validator_test.GTINValidatorTest.test_add_check_digit_gtin12_leading_zeros",
    "جتين_فاليداتور_تيست_GTIN_فاليداتور_تيست_تيست_أضف_تشيك_ديجيت_جتين_12_نص": "gtin.validator_test.GTINValidatorTest.test_add_check_digit_gtin12_string",
    "جتين_فاليداتور_تيست_GTIN_فاليداتور_تيست_تيست_أضف_تشيك_ديجيت_جتين_13_رقم": "gtin.validator_test.GTINValidatorTest.test_add_check_digit_gtin13_number",
    "جتين_فاليداتور_تيست_GTIN_فاليداتور_تيست_تيست_أضف_تشيك_ديجيت_جتين_13_ليدينج_زيروس": "gtin.validator_test.GTINValidatorTest.test_add_check_digit_gtin13_leading_zeros",
    "جتين_فاليداتور_تيست_GTIN_فاليداتور_تيست_تيست_أضف_تشيك_ديجيت_جتين_13_نص": "gtin.validator_test.GTINValidatorTest.test_add_check_digit_gtin13_string",
    "جتين_فاليداتور_تيست_GTIN_فاليداتور_تيست_تيست_أضف_تشيك_ديجيت_جتين_14_رقم": "gtin.validator_test.GTINValidatorTest.test_add_check_digit_gtin14_number",
    "جتين_فاليداتور_تيست_GTIN_فاليداتور_تيست_تيست_أضف_تشيك_ديجيت_جتين_14_نص": "gtin.validator_test.GTINValidatorTest.test_add_check_digit_gtin14_string",
    "جتين_فاليداتور_تيست_GTIN_فاليداتور_تيست_تيست_أضف_تشيك_ديجيت_جتين_8_رقم": "gtin.validator_test.GTINValidatorTest.test_add_check_digit_gtin8_number",
    "جتين_فاليداتور_تيست_GTIN_فاليداتور_تيست_تيست_أضف_تشيك_ديجيت_جتين_8_ليدينج_زيروس": "gtin.validator_test.GTINValidatorTest.test_add_check_digit_gtin8_leading_zeros",
    "جتين_فاليداتور_تيست_GTIN_فاليداتور_تيست_تيست_أضف_تشيك_ديجيت_جتين_8_نص": "gtin.validator_test.GTINValidatorTest.test_add_check_digit_gtin8_string",
    "جتين_فاليداتور_تيست_GTIN_فاليداتور_تيست_تيست_الفانوميريك_نص": "gtin.validator_test.GTINValidatorTest.test_alphanumeric_string",
    "جتين_فاليداتور_تيست_GTIN_فاليداتور_تيست_تيست_تشيكسوم_مولتيبل_من_تين": "gtin.validator_test.GTINValidatorTest.test_checksum_multiple_of_ten",
    "جتين_فاليداتور_تيست_GTIN_فاليداتور_تيست_تيست_جتين_12_ينفاليد_تشيك_ديجيت": "gtin.validator_test.GTINValidatorTest.test_gtin12_invalid_check_digit",
    "جتين_فاليداتور_تيست_GTIN_فاليداتور_تيست_تيست_جتين_13_ينفاليد_تشيك_ديجيت": "gtin.validator_test.GTINValidatorTest.test_gtin13_invalid_check_digit",
    "جتين_فاليداتور_تيست_GTIN_فاليداتور_تيست_تيست_جتين_14_ينفاليد_تشيك_ديجيت": "gtin.validator_test.GTINValidatorTest.test_gtin14_invalid_check_digit",
    "جتين_فاليداتور_تيست_GTIN_فاليداتور_تيست_تيست_جتين_8_ينفاليد_تشيك_ديجيت": "gtin.validator_test.GTINValidatorTest.test_gtin8_invalid_check_digit",
    "جتين_فاليداتور_تيست_GTIN_فاليداتور_تيست_تيست_فاليد_جتين_12_رقم": "gtin.validator_test.GTINValidatorTest.test_valid_gtin12_number",
    "جتين_فاليداتور_تيست_GTIN_فاليداتور_تيست_تيست_فاليد_جتين_12_نص_نو_ليدينج_زيروس": "gtin.validator_test.GTINValidatorTest.test_valid_gtin12_string_no_leading_zeros",
    "جتين_فاليداتور_تيست_GTIN_فاليداتور_تيست_تيست_فاليد_جتين_12_نص_ويث_ليدينج_زيروس": "gtin.validator_test.GTINValidatorTest.test_valid_gtin12_string_with_leading_zeros",
    "جتين_فاليداتور_تيست_GTIN_فاليداتور_تيست_تيست_فاليد_جتين_12_نص_ويث_ليدينج_زيروس_اند_داشيس": "gtin.validator_test.GTINValidatorTest.test_valid_gtin12_string_with_leading_zeros_and_dashes",
    "جتين_فاليداتور_تيست_GTIN_فاليداتور_تيست_تيست_فاليد_جتين_13_رقم": "gtin.validator_test.GTINValidatorTest.test_valid_gtin13_number",
    "جتين_فاليداتور_تيست_GTIN_فاليداتور_تيست_تيست_فاليد_جتين_13_نص": "gtin.validator_test.GTINValidatorTest.test_valid_gtin13_string",
    "جتين_فاليداتور_تيست_GTIN_فاليداتور_تيست_تيست_فاليد_جتين_13_نص_ويث_داشيس": "gtin.validator_test.GTINValidatorTest.test_valid_gtin13_string_with_dashes",
    "جتين_فاليداتور_تيست_GTIN_فاليداتور_تيست_تيست_فاليد_جتين_14_رقم": "gtin.validator_test.GTINValidatorTest.test_valid_gtin14_number",
    "جتين_فاليداتور_تيست_GTIN_فاليداتور_تيست_تيست_فاليد_جتين_14_نص": "gtin.validator_test.GTINValidatorTest.test_valid_gtin14_string",
    "جتين_فاليداتور_تيست_GTIN_فاليداتور_تيست_تيست_فاليد_جتين_8_رقم": "gtin.validator_test.GTINValidatorTest.test_valid_gtin8_number",
    "جتين_فاليداتور_تيست_GTIN_فاليداتور_تيست_تيست_فاليد_جتين_8_نص_نو_ليدينج_زيروس": "gtin.validator_test.GTINValidatorTest.test_valid_gtin8_string_no_leading_zeros",
    "جتين_فاليداتور_تيست_GTIN_فاليداتور_تيست_تيست_فاليد_جتين_8_نص_ويث_ليدينج_زيروس": "gtin.validator_test.GTINValidatorTest.test_valid_gtin8_string_with_leading_zeros",
    "جتين_فاليداتور_تيست_GTIN_فاليداتور_تيست_تيست_فاليد_جتين_8_نص_ويث_ليدينج_زيروس_اند_داشيس": "gtin.validator_test.GTINValidatorTest.test_valid_gtin8_string_with_leading_zeros_and_dashes",
    "جتين_فاليداتور_تيست_GTIN_فاليداتور_تيست_تيست_كوريكت_طول_نص_ويث_داشيس": "gtin.validator_test.GTINValidatorTest.test_correct_length_string_with_dashes",
    "جتين_فاليداتور_تيست_GTIN_فاليداتور_تيست_تيست_كوريكت_طول_نص_ويث_سباسيس": "gtin.validator_test.GTINValidatorTest.test_correct_length_string_with_spaces",
    "جتين_فاليداتور_تيست_GTIN_فاليداتور_تيست_تيست_ينكوريكت_طول_رقم": "gtin.validator_test.GTINValidatorTest.test_incorrect_length_number",
    "جتين_فاليداتور_تيست_GTIN_فاليداتور_تيست_تيست_ينكوريكت_طول_نص": "gtin.validator_test.GTINValidatorTest.test_incorrect_length_string",
    "جتين_فاليداتور_تيست_GTIN_فاليداتور_تيست_تيست_ينكوريكت_طول_نص_فاليد_وهين_باديد": "gtin.validator_test.GTINValidatorTest.test_incorrect_length_string_valid_when_padded",
    "جتين_فاليداتور_هل_فاليد_GTIN": "gtin.validator.is_valid_GTIN",
}

GTIN_VALIDATOR_CONSTS = {
}

IMPORT_MODULES = ['gtin', 'gtin.validator', 'gtin.validator_test']
IMPORT_CHECK = r"(?<![\w.])(?:gtin)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GTIN_VALIDATOR_HELP = [
    "# gtin_validator - مكتبة gtin للغة APL",
]

_GTIN_VALIDATOR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _gtin_validator_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GTIN_VALIDATOR_CONSTS:
        return GTIN_VALIDATOR_CONSTS[word]
    if word in GTIN_VALIDATOR_FUNCS:
        return GTIN_VALIDATOR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GTIN_VALIDATOR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GTIN_VALIDATOR_TOKEN.sub(_gtin_validator_replace, text)
