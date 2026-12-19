import tkinter as tk
# Create the main window
from tkinter import messagebox
root = tk.Tk()
root.title("BMI Calculator")
root.geometry("450x500")
root.resizable(False, False)
# Heading
title_label = tk.Label(
    root,
    text="BMI Calculator",
    font=("Arial", 20, "bold")
)
title_label.pack(pady=20)
# Height label
height_label = tk.Label(
    root,
    text="Height (cm):",
    font=("Arial", 12)
)
height_label.pack()
# Height input
height_entry = tk.Entry(root, font=("Arial", 12))
height_entry.pack(pady=5)
# Weight label
weight_label = tk.Label(
    root,
    text="Weight (kg):",
    font=("Arial", 12)
)
weight_label.pack()
# Weight input
weight_entry = tk.Entry(root, font=("Arial", 12))
weight_entry.pack(pady=5)




# Function to calculate BMI
def calculate_bmi():
    height_input = height_entry.get().strip()
    weight_input = weight_entry.get().strip()

    # Check for empty inputs
    if not height_input or not weight_input:
        messagebox.showerror(
            "Input Error",
            "Please enter both height and weight.",
            parent=root
        )
        return

    # Convert inputs to numbers
    try:
        height = float(height_input)
        weight = float(weight_input)
    except ValueError:
        messagebox.showerror(
            "Input Error",
            "Please enter valid numbers.",
            parent=root
        )
        return

    # Validate positive numbers
    if height <= 0 or weight <= 0:
        messagebox.showerror(
            "Input Error",
            "Height and weight must be greater than zero.",
            parent=root
        )
        return

    # Convert height to meters
    height_m = height / 100

    # Calculate BMI
    bmi = weight / (height_m ** 2)

    # Determine category and general advice
    if bmi < 18.5:
        category = "Underweight"
        advice = (
            "Eat balanced, nutritious meals. "
            "If concerned about your weight, "
            "consult a healthcare professional."
        )
    elif bmi < 25:
        category = "Healthy weight range"
        advice = (
            "Maintain balanced meals, regular "
            "physical activity, and adequate sleep."
        )
    elif bmi < 30:
        category = "Overweight"
        advice = (
            "Focus on sustainable eating habits "
            "and regular physical activity. "
            "Seek personalized guidance if needed."
        )
    else:
        category = "Obesity range"
        advice = (
            "Consider discussing your overall "
            "health with a healthcare professional "
            "for personalized advice."
        )

    # Display the result in the GUI
    result_label.config(
        text=f"BMI: {bmi:.2f}\nCategory: {category}"
    )

    # Display health advice in the GUI
    advice_label.config(text=advice)


# Create the Calculate button
calculate_button = tk.Button(
    root,
    text="Calculate BMI",
    font=("Arial", 12, "bold"),
    command=calculate_bmi
)

calculate_button.pack(pady=15)

# BMI result label
result_label = tk.Label(
    root,
    text="Your BMI will appear here",
    font=("Arial", 14, "bold"),
    fg="blue"
)
result_label.pack(pady=10)

# Health advice label
advice_label = tk.Label(
    root,
    text="",
    font=("Arial", 11),
    wraplength=450,
    justify="center"
)
advice_label.pack(pady=5)
# Start the GUI event loop
root.mainloop()