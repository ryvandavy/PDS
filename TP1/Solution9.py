def electricity_bill(kwh):
    if kwh < 0:
        return None

    tier1 = min(kwh, 50)
    tier2 = min(max(kwh - 50, 0), 150)
    tier3 = max(kwh - 200, 0)

    cost = tier1 * 480 + tier2 * 610 + tier3 * 730

    cost += 2000
    cost *= 1.10

    return round(cost)

# (b) Print the table
for kwh in [0, 35, 50, 120, 200, 350]:
    bill = electricity_bill(kwh)
    usd = bill / 4100

    print(f"{kwh:>5} kWh -> {bill:>9,} riel (≈ {usd:>7.2f} USD)")


# (c) User input
kwh = float(input("Enter monthly consumption (kWh): "))
bill = electricity_bill(kwh)

if bill is None:
    print("Invalid consumption!")
else:
    print(f"Your electricity bill: {bill:,} riel")