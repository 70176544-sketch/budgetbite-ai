"""Create the SAMPLE academic menu dataset for BudgetBite AI.

Important: restaurant names and prices are illustrative sample data for a
university prototype. They are NOT live restaurant prices.
Coordinates are approximate area coordinates in Lahore so distance and map
features can be demonstrated. Replace this CSV with verified data for a
real deployment.
"""
import csv
import random
from pathlib import Path

random.seed(42)

AREAS = [
    ("Johar Town", 31.4697, 74.2728),
    ("Gulberg", 31.5105, 74.3441),
    ("DHA Phase 5", 31.4690, 74.4090),
    ("Model Town", 31.4820, 74.3260),
    ("Wapda Town", 31.4320, 74.2590),
    ("Iqbal Town", 31.5100, 74.2790),
    ("Cantt", 31.5200, 74.3800),
    ("Bahria Town", 31.3670, 74.1840),
]

# name, category, description, base price, portion, serves_persons
ITEMS = [
    ("Chicken Biryani", "Pakistani", "spicy rice chicken biryani with raita", 280, "Regular", 1),
    ("Chicken Pulao", "Pakistani", "mild rice chicken pulao with salad", 260, "Regular", 1),
    ("Daal Chawal", "Pakistani", "lentil daal with boiled rice and salad", 180, "Regular", 1),
    ("Chicken Karahi Half", "Pakistani", "chicken karahi cooked in tomato ginger gravy", 950, "Large", 2),
    ("Chicken Karahi Full", "Pakistani", "full chicken karahi for family sharing", 1750, "Family", 4),
    ("Mutton Biryani", "Pakistani", "spicy mutton rice biryani with raita", 420, "Regular", 1),
    ("Haleem", "Pakistani", "slow cooked wheat lentil and meat haleem", 250, "Regular", 1),
    ("Nihari", "Pakistani", "beef nihari gravy with naan", 450, "Regular", 1),
    ("Aloo Paratha", "Pakistani", "potato stuffed paratha with yogurt", 150, "Regular", 1),
    ("Family BBQ Platter", "Pakistani", "mixed barbecue kebab tikka platter for sharing", 2200, "Family", 4),
    ("Zinger Burger", "Fast Food", "crispy fried chicken burger with fries sauce", 450, "Regular", 1),
    ("Beef Smash Burger", "Fast Food", "beef burger cheese lettuce burger sauce", 650, "Regular", 1),
    ("Chicken Shawarma", "Fast Food", "chicken shawarma wrap garlic sauce fries", 250, "Regular", 1),
    ("Paratha Roll", "Fast Food", "chicken paratha roll spicy sauce onion", 220, "Regular", 1),
    ("Loaded Fries", "Fast Food", "fries cheese chicken sauce jalapeno loaded", 400, "Large", 2),
    ("Small Pizza", "Fast Food", "small cheese chicken pizza personal pan", 600, "Small", 1),
    ("Medium Pizza", "Fast Food", "medium chicken cheese pizza sharing", 1100, "Large", 2),
    ("Large Pizza", "Fast Food", "large family chicken cheese pizza", 1800, "Family", 4),
    ("Family Burger Deal", "Fast Food", "four burgers fries drinks family deal", 1900, "Family", 4),
    ("Chicken Wings 6 Pc", "Fast Food", "fried chicken wings spicy sauce", 500, "Large", 2),
    ("Chicken Chowmein", "Chinese", "noodles chicken vegetables chowmein sauce", 450, "Regular", 1),
    ("Chicken Fried Rice", "Chinese", "fried rice chicken egg vegetables", 420, "Regular", 1),
    ("Chicken Manchurian", "Chinese", "chicken manchurian sweet spicy sauce rice", 550, "Regular", 1),
    ("Hakka Noodles", "Chinese", "hakka noodles chicken cabbage carrot sauce", 480, "Regular", 1),
    ("Family Chinese Platter", "Chinese", "fried rice chowmein manchurian family platter", 2000, "Family", 4),
    ("Chicken Corn Soup", "Chinese", "chicken corn soup egg pepper", 250, "Small", 1),
    ("Spring Rolls", "Chinese", "crispy vegetable chicken spring rolls", 300, "Large", 2),
    ("Samosa Chaat", "Snacks", "samosa chaat yogurt chutney chickpeas", 200, "Regular", 1),
    ("Gol Gappay", "Snacks", "crispy gol gappay tangy water chickpeas", 180, "Regular", 1),
    ("Pakora Plate", "Snacks", "fried vegetable pakora mint chutney", 220, "Large", 2),
    ("Fries", "Snacks", "salted french fries ketchup", 180, "Regular", 1),
    ("Chicken Samosa 4 Pc", "Snacks", "crispy chicken samosa snack", 240, "Large", 2),
    ("Dahi Bhallay", "Snacks", "yogurt dahi bhallay chutney chaat masala", 200, "Regular", 1),
    ("Mint Margarita", "Drinks", "mint lemon soda refreshing drink", 180, "Regular", 1),
    ("Cold Drink 345ml", "Drinks", "chilled soft drink can soda", 100, "Small", 1),
    ("Fresh Lime Soda", "Drinks", "fresh lime soda sweet salty drink", 150, "Regular", 1),
    ("Mango Shake", "Drinks", "mango milk shake sweet creamy", 300, "Regular", 1),
    ("Cold Coffee", "Drinks", "iced cold coffee milk cream", 350, "Regular", 1),
    ("Family Drink 1.5L", "Drinks", "large soft drink bottle for family", 220, "Family", 4),
    ("Gulab Jamun 4 Pc", "Desserts", "warm gulab jamun sweet dessert", 220, "Regular", 1),
    ("Kulfa", "Desserts", "traditional kulfa ice cream nuts", 250, "Regular", 1),
    ("Brownie with Ice Cream", "Desserts", "chocolate brownie vanilla ice cream dessert", 450, "Regular", 1),
    ("Cheesecake Slice", "Desserts", "baked cheesecake slice sweet dessert", 500, "Regular", 1),
    ("Family Ice Cream Tub", "Desserts", "ice cream tub for family sharing dessert", 900, "Family", 4),
]

RESTAURANT_TYPES = ["Budget Eatery", "Cafe", "Restaurant", "Fast Food Outlet"]
TYPE_PRICE_FACTOR = {"Budget Eatery": 0.85, "Cafe": 1.15, "Restaurant": 1.05, "Fast Food Outlet": 1.0}

rows = []
for area, lat, lon in AREAS:
    for r in range(4):
        rtype = RESTAURANT_TYPES[r]
        restaurant = f"{area} Sample {rtype} {r+1}"
        rlat = lat + random.uniform(-0.012, 0.012)
        rlon = lon + random.uniform(-0.012, 0.012)
        chosen = random.sample(ITEMS, 14)
        for name, category, desc, base, portion, serves in chosen:
            price = int(round(base * TYPE_PRICE_FACTOR[rtype] * random.uniform(0.9, 1.15) / 10) * 10)
            rows.append({
                "restaurant": restaurant,
                "area": area,
                "latitude": round(rlat, 6),
                "longitude": round(rlon, 6),
                "restaurant_type": rtype,
                "food_name": name,
                "description": desc,
                "category": category,
                "price_pkr": price,
                "portion_size": portion,
                "serves_persons": serves,
            })

out = Path(__file__).parent / "data" / "menu.csv"
out.parent.mkdir(exist_ok=True)
with out.open("w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
    writer.writeheader()
    writer.writerows(rows)
print(f"Wrote {len(rows)} sample rows to {out}")
