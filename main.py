from data.sample_data import load_products
from data.sample_data import load_users

from src.recommender import RecommendationEngine
from src.report_generator import generate_report


def main():

    products = load_products()
    users = load_users()

    engine = RecommendationEngine(
        products,
        users
    )

    user_id = 101

    while True:

        print("\n")
        print("=" * 45)
        print("E-COMMERCE RECOMMENDATION ENGINE")
        print("=" * 45)

        print("1. View User Profile")
        print("2. Personalized Recommendation")
        print("3. Similar Products")
        print("4. Category Recommendation")
        print("5. Generate Report")
        print("6. Exit")

        choice = input("\nEnter Choice: ")

        if choice == "1":

            engine.view_profile(user_id)

        elif choice == "2":

            engine.show_personalized_recommendations(
                user_id
            )

        elif choice == "3":

            engine.similar_products()

        elif choice == "4":

            engine.category_recommendation()

        elif choice == "5":

            recommendations = \
                engine.get_personalized_recommendations(
                    user_id
                )

            generate_report(
                users[user_id],
                products,
                recommendations
            )

        elif choice == "6":

            print("Thank You")
            break

        else:

            print("Invalid Choice")


if __name__ == "__main__":
    main()