<div align="center">

<img src="https://raw.githubusercontent.com/sultan-language/sultanc-vscode/main/icons/sultanc-logo.svg" alt="SultanC" width="80">

# خصائص يونيكود

**ما يعرفه يونيكود عن كل محرف**

<img src="https://img.shields.io/badge/license-MIT%20and%20Unicode--3.0-blue" alt="MIT and Unicode-3.0">

**العربية** · [English](docs/en/README.md)

</div>

<div dir="rtl">

جداول خصائص المحارف في قاعدة بيانات يونيكود، لكل خاصية وحدتها، فلا يحمل البرنامج إلا ما يستعمله. والبيانات من يونيكود 18.0.

## الميزات

- الفئة العامة: حرف أو علامة أو رقم أو ترقيم وأنواعها
- نظام الكتابة برمز ISO 15924
- اتصال الحروف العربية بما يجاورها
- المحرف المعكوس في النص المكتوب من اليمين

## التثبيت

باستعمال [سوباكس](https://github.com/sultan-language/supax)، من دليل المشروع:

<div dir="ltr">

```sh
supax add unicode_properties
```

</div>

## الوحدات

| الوحدة | الاسم الإنجليزي | المحتوى |
|---|---|---|
| `خصائص_يونيكود` | `unicode_properties` | كل ما في الحزمة |
| `خصائص_يونيكود.الفئة_العامة` | `unicode_properties.general_category` | الفئة العامة |
| `خصائص_يونيكود.نظام_الكتابة` | `unicode_properties.script` | نظام الكتابة |
| `خصائص_يونيكود.نوع_الوصل` | `unicode_properties.joining_type` | اتصال الحروف |
| `خصائص_يونيكود.انعكاس_الاتجاه` | `unicode_properties.bidi_mirroring` | المحرف المعكوس |

## ملاحظات

- خصائص أبجدي وكبير وصغير ورقمي وفراغ في المكتبة القياسية، في `المكتبة.حروف`.

## الترخيص

الشيفرة برخصة [MIT](LICENSE)، والجداول وملفات الاختبار من يونيكود برخصة [Unicode-3.0](LICENSE-UNICODE).

</div>
