print("===== STOCK PORTFOLIO TRACKER =====")

stocks = {
    "APPLE": 180,
    "TESLA": 250,
    "AMAZON": 150
}

total = 0

file = open("report.txt", "w")

n = int(input("Enter number of stocks: "))

for i in range(n):

    print("\nStock", i + 1)

    name = input("Enter stock name: ").upper()

    quantity = int(input("Enter quantity: "))

    if name in stocks:

        value = stocks[name] * quantity

        total += value

        print("Investment value =", value)

        file.write(name + " : $" + str(value) + "\n")

    else:
        print("Stock not found")

print("\nTotal Investment =", total)

file.write("\nTotal Investment = $" + str(total))

file.close()

print("\nReport saved successfully")