from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

texts = [
    # Food
    "swiggy food", "zomato order", "restaurant dinner", "lunch", 
    "breakfast", "cafe coffee", "snacks", "grocery store", "supermarket", "swiggy instamart", "blinkit",
    
    # Transport
    "uber ride", "ola cab", "bus ticket", "train travel", 
    "flight ticket", "metro card recharge", "auto rickshaw", "rapido",
    
    # Fuel
    "petrol", "diesel", "cng station", "indian oil", "bharat petroleum",
    
    # Bills & Utilities
    "electricity bill", "water bill", "internet recharge", "wifi bill",
    "mobile postpaid bill", "gas cylinder", "dth recharge", "apartment maintenance",
    
    # Shopping
    "amazon order", "flipkart shopping", "myntra clothes", "shoes", 
    "electronics", "mall shopping", "apparel",
    
    # Entertainment
    "movie tickets", "bookmyshow", "netflix subscription", "amazon prime", 
    "spotify premium", "video games", "steam", "concert tickets",
    
    # Health & Fitness
    "doctor fee", "pharmacy medicines", "hospital bill", "apollo",
    "gym membership", "health insurance", "blood test",
    
    # Investment & Savings
    "mutual funds sip", "stock market", "zerodha", "groww", 
    "cryptocurrency", "fixed deposit", "recurring deposit"
]

labels = [
    # Food
    "Food", "Food", "Food", "Food", 
    "Food", "Food", "Food", "Food", "Food", "Food", "Food",
    
    # Transport
    "Transport", "Transport", "Transport", "Transport", 
    "Transport", "Transport", "Transport", "Transport",
    
    # Fuel
    "Fuel", "Fuel", "Fuel", "Fuel", "Fuel",
    
    # Bills & Utilities
    "Bills", "Bills", "Bills", "Bills",
    "Bills", "Bills", "Bills", "Bills",
    
    # Shopping
    "Shopping", "Shopping", "Shopping", "Shopping", 
    "Shopping", "Shopping", "Shopping",
    
    # Entertainment
    "Entertainment", "Entertainment", "Entertainment", "Entertainment", 
    "Entertainment", "Entertainment", "Entertainment", "Entertainment",
    
    # Health & Fitness
    "Health", "Health", "Health", "Health",
    "Health", "Health", "Health",
    
    # Investment & Savings
    "Investment", "Investment", "Investment", "Investment", 
    "Investment", "Investment", "Investment"
]

#Train model
vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(texts)

model = LogisticRegression()
model.fit(X, labels)

#Prediction function
def predict_category(text):
    X_test = vectorizer.transform([text])
    return model.predict(X_test)[0]