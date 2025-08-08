import random
import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.linear_model import LogisticRegression
import joblib

# Generate synthetic UPI data
def generate_upi_ids(n=500):
    legit_prefixes = ['shop', 'store', 'grocery', 'medical', 'pharmacy', 'books']
    legit_domains = ['@ybl', '@oksbi', '@okaxis', '@okhdfcbank', '@paytm']

    fraud_prefixes = ['fraud', 'scammer', 'fake', 'cheater', 'trap', 'hack']
    fraud_domains = ['@upi', '@ybl', '@okbank', '@okhdfc']

    data = []

    for _ in range(n):
        if random.random() < 0.2:  # 20% fraud
            prefix = random.choice(fraud_prefixes)
            domain = random.choice(fraud_domains)
            upi = prefix + str(random.randint(100, 999)) + domain
            label = 1
        else:
            prefix = random.choice(legit_prefixes)
            domain = random.choice(legit_domains)
            upi = prefix + str(random.randint(100, 999)) + domain
            label = 0
        data.append((upi, label))

    df = pd.DataFrame(data, columns=['upi_id', 'label'])
    return df

# Create data and train model
df = generate_upi_ids(1000)
X = df['upi_id']
y = df['label']

vectorizer = CountVectorizer()
X_vec = vectorizer.fit_transform(X)

model = LogisticRegression()
model.fit(X_vec, y)

# Save model
joblib.dump(model, 'upi_model.pkl')
joblib.dump(vectorizer, 'upi_vectorizer.pkl')

print("✅ Model trained and saved.")
