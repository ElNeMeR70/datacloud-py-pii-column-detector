"""datacloud-py-pii-column-detector — Classifies tabular schema column names for GDPR/PDPL sensitive PII fields."""
import re
def flag_pii_columns(cols):
    rx = re.compile(r'(?i)(email|phone|ssn|national_id|passport|iban|birth|ip_addr)')
    return [c for c in cols if rx.search(c)]
