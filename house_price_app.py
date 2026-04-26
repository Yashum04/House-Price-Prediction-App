import pickle
import streamlit as st
import pandas as pd

# =========================
# Load Model
# =========================
model = pickle.load(open('house_lr_model.pkl', 'rb'))

# =========================
# Title
# =========================
st.title('🏠 House Price Prediction App')

st.write('Enter the details below to predict house price')

# =========================
# Input Fields
# =========================
Square_Footage = st.number_input('Square Footage', min_value=500, max_value=10000, value=1500)
Num_Bedrooms = st.number_input('Number of Bedrooms', min_value=1, max_value=10, value=3)
Num_Bathrooms = st.number_input('Number of Bathrooms', min_value=1, max_value=10, value=2)
Year_Built = st.number_input('Year Built', min_value=1900, max_value=2025, value=2000)
Lot_Size = st.number_input('Lot Size (in acres)', min_value=0.1, max_value=10.0, value=1.0)
Garage_Size = st.number_input('Garage Size', min_value=0, max_value=5, value=1)
Neighborhood_Quality = st.number_input('Neighborhood Quality (1-10)', min_value=1, max_value=10, value=5)

# =========================
# Create DataFrame
# =========================
input_features = pd.DataFrame({
    'Square_Footage': [Square_Footage],
    'Num_Bedrooms': [Num_Bedrooms],
    'Num_Bathrooms': [Num_Bathrooms],
    'Year_Built': [Year_Built],
    'Lot_Size': [Lot_Size],
    'Garage_Size': [Garage_Size],
    'Neighborhood_Quality': [Neighborhood_Quality]
})

# =========================
# Show Input
# =========================
st.subheader('Input Summary')
st.write(input_features)

# =========================
# Prediction
# =========================
if st.button('Predict Price'):

    prediction = model.predict(input_features)
    predicted_price = round(prediction[0], 2)

    st.success(f'🏠 Estimated House Price: ₹ {predicted_price}')

    # =========================
    # Price Category
    # =========================
    if predicted_price > 800000:
        st.success('💎 High Value Property')
    elif predicted_price > 400000:
        st.info(' Mid-Range Property')
    else:
        st.warning(' Budget Property')