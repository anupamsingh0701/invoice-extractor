import sys
sys.path.insert(0, 'invoice-extractor')

# Import using importlib since filename is main.py
import importlib.util
spec = importlib.util.spec_from_file_location("main", "invoice-extractor/main.py")
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
extract_fields = mod.extract_fields

tests = [
    {
        "text": "Invoice from Acme-9876 Industries Ltd., Total Amount Due: 3542.75 USD, Payment due by 2026-08-15",
        "vendor": "acme", "amount": 3542.75, "currency": "USD", "date": "2026-08-15"
    },
    {
        "text": "Vendor: TechSolutions GmbH\nAmount: EUR 1250.00\nDue Date: 2026-03-22",
        "vendor": "techsolutions", "amount": 1250.00, "currency": "EUR", "date": "2026-03-22"
    },
    {
        "text": "Bill from GlobalSupply Corp. Total payable: \xa3750.50 by 2026-11-30",
        "vendor": "globalsupply", "amount": 750.50, "currency": "GBP", "date": "2026-11-30"
    },
    {
        "text": "",
    },
    {
        "text": "garbage!!!@@##",
    },
]

for i, t in enumerate(tests):
    try:
        r = extract_fields(t["text"])
        if "vendor" not in t:
            print(f"Test {i+1} [PASS - no crash on bad input]: {r}")
            continue
        ok_v = t["vendor"].lower() in r["vendor"].lower()
        ok_a = abs(r["amount"] - t["amount"]) <= 0.01
        ok_c = r["currency"] == t["currency"]
        ok_d = t["date"] in r["date"]
        status = "PASS" if all([ok_v, ok_a, ok_c, ok_d]) else "FAIL"
        print(f"Test {i+1} [{status}]: vendor={r['vendor']!r} amount={r['amount']} currency={r['currency']} date={r['date']}")
        if not ok_v: print(f"  VENDOR FAIL: got {r['vendor']!r}")
        if not ok_a: print(f"  AMOUNT FAIL: got {r['amount']} expected {t['amount']}")
        if not ok_c: print(f"  CURRENCY FAIL: got {r['currency']}")
        if not ok_d: print(f"  DATE FAIL: got {r['date']}")
    except Exception as e:
        print(f"Test {i+1} [ERROR]: {e}")
