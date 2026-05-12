from reportlab.platypus import SimpleDocTemplate, Table


def get_fruit_data():
    fruits = []
    grand_total = 0

    n = int(input("Enter number of fruit items: "))

    for i in range(n):
        print(f"\nFruit item {i+1}:")
        name = input("Fruit name: ")
        unit_price = float(input("Unit price (TK): "))
        quantity = int(input("Quantity (KG): "))

        total_price = unit_price * quantity
        grand_total += total_price

        fruits.append([name, unit_price, quantity, total_price])

    fruits.append(["Grand Total", "", "", grand_total])

    return fruits


def save_to_pdf(fruits, filename="fruits_inventory.pdf"):
    doc = SimpleDocTemplate(filename)

    header = ["Fruit Name", "Unit Price(TK)", "Quantity(KG)", "Total Price(TK)"]
    data = [header] + fruits

    table = Table(data)

    doc.build([table]) 

    print(f"\nData saved into {filename}")


def print_summary(fruits):
    print("\n--- Fruits Inventory Summary ---")
    for row in fruits:
        print(", ".join(map(str, row)))


def main():
    fruits_data = get_fruit_data()
    save_to_pdf(fruits_data)
    print_summary(fruits_data)


if __name__ == "__main__":
    main()
