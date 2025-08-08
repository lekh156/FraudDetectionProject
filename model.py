from sklearn.feature_extraction.text import CountVectorizer
from sklearn.linear_model import LogisticRegression
import joblib

# Example training data
X_train = ['fraud@upi', 'scammer@ybl', 'fake@oksbi', 'shop@okaxis', 'grocery@paytm']
y_train = [1, 1, 1, 0, 0]  # 1 = Fraud, 0 = Legit

# Vectorize UPI IDs
vectorizer = CountVectorizer()
X_vec = vectorizer.fit_transform(X_train)

# Train model
model = LogisticRegression()
model.fit(X_vec, y_train)

# Save model and vectorizer
joblib.dump(model, 'upi_model.pkl')
joblib.dump(vectorizer, 'upi_vectorizer.pkl')
