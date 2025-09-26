import undetected_chromedriver as uc
from selenium.webdriver.common.by import By
import pandas as pd
import time
from datetime import datetime, timedelta

# Chrome options
options = uc.ChromeOptions()
options.add_argument("--headless")
options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")

driver = uc.Chrome(options=options)

start_date = datetime(2025, 4, 25)
end_date = datetime(2025, 6, 25)

data = []

while start_date <= end_date:
    date_str = start_date.strftime("%Y-%m-%d")
    url = f"https://tickets.paytm.com/flights/flightSearch/AMD-Ahmedabad/DEL-Delhi/1/0/0/E/{date_str}"
    print(f"Scraping for date: {date_str}")
    driver.get(url)
    
    time.sleep(15) 

    flights = driver.find_elements(By.CLASS_NAME, "Zd5XZ")
    print(f"{len(flights)} flights found")

    for flight in flights:
        try:
            
            airline = flight.find_element(By.CLASS_NAME, "amk5q").text
            departure_time = flight.find_element(By.CLASS_NAME, "ZLquk").text
            arrival_time = flight.find_elements(By.CLASS_NAME, "ZLquk")[1].text
            duration = flight.find_element(By.CLASS_NAME, "tsRPP").text
            price = flight.find_element(By.CLASS_NAME, "CvxdD").text
            departure_city = flight.find_elements(By.CLASS_NAME, "XrESd")[0].text
            arrival_city = flight.find_element(By.CLASS_NAME, "XrESd.P7uBv").text

            data.append({
                "Date": date_str,
                "Departure City": departure_city,
                "Arrival City": arrival_city,
                "Airline": airline,
                "Departure Time": departure_time,
                "Arrival Time": arrival_time,
                "Duration": duration,
                "Price": price
            })
        except Exception as e:
            print("Skipping a flight due to error:", e)

    start_date += timedelta(days=1)

driver.quit()

df = pd.DataFrame(data)
df.to_excel("paytm_flights_apr_to_jun.xlsx", index=False)

print("All scraping completed. Data saved to Excel and CSV.")
