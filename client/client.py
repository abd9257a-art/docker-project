import requests
import time
import logging

logging.basicConfig(
    level=logging.INFO,
<<<<<<< HEAD
    format="%(asctime)s - %(levelname)s - %(message)s"
=======
    format='%(asctime)s - %(levelname)s - %(message)s'
>>>>>>> edcb24ef639dd0fba53d140ced1c602f00780193
)

WEB_APP_URL = "http://web-app:5000"

def check_health():
    try:
<<<<<<< HEAD
        r = requests.get(f"{WEB_APP_URL}/health", timeout=5)
        if r.status_code == 200:
            logging.info("SUCCESS: App is healthy")
        else:
            logging.warning("WARNING: App returned " + str(r.status_code))
    except:
        logging.error("FAILED: Cannot connect to web-app")

if __name__ == "__main__":
    logging.info("START: Client started")
=======
        response = requests.get(f"{WEB_APP_URL}/health", timeout=5)
        if response.status_code == 200:
            logging.info(f"SUCCESS: Application is healthy! Status: {response.status_code}")
        else:
            logging.warning(f"WARNING: Unexpected status: {response.status_code}")
    except requests.exceptions.RequestException as e:
        logging.error(f"FAILED: Cannot connect to web-app: {e}")

if __name__ == "__main__":
    logging.info("START: Client started. Checking health every 10 seconds...")
>>>>>>> edcb24ef639dd0fba53d140ced1c602f00780193
    while True:
        check_health()
        time.sleep(10)
