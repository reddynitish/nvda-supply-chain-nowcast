"""Point-in-time nowcasting of Taiwan AI-supplier monthly sales and NVIDIA revenue."""

UNIVERSE = {
    "2330": "TSMC",
    "2382": "Quanta",
    "6669": "Wiwynn",
    "3231": "Wistron",
    "2376": "Gigabyte",
    "2356": "Inventec",
    "2317": "Hon Hai",
}

# Hon Hai is forecast in the ledger but excluded from the NVDA supplier composite (consumer dilution).
NVDA_COMPOSITE = [k for k in UNIVERSE if k != "2317"]
