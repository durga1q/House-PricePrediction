import pickle

# Load model
with open("model.pkl", "rb") as f:
    model = pickle.load(f)

# Input values
area = float(input("Enter Area: "))
bedrooms = int(input("Enter Bedrooms: "))
bathrooms = int(input("Enter Bathrooms: "))

# Predict
price = model.predict([[area, bedrooms, bathrooms]])

print(f"🏠 Predicted House Price: {price[0]:,.2f}")