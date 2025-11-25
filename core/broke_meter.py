# core/broke_meter.py

def broke_score(net_monthly, expenses):
    if net_monthly <= 0:
        return 100  # brokest of the broke

    ratio = expenses / net_monthly

    if ratio >= 1:
        return 90 + (ratio - 1) * 20
    if ratio >= 0.8:
        return 60 + (ratio - 0.8) * 150
    if ratio >= 0.5:
        return 30 + (ratio - 0.5) * 100

    return max(0, ratio * 40)
