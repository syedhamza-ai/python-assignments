# ── PKR Note Breakdown + USD Conversion ──────────────────────────────────────

EXCHANGE_RATE = 279  # 1 USD = 279 PKR (update as needed)

def pkr_note_breakdown(amount):
    """Break PKR amount into notes: 5000, 1000, 500"""
    notes = [5000, 1000, 500]
    breakdown = {}
    for note in notes:
        breakdown[note] = amount // note
        amount %= note
    return breakdown

def usd_note_breakdown(usd_amount):
    """Break USD amount into notes: 100, 50, 20, 10, 1"""
    notes = [100, 50, 20, 10, 1]
    breakdown = {}
    remaining = usd_amount
    for note in notes:
        breakdown[note] = remaining // note
        remaining %= note
    return breakdown, remaining  # remaining = leftover cents/fraction

def main():
    print("=" * 45)
    print("       PKR Note Breakdown & USD Converter")
    print("=" * 45)

    try:
        number = int(input("\nEnter your amount in PKR: "))
    except ValueError:
        print("❌ Invalid input! Please enter a whole number.")
        return

    if number <= 0:
        print("❌ Amount must be greater than 0.")
        return

    if number % 500 != 0:
        print("⚠️  Amount must be a multiple of 500 PKR.")
        return

    # ── PKR Note Breakdown ────────────────────────────────────────────────────
    print(f"\n📦 PKR Note Breakdown for Rs. {number:,}:")
    print("-" * 35)
    pkr_notes = pkr_note_breakdown(number)
    for note, count in pkr_notes.items():
        print(f"  Rs. {note:,} notes : {count}")

    # ── USD Conversion ────────────────────────────────────────────────────────
    usd_total = number / EXCHANGE_RATE
    usd_whole = int(usd_total)          # whole dollars
    leftover_pkr = number % EXCHANGE_RATE  # PKR that didn't convert fully

    print(f"\n💵 USD Conversion (Rate: 1 USD = {EXCHANGE_RATE} PKR):")
    print("-" * 35)
    print(f"  Rs. {number:,}  →  ${usd_total:.2f}")

    if leftover_pkr > 0:
        print(f"  Note: Rs. {leftover_pkr}")