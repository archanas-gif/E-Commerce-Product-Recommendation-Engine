from collections import defaultdict
import heapq


class RecommendationEngine:

    def __init__(self, products, users):

        self.products = products
        self.users = users

    def view_profile(self, user_id):

        user = self.users[user_id]

        print("\n===== USER PROFILE =====")

        print("Name:", user.name)

        print("\nPurchased Products")

        for pid in user.purchase_history:
            print("-", self.products[pid].name)

        print("\nSearch History")

        for item in user.search_history:
            print("-", item)

        print("\nCart Items")

        for pid in user.cart_items:
            print("-", self.products[pid].name)

    def get_personalized_recommendations(self, user_id):

        user = self.users[user_id]

        purchased = set(user.purchase_history)

        categories = []

        for pid in user.purchase_history:
            categories.append(self.products[pid].category)

        for pid in user.cart_items:
            categories.append(self.products[pid].category)

        scores = defaultdict(float)

        for product in self.products.values():

            if product.product_id in purchased:
                continue

            score = product.rating

            if product.category in categories:
                score += 5

            scores[product.product_id] = score

        heap = []

        for pid, score in scores.items():
            heapq.heappush(heap, (-score, pid))

        recommendations = []

        while heap and len(recommendations) < 5:

            score, pid = heapq.heappop(heap)

            recommendations.append(self.products[pid])

        return recommendations

    def show_personalized_recommendations(self, user_id):

        recommendations = self.get_personalized_recommendations(user_id)

        print("\n===== RECOMMENDATIONS =====")

        for i, product in enumerate(recommendations, 1):
            print(f"{i}. {product}")

        return recommendations

    def similar_products(self):

        pid = int(input("Enter Product ID: "))

        if pid not in self.products:
            print("Invalid Product ID")
            return

        target = self.products[pid]

        print(f"\nSimilar Products to {target.name}")

        for product in self.products.values():

            if product.product_id != pid and \
                    product.category == target.category:

                print(product)

    def category_recommendation(self):

        category = input("Enter Category: ")

        products = []

        for product in self.products.values():

            if product.category.lower() == category.lower():
                products.append(product)

        products.sort(
            key=lambda x: x.rating,
            reverse=True
        )

        print(f"\nTop Products in {category}")

        for product in products:
            print(product)