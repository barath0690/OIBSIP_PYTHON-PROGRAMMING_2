from bmi import calculate_bmi, categorize_bmi, get_valid_input

def main():
    print("=== BMI Calculator ===")

    weight = get_valid_input("Enter your weight (kg): ", 1, 500)
    height = get_valid_input("Enter your height (m): ", 0.5, 3)

    bmi = calculate_bmi(weight, height)
    category = categorize_bmi(bmi)

    print(f"\nYour BMI is: {bmi:.2f}")
    print(f"Category: {category}")

if __name__ == "__main__":
    main()
