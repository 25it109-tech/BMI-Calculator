def calculate_bmi(weight_kg, height_m):
    return weight_kg / (height_m ** 2)

def classify_bmi(bmi):
    if bmi < 18.5:
        return "Underweight"
    elif 18.5 <= bmi < 25:
        return "Normal weight"
    elif 25 <= bmi < 30:
        return "Overweight"
    else:
        return "Obese"

print("Welcome to the BMI Calculator!")
while True:
    try:
        weight = float(input("Enter your weight in kilograms: "))
        if weight <= 0:
            raise ValueError("Weight must be positive.")
        
        height = float(input("Enter your height in meters: "))
        if height <= 0:
            raise ValueError("Height must be positive.")
        
        bmi = calculate_bmi(weight, height)
        category = classify_bmi(bmi)
        
        print(f"Your BMI is {bmi:.2f} - {category}")
        break
    except ValueError as e:
        print(f"Invalid input: {e}. Please try again.")
