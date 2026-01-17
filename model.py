from sklearn.ensemble import RandomForestClassifier
from preprocessing import preprocess_data

def train_model():
    (X_train, X_test, y_train, y_test), encoder = preprocess_data()

    model = RandomForestClassifier()
    model.fit(X_train, y_train)

    return model, encoder

def predict_student(student_data):
    model, encoder = train_model()
    prediction = model.predict([student_data])[0]
    return encoder.inverse_transform([prediction])[0]
