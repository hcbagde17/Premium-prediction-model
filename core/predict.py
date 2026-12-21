import pickle

def load_model():
    with open('model/model.pkl','rb') as f:
        model = pickle.load(f)
    return model
MODEL_VERSION='1.0.0'

def predict_model(df):
    model = load_model()
    prediction = model.predict(df)[0]
    probabilities = model.predict_proba(df)[0]
    class_probabilities = {
            str(label): float(probability)
            for label, probability in zip(model.classes_, probabilities)
    }
    return prediction,probabilities,class_probabilities
