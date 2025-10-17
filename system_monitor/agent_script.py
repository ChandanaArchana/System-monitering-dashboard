import platform
import psutil
import requests
import socket
import schedule
import time

def get_ip():
    try:
        return socket.gethostbyname(socket.gethostname())
    except:
        return "127.0.0.1"

def get_location():
    try:
        response = requests.get("https://ipinfo.io/json")
        data = response.json()
        return {
            "country": data.get("country", "Unknown"),
            "state": data.get("region", "Unknown"),
            "city": data.get("city", "Unknown")
        }
    except Exception as e:
        print("Error fetching location:", e)
        return {
            "country": "Unknown",
            "state": "Unknown",
            "city": "Unknown"
        }

def send_system_info():
    location = get_location()
    data = {
        "hostname": platform.node(),
        "ip_address": get_ip(),
        "os": platform.system(),
        "cpu": platform.processor(),
        "ram": f"{psutil.virtual_memory().total // (1024**2)} MB",
        "location": location,
        "device_type": "laptop",
    }

    try:
        response = requests.post("http://127.0.0.1:8000/report/", json=data)
        print("Status Code:", response.status_code)
        print("Response:", response.json())
    except Exception as e:
        print("Error sending data:", e)

# Schedule every 1 minutes
schedule.every(1).minutes.do(send_system_info)

print("Agent started. Sending system info every 1 minutes...")

while True:
    schedule.run_pending()
    time.sleep(1)