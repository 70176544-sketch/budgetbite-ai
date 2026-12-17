# BudgetBite AI 🍔

**Location-Based AI Food Recommendation and Budget Optimization System**
*Your Budget. Your Location. Your Best Meal.*

BudgetBite AI helps users find affordable food near their location
according to their **total budget** and **number of persons**.

## Features
- Enter total budget in PKR and number of persons
- Budget per person, total cost and remaining budget
- Current location from the browser (with user permission) or manual area selection
- Nearby restaurants on a map, distance in km, search radius
- Individual meals and sharing/family meals (`serves_persons`)
- AI food-category classification from a food description
- AI fair-price prediction for value-for-money ranking

## Machine Learning
1. **Food category classification** — TF-IDF + Logistic Regression
   (Fast Food, Pakistani, Chinese, Snacks, Drinks, Desserts)
2. **Fair-price prediction** — Random Forest Regressor using category,
   portion size, serves_persons and restaurant type.
   Value score = predicted fair price / actual price.

Real test results are saved in `results/metrics.json` after training.
No accuracy is claimed before training.

## Data honesty note
`data/menu.csv` is a **sample academic dataset**. Restaurant names and
prices are illustrative and are **not live prices**. Coordinates are
approximate Lahore area coordinates for demonstrating distance and maps.
Live restaurant APIs do not guarantee menus or current prices, so a real
deployment needs a verified, regularly updated menu dataset.

## How to run (VS Code)
```bash
pip install -r requirements.txt
python train_model.py
streamlit run app.py
```

## Project structure
```
budgetbite-ai/
├── app.py                  # Streamlit website
├── train_model.py          # Train both ML models
├── make_dataset.py         # Recreate the sample dataset
├── data/menu.csv           # Sample menu dataset
├── models/                 # Trained models (.joblib)
├── results/metrics.json    # Real test results
├── requirements.txt
└── README.md
```

## Limitations & future work
- Sample prices, not live prices
- Browser location needs HTTPS or localhost and user permission
- Future: verified restaurant menus, live prices, user ratings,
  Urdu interface, delivery-time estimation
