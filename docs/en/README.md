<div align="center">

<img src="https://raw.githubusercontent.com/sultan-language/sultanc-vscode/main/icons/sultanc-logo.svg" alt="SultanC" width="80">

# unicode_properties

**What Unicode knows about each character**

<img src="https://img.shields.io/badge/license-MIT%20and%20Unicode--3.0-blue" alt="MIT and Unicode-3.0">

[العربية](../../README.md) · **English**

</div>

The character properties of the Unicode database, a module for each, so a program carries only the ones it uses. The data is Unicode 18.0.

## Features

- The general category: letter, mark, number or punctuation, and their kinds
- The script, as its ISO 15924 code
- How Arabic letters connect to the ones beside them
- The mirror of a character in right-to-left text

## Installation

With [Supax](https://github.com/sultan-language/supax), in the project's directory:

```sh
supax add unicode_properties
```

## Modules

| Module | Arabic name | Contents |
|---|---|---|
| `unicode_properties` | `خصائص_يونيكود` | Everything in the package |
| `unicode_properties.general_category` | `خصائص_يونيكود.الفئة_العامة` | The general category |
| `unicode_properties.script` | `خصائص_يونيكود.نظام_الكتابة` | The script |
| `unicode_properties.joining_type` | `خصائص_يونيكود.نوع_الوصل` | How letters connect |
| `unicode_properties.bidi_mirroring` | `خصائص_يونيكود.انعكاس_الاتجاه` | The mirrored character |

## Notes

- Alphabetic, uppercase, lowercase, numeric and white space are in the standard library, in `std.char`.

## License

The code is under [MIT](../../LICENSE); the tables and the test files from Unicode are under [Unicode-3.0](../../LICENSE-UNICODE).
