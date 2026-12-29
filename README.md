Last updated: 2026-12-06

# مكتبة gtin_validator للغة APL

مكتبة gtin للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `gtin`.

## التثبيت

```
عمار مكتبة تحميل gtin_validator
```

أو من داخل مشروعك:

```apl
استورد gtin
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `gtin`، فلازم تكون متسطبة:

```
pip install gtin-validator
```

## الكلمات اللي بتضيفها

**38 عنصراً عربياً** (الدوال: 38، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `جتين_فاليداتور_أضف_تشيك_ديجيت` | `gtin.validator.add_check_digit` | دالة |
| `جتين_فاليداتور_تيست_GTIN_فاليداتور_تيست` | `gtin.validator_test.GTINValidatorTest` | دالة |
| `جتين_فاليداتور_تيست_GTIN_فاليداتور_تيست_تيست_أضف_تشيك_ديجيت_جتين_12_رقم` | `gtin.validator_test.GTINValidatorTest.test_add_check_digit_gtin12_number` | دالة |
| `جتين_فاليداتور_تيست_GTIN_فاليداتور_تيست_تيست_أضف_تشيك_ديجيت_جتين_12_ليدينج_زيروس` | `gtin.validator_test.GTINValidatorTest.test_add_check_digit_gtin12_leading_zeros` | دالة |
| `جتين_فاليداتور_تيست_GTIN_فاليداتور_تيست_تيست_أضف_تشيك_ديجيت_جتين_12_نص` | `gtin.validator_test.GTINValidatorTest.test_add_check_digit_gtin12_string` | دالة |
| `جتين_فاليداتور_تيست_GTIN_فاليداتور_تيست_تيست_أضف_تشيك_ديجيت_جتين_13_رقم` | `gtin.validator_test.GTINValidatorTest.test_add_check_digit_gtin13_number` | دالة |
| `جتين_فاليداتور_تيست_GTIN_فاليداتور_تيست_تيست_أضف_تشيك_ديجيت_جتين_13_ليدينج_زيروس` | `gtin.validator_test.GTINValidatorTest.test_add_check_digit_gtin13_leading_zeros` | دالة |
| `جتين_فاليداتور_تيست_GTIN_فاليداتور_تيست_تيست_أضف_تشيك_ديجيت_جتين_13_نص` | `gtin.validator_test.GTINValidatorTest.test_add_check_digit_gtin13_string` | دالة |
| `جتين_فاليداتور_تيست_GTIN_فاليداتور_تيست_تيست_أضف_تشيك_ديجيت_جتين_14_رقم` | `gtin.validator_test.GTINValidatorTest.test_add_check_digit_gtin14_number` | دالة |
| `جتين_فاليداتور_تيست_GTIN_فاليداتور_تيست_تيست_أضف_تشيك_ديجيت_جتين_14_نص` | `gtin.validator_test.GTINValidatorTest.test_add_check_digit_gtin14_string` | دالة |
| `جتين_فاليداتور_تيست_GTIN_فاليداتور_تيست_تيست_أضف_تشيك_ديجيت_جتين_8_رقم` | `gtin.validator_test.GTINValidatorTest.test_add_check_digit_gtin8_number` | دالة |
| `جتين_فاليداتور_تيست_GTIN_فاليداتور_تيست_تيست_أضف_تشيك_ديجيت_جتين_8_ليدينج_زيروس` | `gtin.validator_test.GTINValidatorTest.test_add_check_digit_gtin8_leading_zeros` | دالة |
| `جتين_فاليداتور_تيست_GTIN_فاليداتور_تيست_تيست_أضف_تشيك_ديجيت_جتين_8_نص` | `gtin.validator_test.GTINValidatorTest.test_add_check_digit_gtin8_string` | دالة |
| `جتين_فاليداتور_تيست_GTIN_فاليداتور_تيست_تيست_الفانوميريك_نص` | `gtin.validator_test.GTINValidatorTest.test_alphanumeric_string` | دالة |
| `جتين_فاليداتور_تيست_GTIN_فاليداتور_تيست_تيست_تشيكسوم_مولتيبل_من_تين` | `gtin.validator_test.GTINValidatorTest.test_checksum_multiple_of_ten` | دالة |
| `جتين_فاليداتور_تيست_GTIN_فاليداتور_تيست_تيست_جتين_12_ينفاليد_تشيك_ديجيت` | `gtin.validator_test.GTINValidatorTest.test_gtin12_invalid_check_digit` | دالة |
| `جتين_فاليداتور_تيست_GTIN_فاليداتور_تيست_تيست_جتين_13_ينفاليد_تشيك_ديجيت` | `gtin.validator_test.GTINValidatorTest.test_gtin13_invalid_check_digit` | دالة |
| `جتين_فاليداتور_تيست_GTIN_فاليداتور_تيست_تيست_جتين_14_ينفاليد_تشيك_ديجيت` | `gtin.validator_test.GTINValidatorTest.test_gtin14_invalid_check_digit` | دالة |
| `جتين_فاليداتور_تيست_GTIN_فاليداتور_تيست_تيست_جتين_8_ينفاليد_تشيك_ديجيت` | `gtin.validator_test.GTINValidatorTest.test_gtin8_invalid_check_digit` | دالة |
| `جتين_فاليداتور_تيست_GTIN_فاليداتور_تيست_تيست_فاليد_جتين_12_رقم` | `gtin.validator_test.GTINValidatorTest.test_valid_gtin12_number` | دالة |
| `جتين_فاليداتور_تيست_GTIN_فاليداتور_تيست_تيست_فاليد_جتين_12_نص_نو_ليدينج_زيروس` | `gtin.validator_test.GTINValidatorTest.test_valid_gtin12_string_no_leading_zeros` | دالة |
| `جتين_فاليداتور_تيست_GTIN_فاليداتور_تيست_تيست_فاليد_جتين_12_نص_ويث_ليدينج_زيروس` | `gtin.validator_test.GTINValidatorTest.test_valid_gtin12_string_with_leading_zeros` | دالة |
| `جتين_فاليداتور_تيست_GTIN_فاليداتور_تيست_تيست_فاليد_جتين_12_نص_ويث_ليدينج_زيروس_اند_داشيس` | `gtin.validator_test.GTINValidatorTest.test_valid_gtin12_string_with_leading_zeros_and_dashes` | دالة |
| `جتين_فاليداتور_تيست_GTIN_فاليداتور_تيست_تيست_فاليد_جتين_13_رقم` | `gtin.validator_test.GTINValidatorTest.test_valid_gtin13_number` | دالة |
| `جتين_فاليداتور_تيست_GTIN_فاليداتور_تيست_تيست_فاليد_جتين_13_نص` | `gtin.validator_test.GTINValidatorTest.test_valid_gtin13_string` | دالة |
| `جتين_فاليداتور_تيست_GTIN_فاليداتور_تيست_تيست_فاليد_جتين_13_نص_ويث_داشيس` | `gtin.validator_test.GTINValidatorTest.test_valid_gtin13_string_with_dashes` | دالة |
| `جتين_فاليداتور_تيست_GTIN_فاليداتور_تيست_تيست_فاليد_جتين_14_رقم` | `gtin.validator_test.GTINValidatorTest.test_valid_gtin14_number` | دالة |
| `جتين_فاليداتور_تيست_GTIN_فاليداتور_تيست_تيست_فاليد_جتين_14_نص` | `gtin.validator_test.GTINValidatorTest.test_valid_gtin14_string` | دالة |
| `جتين_فاليداتور_تيست_GTIN_فاليداتور_تيست_تيست_فاليد_جتين_8_رقم` | `gtin.validator_test.GTINValidatorTest.test_valid_gtin8_number` | دالة |
| `جتين_فاليداتور_تيست_GTIN_فاليداتور_تيست_تيست_فاليد_جتين_8_نص_نو_ليدينج_زيروس` | `gtin.validator_test.GTINValidatorTest.test_valid_gtin8_string_no_leading_zeros` | دالة |
| `جتين_فاليداتور_تيست_GTIN_فاليداتور_تيست_تيست_فاليد_جتين_8_نص_ويث_ليدينج_زيروس` | `gtin.validator_test.GTINValidatorTest.test_valid_gtin8_string_with_leading_zeros` | دالة |
| `جتين_فاليداتور_تيست_GTIN_فاليداتور_تيست_تيست_فاليد_جتين_8_نص_ويث_ليدينج_زيروس_اند_داشيس` | `gtin.validator_test.GTINValidatorTest.test_valid_gtin8_string_with_leading_zeros_and_dashes` | دالة |
| `جتين_فاليداتور_تيست_GTIN_فاليداتور_تيست_تيست_كوريكت_طول_نص_ويث_داشيس` | `gtin.validator_test.GTINValidatorTest.test_correct_length_string_with_dashes` | دالة |
| `جتين_فاليداتور_تيست_GTIN_فاليداتور_تيست_تيست_كوريكت_طول_نص_ويث_سباسيس` | `gtin.validator_test.GTINValidatorTest.test_correct_length_string_with_spaces` | دالة |
| `جتين_فاليداتور_تيست_GTIN_فاليداتور_تيست_تيست_ينكوريكت_طول_رقم` | `gtin.validator_test.GTINValidatorTest.test_incorrect_length_number` | دالة |
| `جتين_فاليداتور_تيست_GTIN_فاليداتور_تيست_تيست_ينكوريكت_طول_نص` | `gtin.validator_test.GTINValidatorTest.test_incorrect_length_string` | دالة |
| `جتين_فاليداتور_تيست_GTIN_فاليداتور_تيست_تيست_ينكوريكت_طول_نص_فاليد_وهين_باديد` | `gtin.validator_test.GTINValidatorTest.test_incorrect_length_string_valid_when_padded` | دالة |
| `جتين_فاليداتور_هل_فاليد_GTIN` | `gtin.validator.is_valid_GTIN` | دالة |
