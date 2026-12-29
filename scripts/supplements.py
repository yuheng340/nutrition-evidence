"""Sum a single scenario and flag candidate reviews. No network or storage."""
import json
import re
import sys
from pathlib import Path
from decimal import Decimal, InvalidOperation

SCALE_MCG = {"g": 1000000, "mg": 1000, "mcg": 1, "ug": 1, "μg": 1, "µg": 1}
RULES = Path(__file__).resolve().parents[1] / "references" / "interactions.md"


def token(name):
    return "".join(name.casefold().split())


# Only synonyms whose stated amounts share the same basis belong here.
NAMES = {
    "D": "D2 D3 VD VD2 VD3 vitaminD vitaminD2 vitaminD3 维生素D 维生素D2 维生素D3 维D 维D2 维D3",
    "钙": "Ca calcium 元素钙", "铁": "Fe iron 元素铁", "镁": "Mg magnesium 元素镁",
    "锌": "Zn zinc 元素锌", "钾": "potassium 元素钾", "铜": "Cu copper 元素铜",
    "铬": "chromium 元素铬", "吡啶甲酸铬": "chromiumpicolinate",
    "视黄醇棕榈酸酯": "retinylpalmitate 棕榈酸视黄酯",
    "B6": "VB6 维生素B6 维B6 vitaminB6", "B12": "VB12 维生素B12 维B12 vitaminB12",
    "生物素": "B7 维生素B7 biotin", "C": "VC 维生素C 维C vitaminC",
    "维K": "维生素K vitaminK VK", "K1": "维生素K1 维K1 vitaminK1 VK1 phylloquinone",
    "K2": "维生素K2 维K2 vitaminK2 VK2 menaquinone", "维E": "vitaminE 维生素E VE",
    "维A": "vitaminA 维生素A VA", "预成维A": "视黄醇 retinol",
    "EPA": "二十碳五烯酸", "DHA": "二十二碳六烯酸", "鱼油": "fishoil",
    "鱼肝油": "codliveroil 鳕鱼肝油", "咖啡因": "caffeine", "瓜拉纳": "guarana",
    "辅酶Q10": "CoQ10 辅酶Q-10", "氨糖": "氨基葡萄糖 glucosamine", "软骨素": "chondroitin",
    "褪黑素": "melatonin", "缬草": "valerian", "银杏": "ginkgo 银杏叶提取物",
    "圣约翰草": "贯叶连翘 StJohn'sWort", "南非醉茄": "ashwagandha 印度人参",
    "红曲": "redyeastrice 红曲米", "大蒜提取物": "garlicextract",
}
ALIASES = {token(a): key for key, names in NAMES.items() for a in [key, *names.split()]}
CONTEXT = {"metformin":"二甲双胍", "insulin":"胰岛素", "warfarin":"华法林", "levothyroxine":"左甲状腺素", "优甲乐":"左甲状腺素",
           "ciprofloxacin":"环丙沙星", "doxycycline":"多西环素", "螺内酯":"保钾利尿剂",
           "氢氯噻嗪":"噻嗪类", "氯沙坦":"ARB", "怀孕":"孕期", "acei":"ACEI", "arb":"ARB"}


def canonical(key):
    value = token(key)
    subtype = re.fullmatch(
        r"(?:(?:vitamin|维生素|维|v)?k2(?:as)?)?(?:mk|menaquinone)(4|7)",
        re.sub(r"[-‐‑–—()（）]", "", value))
    if subtype:
        return "MK-" + subtype.group(1)
    return ALIASES.get(value, key.strip())


def screen(report, context):
    if not isinstance(context, list) or not all(isinstance(c, str) and c.strip() for c in context):
        raise ValueError("context must be a list of known medications or risk factors")
    terms = set(report["actives"])
    terms.update(CONTEXT.get(token(c), canonical(c)) for c in context)
    # Group related forms only for screening, never for numeric addition.
    groups = {"铬": {"吡啶甲酸铬"}, "预成维A": {"视黄醇棕榈酸酯"},
              "维K": {"K1", "K2", "MK-7", "MK-4"}, "叶酸": {"folic acid", "叶酸DFE", "合成叶酸"},
              "抗凝药": {"华法林"}, "钾": {"氯化钾"}, "酒精": {"饮酒"}}
    terms.update(k for k, forms in groups.items() if terms & forms)
    checks, vocabulary, ids = [], set(), set()
    for line in RULES.read_text(encoding="utf-8").splitlines():
        if not line.startswith("| ") or line.startswith(("| 代号", "| ---")):
            continue
        code, expression, advice, source = (v.strip() for v in line.strip("|").split("|"))
        if not code or code in ids or not source:
            raise ValueError("Invalid interaction rule: " + code)
        ids.add(code)
        conditions = [set(part.split("/")) for part in expression.split("+")]
        vocabulary.update(*conditions)
        if all(group & terms for group in conditions):
            checks.append({"id":code, "check":advice, "source":source})
    if not ids:
        raise ValueError("Missing interaction rules")
    return {"review": checks, "not_in_table": sorted(terms - vocabulary - set().union(*groups.values())),
            "limits":"仅初筛，需核实剂量、时点、药名与病史。未命中不代表安全。"}


def unique_fields(pairs):
    """Reject repeats before JSON can silently overwrite a label amount."""
    fields = {}
    for key, value in pairs:
        if key in fields:
            raise ValueError(f"重复字段 {key}，请核对每份成分、剂型或口述更正后重新计算")
        fields[key] = value
    return fields


def positive(x):
    if isinstance(x, bool) or not isinstance(x, (int, float, Decimal)):
        raise ValueError("Use a positive number, or null for an unknown amount")
    number = Decimal(str(x))
    if not number.is_finite() or number <= 0:
        raise ValueError("Amounts must be finite and positive")
    return number


def display(value, key):
    unit = "mcg" if key == "D" or abs(value) < 1000 else "mg"
    amount = value / SCALE_MCG[unit]
    return format(amount.normalize(), "f") + " " + unit


def audit(products):
    if not isinstance(products, list) or not products:
        raise ValueError("Provide a non-empty array for one scenario")
    seen, grouped, pending = set(), {}, []
    for product in products:
        if not isinstance(product, dict) or set(product) != {"id", "serving", "taken", "actives"}:
            raise ValueError("Each row needs id, serving, taken, actives")
        name = product["id"]
        if not isinstance(name, str) or not name.strip() or name.strip() in seen:
            raise ValueError("Use a unique nonempty product ID per scenario")
        name = name.strip()
        seen.add(name)
        serving, taken = product["serving"], product["taken"]
        ratio = None if serving is None or taken is None else positive(taken) / positive(serving)
        active = product["actives"]
        if not isinstance(active, dict):
            raise ValueError("actives must be a mapping")
        if not active:
            pending.append([name, "unread label"])
        used = set()
        for raw_key, item in active.items():
            key = canonical(raw_key)
            if (not key or key in used or
                    (key == "K2" and used & {"MK-4", "MK-7"}) or
                    (key in {"MK-4", "MK-7"} and "K2" in used)):
                raise ValueError("Duplicate active or total and subtypes on " + name)
            used.add(key)
            row = grouped.setdefault(key, {"parts": {}, "unknown": []})
            if ratio is None or item is None:
                row["unknown"].append(name)
                pending.append([name, key])
                continue
            if not isinstance(item, list) or len(item) != 2:
                raise ValueError("Active amount must be [number, unit] or null")
            amount, unit = item
            factor = SCALE_MCG.get(unit)
            if unit == "IU" and key == "D":
                factor = Decimal("0.025")
            if factor is None:
                row["unknown"].append(name)
                pending.append([name, key, "verify form or unit"])
                continue
            row["parts"][name] = positive(amount) * factor * ratio

    def result(key, row):
        parts = row["parts"]
        return {"by_product": {k: display(v, key) for k, v in parts.items()},
                "known_subtotal": display(sum(parts.values()), key) if parts else None,
                "unknown_products": row["unknown"],
                "multiple_sources": len(parts) + len(row["unknown"]) > 1}

    return {"actives": {k: result(k, row) for k, row in grouped.items()},
            "pending": pending, "scope": "Known label amounts in this scenario only"}


def evaluate(data):
    if isinstance(data, dict):
        if "products" not in data or set(data) - {"products", "context"}:
            raise ValueError("Use products and optional context")
        products, context = data["products"], data.get("context", [])
    else:
        products, context = data, []
    report = audit(products)
    report["multiple_sources"] = [k for k, v in report["actives"].items() if v["multiple_sources"]]
    report.update(screen(report, context))
    return report


if __name__ == "__main__":
    try:
        products = json.load(sys.stdin, parse_float=Decimal, object_pairs_hook=unique_fields)
        print(json.dumps(evaluate(products), ensure_ascii=False))
    except (TypeError, ValueError, InvalidOperation) as exc:
        sys.exit(str(exc))
