# core/income_calc.py

from .tax_data import FEDERAL_BRACKETS, STATE_TAX_RATES


def calculate_federal_tax(income, brackets):
    tax = 0
    for low, high, rate in brackets:
        if income > low:
            taxable = min(income, high) - low
            tax += taxable * rate
        else:
            break
    return tax


def estimate_net_monthly(hourly_rate, hours_per_week, frequency, filing_status, state):
    # 1. Determine annual gross
    if frequency == "Weekly":
        gross_annual = hourly_rate * hours_per_week * 52
    elif frequency == "Biweekly":
        gross_annual = hourly_rate * hours_per_week * 26
    else:
        gross_annual = hourly_rate * hours_per_week * 12 * 4.33  # fallback

    # 2. FICA
    fica = gross_annual * 0.0765

    # 3. Federal Tax
    brackets = FEDERAL_BRACKETS[filing_status]
    federal_tax = calculate_federal_tax(gross_annual, brackets)

    # 4. State Tax
    state_tax_rate = STATE_TAX_RATES.get(state, 0)
    state_tax = gross_annual * state_tax_rate

    # 5. Net Monthly
    net_annual = gross_annual - (fica + federal_tax + state_tax)
    net_monthly = net_annual / 12

    return {
        "gross_annual": gross_annual,
        "federal_tax": federal_tax,
        "fica": fica,
        "state_tax": state_tax,
        "net_monthly": net_monthly,
    }
