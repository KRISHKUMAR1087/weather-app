import streamlit as st
import requests
from dotenv import load_dotenv
import os

load_dotenv()

st.set_page_config(page_title= 'Weather App',page_icon= '🌤️')

API_KEY = os.getenv('WEATHER_API_KEY')

st.title('Weather App 🌤️')

st.write('Enter the name of the city below and click "Get Weather" to see the results.')

city = st.text_input('Enter the city name:').strip()

API_URL =f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

if(st.button('Fetch Weather Data')):

    response = requests.get(API_URL)

    if(response.status_code == 200):
        data = response.json()
        st.success('Weater data fetched sucessfully')
        temprature = data['main']['temp']
        humidity = data['main']['humidity']
        weather = data['weather'][0]['main']
        wind_speed = data['wind']['speed'] 
        name = data['name']
        country = data['sys']['country']

        st.subheader(f'weather for {city} in {country}')
        col1, col2 = st.columns(2)
        col3, col4 = st.columns(2)
    
        col1.metric('temprature',f'🌡️{temprature}℃')
        col2.metric('humidity',f'💧{humidity}%')
        col3.metric('wind speed',f'🌫️{wind_speed} m/s')
        col4.metric('weather',f'☀️{weather}')
    else:
        st.error('Please enter the city name')
     