import csv
import json
import os


def convert_data(
    input_path: str,
    output_path: str,
    input_format: str,
    output_format: str,
) -> None:
    key = (input_format, output_format)
    handlers = {
        ("csv",  "json"):  _csv_to_json,
        ("csv",  "xlsx"):  _csv_to_xlsx,
        ("json", "csv"):   _json_to_csv,
        ("json", "yaml"):  _json_to_yaml,
        ("json", "xml"):   _json_to_xml,
        ("xml",  "json"):  _xml_to_json,
        ("xml",  "csv"):   _xml_to_csv,
        ("yaml", "json"):  _yaml_to_json,
        ("yaml", "csv"):   _yaml_to_csv,
        ("yml",  "json"):  _yaml_to_json,
        ("yml",  "csv"):   _yaml_to_csv,
        ("xlsx", "csv"):   _xlsx_to_csv,
        ("xlsx", "json"):  _xlsx_to_json,
        ("xls",  "csv"):   _xlsx_to_csv,
        ("xls",  "json"):  _xlsx_to_json,
    }
    handler = handlers.get(key)
    if handler is None:
        raise ValueError(f"Unsupported data conversion: {input_format} → {output_format}")
    handler(input_path, output_path)


# ── CSV ───────────────────────────────────────────────────────────────────────

def _csv_to_json(src: str, dst: str) -> None:
    with open(src, "r", encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    _write_json(dst, rows)


def _csv_to_xlsx(src: str, dst: str) -> None:
    import pandas as pd
    pd.read_csv(src).to_excel(dst, index=False)


# ── JSON ──────────────────────────────────────────────────────────────────────

def _json_to_csv(src: str, dst: str) -> None:
    data = _read_json(src)
    if not isinstance(data, list):
        data = [data]
    if not data:
        return
    keys = list(data[0].keys()) if isinstance(data[0], dict) else ["value"]
    with open(dst, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=keys, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(data if isinstance(data[0], dict) else [{"value": v} for v in data])


def _json_to_yaml(src: str, dst: str) -> None:
    import yaml
    data = _read_json(src)
    with open(dst, "w", encoding="utf-8") as f:
        yaml.dump(data, f, default_flow_style=False, allow_unicode=True)


def _json_to_xml(src: str, dst: str) -> None:
    import xmltodict
    data = _read_json(src)
    if not isinstance(data, dict):
        data = {"root": {"item": data}}
    xml_str = xmltodict.unparse(data, pretty=True, indent="  ")
    with open(dst, "w", encoding="utf-8") as f:
        f.write(xml_str)


# ── XML ───────────────────────────────────────────────────────────────────────

def _xml_to_json(src: str, dst: str) -> None:
    import xmltodict
    with open(src, "r", encoding="utf-8") as f:
        data = xmltodict.parse(f.read())
    _write_json(dst, data)


def _xml_to_csv(src: str, dst: str) -> None:
    import xmltodict
    with open(src, "r", encoding="utf-8") as f:
        data = xmltodict.parse(f.read())
    rows = _find_list(data)
    if rows and isinstance(rows[0], dict):
        keys = list(rows[0].keys())
        with open(dst, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=keys, extrasaction="ignore")
            writer.writeheader()
            writer.writerows(rows)
    else:
        raise ValueError("Could not find a list of objects in the XML to convert to CSV.")


# ── YAML ──────────────────────────────────────────────────────────────────────

def _yaml_to_json(src: str, dst: str) -> None:
    import yaml
    with open(src, "r", encoding="utf-8") as f:
        data = yaml.safe_load(f)
    _write_json(dst, data)


def _yaml_to_csv(src: str, dst: str) -> None:
    import yaml
    with open(src, "r", encoding="utf-8") as f:
        data = yaml.safe_load(f)
    if not isinstance(data, list):
        data = [data]
    if not data:
        return
    keys = list(data[0].keys())
    with open(dst, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=keys, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(data)


# ── Excel ─────────────────────────────────────────────────────────────────────

def _xlsx_to_csv(src: str, dst: str) -> None:
    import pandas as pd
    pd.read_excel(src).to_csv(dst, index=False)


def _xlsx_to_json(src: str, dst: str) -> None:
    import pandas as pd
    df = pd.read_excel(src)
    df.to_json(dst, orient="records", indent=2, force_ascii=False)


# ── Utilities ─────────────────────────────────────────────────────────────────

def _read_json(path: str):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def _write_json(path: str, data) -> None:
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)


def _find_list(d):
    """Recursively find the first list of dicts in a nested dict."""
    if isinstance(d, list):
        return d
    if isinstance(d, dict):
        for v in d.values():
            result = _find_list(v)
            if result:
                return result
    return None
