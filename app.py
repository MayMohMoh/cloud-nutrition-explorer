from decimal import Decimal, InvalidOperation
from db import get_connection

# Search foods by name
def search_food(keyword):
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("""
                SELECT food_id, food_name, calories,
                       protein, carbs, fat
                FROM nutrition
                WHERE food_name ILIKE %s
                ORDER BY food_name
                LIMIT 10;
            """, (f"%{keyword}%",))

            results = cur.fetchall()

    return results
# Find high-protein foods
def find_high_protein(min_protein):
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("""
                SELECT food_id, food_name, calories,
                       protein, carbs, fat
                FROM nutrition
                WHERE protein >= %s
                ORDER BY protein DESC
                LIMIT 10;
            """, (min_protein,))

            results = cur.fetchall()

    return results
# Find low-calorie foods
def find_low_calorie(max_calories):
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("""
                SELECT food_id, food_name, calories,
                       protein, carbs, fat
                FROM nutrition
                WHERE calories <= %s
                ORDER BY calories ASC
                LIMIT 10;
            """, (max_calories,))

            results = cur.fetchall()

    return results
# Retrieve a specific food by ID
def get_food_by_id(food_id):
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("""
                SELECT food_id, food_name, calories,
                       protein, carbs, fat
                FROM nutrition
                WHERE food_id = %s;
            """, (food_id,))

            result = cur.fetchone()

    return result
# Calculate nutrition based on serving size
def calculate_nutrition(food, grams):
    food_id, food_name, calories, protein, carbs, fat = food

    factor = Decimal(str(grams)) / 100

    return {
        "food_name": food_name,
        "serving_size": grams,
        "calories": round(calories * factor, 2),
        "protein": round(protein * factor, 2),
        "carbs": round(carbs * factor, 2),
        "fat": round(fat * factor, 2)
    }
# Display food search and filter results
def display_foods(results):
    if not results:
        print("No matching foods found.")
        return

    print("\nNutrition values per 100 g")
    print("-" * 60)

    for food in results:
        food_id, food_name, calories, protein, carbs, fat = food

        print(f"ID: {food_id}")
        print(f"Food: {food_name.title()}")
        print(f"Calories: {calories:.2f} kcal")
        print(f"Protein: {protein:.2f} g")
        print(f"Carbs: {carbs:.2f} g")
        print(f"Fat: {fat:.2f} g")
        print("-" * 60)

# Validate numerical input
def get_number(prompt, allow_zero=False):
    while True:
        try:
            value = Decimal(input(prompt))

            if not value.is_finite():
                print("Please enter a valid number.")
            elif value < 0 or (value == 0 and not allow_zero):
                print("Please enter a valid positive number.")
            else:
                return value

        except InvalidOperation:
            print("Invalid input. Please enter a number.")

# Main application menu
def main():
    while True:
        print("\n" + "=" * 45)
        print("       CLOUD NUTRITION EXPLORER")
        print("=" * 45)
        print("1. Search food by name")
        print("2. Find high-protein foods")
        print("3. Find low-calorie foods")
        print("4. Calculate nutrition by serving size")
        print("5. View database statistics")
        print("6. Exit")

        choice = input("\nEnter your choice (1-6): ")

        if choice == "1":
            keyword = input("Enter food name: ")
            results = search_food(keyword)
            display_foods(results)

        elif choice == "2":
            min_protein = get_number("Minimum protein (g): ", allow_zero=True)
            results = find_high_protein(min_protein)
            display_foods(results)

        elif choice == "3":
            max_calories = get_number("Maximum calories (kcal): ", allow_zero=True)
            results = find_low_calorie(max_calories)
            display_foods(results)

        elif choice == "4":
            food_id = input("Enter food ID: ")
            food = get_food_by_id(food_id)

            if food:
                grams = get_number("Enter serving size (g): ")
                result = calculate_nutrition(food, grams)

                print("\nServing Size Nutrition")
                print("-" * 45)
                print(f"Food: {result['food_name'].title()}")
                print(f"Serving size: {grams} g")
                print(f"Calories: {result['calories']} kcal")
                print(f"Protein: {result['protein']} g")
                print(f"Carbs: {result['carbs']} g")
                print(f"Fat: {result['fat']} g")
            else:
                print("Food not found.")

        elif choice == "5":
            with get_connection() as conn:
                with conn.cursor() as cur:
                    cur.execute("SELECT COUNT(*) FROM nutrition;")
                    total = cur.fetchone()[0]

            print(f"\nTotal food records: {total:,}")

        elif choice == "6":
            print("Thank you for using Cloud Nutrition Explorer!")
            break

        else:
            print("Invalid choice. Please enter 1-6.")


if __name__ == "__main__":
    main()