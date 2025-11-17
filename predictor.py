import pickle

with open("model.pkl", "rb") as f:
    model = pickle.load(f)

with open("vectorizer.pkl", "rb") as f:
    vectorizer = pickle.load(f)

def classify_text(message):
    vect = vectorizer.transform([message])
    pred = model.predict(vect)[0]
    prob = model.predict_proba(vect)[0][1]  # probability of "spam"
    label = "spam" if pred == "spam" else "ham"
    return {"label": label, "probability": prob}
