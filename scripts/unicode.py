#!/usr/bin/env python3
"""Writes the tables of src/tables from the Unicode Character Database.

    python3 scripts/unicode.py DIRECTORY

DIRECTORY holds the files of https://www.unicode.org/Public/18.0.0/ucd/ under their own names.
"""
import re
import sys
from pathlib import Path

VERSION = "18.0.0"
UCD = Path(sys.argv[1])
PACKAGE = Path(__file__).resolve().parents[1]


def read(name):
    text = (UCD / name).read_text(encoding="utf-8")
    header = re.match(r"# \S+-(\d+\.\d+\.\d+)\.txt", text)
    if header and header[1] != VERSION:
        sys.exit(f"{name} is of Unicode {header[1]}, not {VERSION}")
    return text


def rows(name, missing=False):
    """(first, last, fields) of every line; with `missing`, those of the @missing lines, which give the defaults."""
    for line in read(name).splitlines():
        if missing:
            if not line.startswith("# @missing:"):
                continue
            line = line[len("# @missing:"):]
        fields = [field.strip() for field in line.partition("#")[0].split(";")]
        if fields[0]:
            first, _, last = fields[0].partition("..")
            yield int(first, 16), int(last or first, 16), fields[1:]


def ranges(values):
    """The sorted (first, last, value) triples of a {code point: value} map, without the zeros."""
    found = []
    for code, value in sorted(values.items()):
        if not value:
            continue
        if found and found[-1][1] == code - 1 and found[-1][2] == value:
            found[-1][1] = code
        else:
            found.append([code, code, value])
    return [number for triple in found for number in triple]


def table(name, numbers, comment=""):
    lines = ["    " + "، ".join(map(str, numbers[i:i + 15])) for i in range(0, len(numbers), 15)]
    return f"{comment}عام ليكن {name}: متجه ط32 = [\n" + "،\n".join(lines) + "\n];\n"


def write(path, *parts):
    header = f"// Written by scripts/unicode.py from the Unicode {VERSION} character database; do not edit by hand.\n"
    (PACKAGE / path).write_text(header + "\n".join(parts), encoding="utf-8")


LOOKUP = """// The value of a code point in a sorted table of (first, last, value), or `otherwise` outside its ranges.
عام عرف قيمة_النطاق(النطاقات: &متجه ط32، المحرف: ط32، البديل: ط32): ط32 {
    ليكن البداية: متغير عدد = 0;
    ليكن النهاية: متغير عدد = الطول(*النطاقات) / 3;
    طالما (البداية < النهاية) {
        ليكن الوسط: عدد = (البداية + النهاية) / 2;
        إذا (المحرف < (*النطاقات)[الوسط * 3]) {
            النهاية := الوسط;
        } وإلا إذا (المحرف > (*النطاقات)[الوسط * 3 + 1]) {
            البداية := الوسط + 1;
        } وإلا {
            أرجع (*النطاقات)[الوسط * 3 + 2];
        };
    }
    أرجع البديل;
}
"""


CATEGORIES = ("Lu", "Ll", "Lt", "Lm", "Lo", "Mn", "Mc", "Me", "Nd", "Nl", "No", "Pc", "Pd", "Ps", "Pe", "Pi", "Pf", "Po", "Sm",
              "Sc", "Sk", "So", "Zs", "Zl", "Zp", "Cc", "Cf", "Cs", "Co")
JOINING = ("L", "R", "D", "C", "T")


def values(name, number):
    return ranges({code: number(fields[0]) for first, last, fields in rows(name) for code in range(first, last + 1)})


codes = {}
for line in read("PropertyValueAliases.txt").splitlines():
    if line.startswith("sc "):
        _, code, long, *_ = (field.strip() for field in line.partition("#")[0].split(";"))
        codes[long] = int.from_bytes(code.encode(), "big")

# A character without a category is Cn, 0 here.
write("src/tables/general_category.sn",
      table("نطاقات_الفئة_العامة",
            values("extracted/DerivedGeneralCategory.txt", lambda name: 0 if name == "Cn" else CATEGORIES.index(name) + 1),
            "// General_Category, numbered from 1 in the order of general_category.sn; unassigned outside every range.\n"))
write("src/tables/script.sn",
      table("نطاقات_نظام_الكتابة", values("Scripts.txt", codes.get),
            "// Script: the four letters of its ISO 15924 code, the first in the highest byte; none outside every range.\n"))
write("src/tables/joining_type.sn",
      table("نطاقات_نوع_الوصل",
            values("extracted/DerivedJoiningType.txt", lambda name: 0 if name == "U" else JOINING.index(name) + 1),
            "// Joining_Type: L 1, R 2, D 3, C 4, T 5; U outside every range.\n"))
write("src/tables/bidi_mirroring.sn",
      table("أزواج_المعكوس", [one for first, _, (mirror, *_) in sorted(rows("BidiMirroring.txt"))
                              for one in (first, int(mirror, 16))],
            "// Bidi_Mirroring_Glyph: a character, its mirror.\n"))
write("src/tables/lookup.sn", LOOKUP)
