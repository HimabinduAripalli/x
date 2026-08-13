
import streamlit as st
import joblib

# Load model
model = joblib.load("iris_model.pkl")

# Page title
st.title("🌸 Iris Flower Prediction")

st.write(
    "Enter the flower measurements "
    "to predict the flower species."
)

# User inputs
sepal_length = st.number_input(
    "Sepal Length",
    min_value=0.0,
    value=5.1
)

sepal_width = st.number_input(
    "Sepal Width",
    min_value=0.0,
    value=3.5
)

petal_length = st.number_input(
    "Petal Length",
    min_value=0.0,
    value=1.4
)

petal_width = st.number_input(
    "Petal Width",
    min_value=0.0,
    value=0.2
)

# Prediction
if st.button("Predict"):

    input_data = [[
        sepal_length,
        sepal_width,
        petal_length,
        petal_width
    ]]

    prediction = model.predict(input_data)

    flower_names = [
        "Setosa",
        "Versicolor",
        "Virginica"
    ]

    result = flower_names[prediction[0]]

    st.success(
        f"Predicted Flower: {result}"
    )
