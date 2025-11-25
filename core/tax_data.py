# core/tax_data.py

# Simplified federal tax brackets
FEDERAL_BRACKETS = {
    "single": [
        (0, 11000, 0.10),
        (11000, 44725, 0.12),
        (44725, 95375, 0.22),
    ],
    "married": [
        (0, 22000, 0.10),
        (22000, 89450, 0.12),
        (89450, 190750, 0.22),
    ],
}

# Flat-rate state income tax
STATE_TAX_RATES = {
    "None / No State Tax": 0.0,
    "Puerto Rico": 0.075,  # simplified
    "Texas": 0.0,
    "Florida": 0.0,
    "California": 0.07,  # simplified just for demo
}
