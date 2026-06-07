import os


def generate_report(user, products, recommendations):

    os.makedirs("outputs", exist_ok=True)

    filename = "outputs/recommendation_report.txt"

    with open(filename, "w") as file:

        file.write("E-COMMERCE RECOMMENDATION REPORT\n")
        file.write("=" * 40 + "\n\n")

        file.write(f"User: {user.name}\n\n")

        file.write("Purchase History:\n")

        for pid in user.purchase_history:
            file.write(f"- {products[pid].name}\n")

        file.write("\nRecommended Products:\n")

        for product in recommendations:
            file.write(f"- {product.name}\n")

    print(f"\nReport saved: {filename}")