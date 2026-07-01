import streamlit as st
import requests

API_KEY = "e136ece4d9ce9aca70d3e4e4cc481b6e"
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

st.header("Find the Weather")

city = st.text_input("Enter the City")
submit_button = st.button("Find")

if submit_button and city:
    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }
    
    try:
        response = requests.get(BASE_URL, params=params)
        
        if response.status_code == 200:
            data = response.json()
            
            temp = data["main"]["temp"]
            condition = data["weather"][0]["main"]
            
            st.write("---")
            
            col1, col2 = st.columns(2)
            
            with col1:
                st.write("### Temperature")
                st.write(f"## {int(temp)}°C")
                
            with col2:
                st.write("### Condition")
                st.write(f"## {condition}")
                    
        else:
            st.error("City not found. Please double-check your spelling or API key.")
            
    except requests.exceptions.ConnectionError:
        st.error("Network Error: Could not connect to the internet.")
                
           

