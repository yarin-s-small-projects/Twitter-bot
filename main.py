import os
import time
from dotenv import load_dotenv
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import ElementClickInterceptedException, NoSuchElementException, TimeoutException

load_dotenv()

TWITTER_USERNAME = os.getenv("TWITTER_USERNAME")
TWITTER_PASSWORD = os.getenv("TWITTER_PASSWORD")
TWITTER_URL = os.getenv("TWITTER_URL")
INTERNET_SPEED_UP = int(os.getenv("INTERNET_SPEED_UP"))
INTERNET_SPEED_DOWN = int(os.getenv("INTERNET_SPEED_DOWN"))
INTERNET_SPEED_TEST_URL = os.getenv("INTERNET_SPEED_TEST_URL")

class InternetSpeedTwitterBot():
    def __init__(self):
        self.driver = webdriver.Chrome()
        self.wait = WebDriverWait(self.driver, 10)
        self.up = 0
        self.down = 0
        
    def get_internet_speed(self):
        self.driver.get(INTERNET_SPEED_TEST_URL)
        # Accept cookies if prompted
        try:
            accept_cookies = self.wait.until(EC.element_to_be_clickable((By.ID, "onetrust-accept-btn-handler")))
            # Scroll to element and wait a bit
            self.driver.execute_script("arguments[0].scrollIntoView(true);", accept_cookies)
            time.sleep(0.5)
            # Try JavaScript click if regular click fails
            try:
                accept_cookies.click()
            except ElementClickInterceptedException:
                self.driver.execute_script("arguments[0].click();", accept_cookies)
        except TimeoutException:
            pass
        go_button = self.wait.until(EC.element_to_be_clickable((By.CLASS_NAME, "start-text")))
        go_button.click()
        
        # Wait for the test to complete by checking for actual speed values (not "—")
        max_wait_time = 90  # Maximum time to wait for test completion
        start_time = time.time()
        
        while time.time() - start_time < max_wait_time:
            try:
                down_element = self.driver.find_element(By.CLASS_NAME, "download-speed")
                up_element = self.driver.find_element(By.CLASS_NAME, "upload-speed")
                down_text = down_element.text
                up_text = up_element.text
                
                # Check if both values are numeric (not "—")
                if down_text and up_text and down_text != "—" and up_text != "—":
                    try:
                        self.down = float(down_text)
                        self.up = float(up_text)
                        print(f"Speed test complete: {self.down} Mbps down, {self.up} Mbps up")
                        break
                    except ValueError:
                        pass
            except NoSuchElementException:
                pass
            
            time.sleep(2)  # Check every 2 seconds
        else:
            print("Warning: Speed test timed out or couldn't read values")
            self.down = 0
            self.up = 0
    
    def login_to_twitter(self):
        self.driver.get(TWITTER_URL)
        # Wait for username field to appear
        time.sleep(4)  # Initial wait for page load
        username_input = self.wait.until(EC.presence_of_element_located((By.NAME, "text")))
        print("found username input")
        username_input.send_keys(TWITTER_USERNAME)
        username_input.send_keys(Keys.ENTER)
        time.sleep(4)  # Wait for transition to password input
        # Wait for password field to appear - use WebDriverWait for reliability
        try:
            password_input = self.wait.until(EC.presence_of_element_located((By.NAME, "password")))
            print("found password input")
        except TimeoutException:
            # Sometimes Twitter uses a different flow, try alternative selector
            password_input = self.wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "input[type='password']")))
        
        password_input.send_keys(TWITTER_PASSWORD)
        password_input.send_keys(Keys.ENTER)
        # Wait for login to complete
        time.sleep(5)
    
    def tweet_at_provider(self):
        self.login_to_twitter()
        tweet_compose = self.wait.until(EC.element_to_be_clickable((By.XPATH, "//*[@id='react-root']/div/div/div[2]/main/div/div/div/div/div/div[3]/div/div[2]/div[1]/div/div/div/div[2]/div[1]/div/div/div/div/div/div/div/div/div/div/div/div[1]/div/div/div/div/div/div[2]/div/div/div/div")))
        tweet = (f"Hey Internet Provider, why is my internet speed {self.down}down/{self.up}up "
                 f"when I pay for {INTERNET_SPEED_DOWN}down/{INTERNET_SPEED_UP}up?")
        tweet_compose.send_keys(tweet)
        tweet_button = self.wait.until(EC.element_to_be_clickable((By.XPATH, "//*[@id='react-root']/div/div/div[2]/main/div/div/div/div/div/div[3]/div/div[2]/div[1]/div/div/div/div[2]/div[2]/div[2]/div/div/div/button/div/span/span")))
        tweet_button.click()
    
    def close_browser(self):
        self.driver.quit()
        
if __name__ == "__main__":
    bot = InternetSpeedTwitterBot()
    bot.get_internet_speed()
    bot.tweet_at_provider()
    bot.close_browser()