from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time
from selenium.common.exceptions import NoSuchElementException
import os
from dotenv import load_dotenv

load_dotenv()

TWITTER_PASSWORD = os.getenv("TWITTER_PASSWORD")
TWITTER_ID = os.getenv("TWITTER_ID")
PROMISED_DOWN = float(150)
PROMISED_UP = float(10)


class InternetSpeedTwitterBot:

    def __init__(self):
        options = webdriver.ChromeOptions()
        options.add_experimental_option("detach", True)
        self.driver = webdriver.Chrome(options=options)
        self.up = None
        self.down = None

    def get_internet_speed(self):
        self.driver.get("https://www.speedtest.net/")
        time.sleep(5)
        accept_button = self.driver.find_element(By.CSS_SELECTOR, value="button#onetrust-accept-btn-handler")
        accept_button.click()
        go_button = self.driver.find_element(By.CSS_SELECTOR, value="a.js-start-test")
        go_button.click()
        time.sleep(50)
        self.down = float(self.driver.find_element(By.XPATH, value='//*[@id="container"]/div[1]/div[3]/div/div/div/'
                                                                   'div[2]/'
                                                                   'div[3]/div[1]/div[3]/div/div[3]/div/div/div'
                                                                   '[2]/div[1]/'
                                                                   'div[1]/div/div[2]/span').text)
        self.up = float(self.driver.find_element(By.XPATH, value='//*[@id="container"]/div[1]/div[3]/div/div/div/'
                                                                 'div[2]/'
                                                                 'div[3]/div[1]/div[3]/div/div[3]/div/div/div'
                                                                 '[2]/div[1]/'
                                                                 'div[2]/div/div[2]/span').text)
        if self.down < PROMISED_DOWN or self.up < PROMISED_UP:
            self.tweet_at_provider()
        self.driver.quit()
        return f"Down : {self.down}\nUp : {self.up}"
        
    def tweet_at_provider(self):
        self.driver.get("https://x.com")
        time.sleep(10)
        try:
            cookie_button = self.driver.find_element(By.XPATH, value='//*[@id="layers"]/div/div/div'
                                                                     '/div/div/div[2]/button[1]')
            cookie_button.click()
        except NoSuchElementException:
            pass
        time.sleep(2)
        sign_in_button = self.driver.find_element(By.XPATH, value='//*[@id="react-root"]/div/div/div['
                                                                         '2]/main/div/div/div[1]/div/div/div'
                                                                         '[3]/div[4]/a')
        sign_in_button.click()
        time.sleep(12)
        username_input = self.driver.find_element(By.CSS_SELECTOR, value="input[autocomplete='username']")
        username_input.send_keys(TWITTER_ID, Keys.ENTER)
        time.sleep(2)
        password_input = self.driver.find_element(By.CSS_SELECTOR, value="input[autocomplete='current-password']")
        password_input.send_keys(TWITTER_PASSWORD, Keys.ENTER)
        time.sleep(13)
        twitter_text = self.driver.find_element(By.CSS_SELECTOR, value="div.public-DraftEditor-content")
        text_tweet = (f"Hey Irancel, Why is my internet speed {self.down} down/{self.up} up when I pay for {PROMISED_DOWN}"
                      f" down/{PROMISED_UP} up?")
        twitter_text.send_keys(text_tweet)
        post_button = self.driver.find_element(By.XPATH, value='//*[@id="react-root"]/div/div/div[2]/main/div/div/'
                                                               'div/div/div/div[3]/div/div[2]/div[1]/div/div/div/'
                                                               'div[2]/div[2]/div[2]/div/div/div/button')
        post_button.click()


twitter_bot = InternetSpeedTwitterBot()
print(twitter_bot.get_internet_speed())



