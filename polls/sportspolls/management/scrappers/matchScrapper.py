import undetected_chromedriver as uc
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import json

def randomDelay(delay=8):
    time.sleep(delay)

driver = uc.Chrome()


def getfixtures(url, storage_path):
    try:
        driver.implicitly_wait(10)

        #driver.get('https://www.flashscore.com/football/england/premier-league/fixtures/')
        driver.get(url)

        #handle consent burnner
        try:
            consentbtn = driver.find_element(By.XPATH,'//*[@id="onetrust-accept-btn-handler"]')
            print('consent button present.')
            consentbtn.click()
        except:
            print("consent button doesn't exist")

        try:
            # showmore = driver.find_element(By.XPATH, '//*[@id="live-table"]/div[1]/div/div/a')
            showmore = WebDriverWait(driver, 20).until(
                EC.element_to_be_clickable((By.XPATH, '//*[@id="live-table"]/div[1]/div/div/a'))
            )
            # driver.execute_script("arguments[0].scrollIntoView(true);", showmore)
            print('button exists')
            showmore.click()
        except:
            print('show more button dont exist')

        #load all matches
        while True:
            try:
                # showmore = driver.find_element(By.XPATH, '//*[@id="live-table"]/div[1]/div/div/a')
                showmore = WebDriverWait(driver, 20).until(
                    EC.element_to_be_clickable((By.XPATH, '//*[@id="live-table"]/div[1]/div/div/a'))
                )
                # driver.execute_script("arguments[0].scrollIntoView(true);", showmore)
                print('button exists')
                showmore.click()
            except:
                print('button dont exists')
                break


        # stores the fixtures in a list
        fixtures = []
        # waits for all matches to load
        matches = WebDriverWait(driver, 10).until(
            EC.presence_of_all_elements_located(
                (By.CSS_SELECTOR, "div.event__match.event__match--withRowLink.event__match--static.event__match--scheduled.event__match--twoLine")
            )
        ) 
        for match in matches:
            try:
                matchtime = match.find_element(By.CLASS_NAME,"event__time").text
                hometeam = match.find_element(By.CSS_SELECTOR, "div.event__homeParticipant span.wcl-name_jjfMf").text
                awayteam = match.find_element(By.CSS_SELECTOR, "div.event__awayParticipant span.wcl-name_jjfMf").text
                print(f'{hometeam} vs {awayteam} at {matchtime}')

                event = {
                    "home_team_name" : hometeam,
                    "away_team_name" : awayteam,
                    "match_day_time" : matchtime
                }

                fixtures.append(event)
            except Exception as e:
                print(f"Ran into an exception: {e}")

        #save to json file if fixtures not empty
        if fixtures:
            output_path = storage_path
            with open (output_path, "w", encoding="utf-8") as json_file:
                json.dump(fixtures, json_file, indent=4)
            print(f"fixtures saved to {output_path}")
        else:
            print("No fixtures to save")

    finally:
        driver.quit()


        

