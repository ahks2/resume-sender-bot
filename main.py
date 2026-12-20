from selenium import webdriver
from selenium.webdriver.firefox.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
import time
from selenium.common.exceptions import NoSuchElementException
###-----------------Constants------------------------###
EMAIL = "Your Email"
PASSWORD = ""
###-----------------Setup------------------------###
try:
    with open("resumes_sent.txt","r") as data:
        companys_sent = [line.strip() for line in data.readlines()]
except FileNotFoundError:
    with open("resumes_sent.txt","w") as data:
        pass
    with open("resumes_sent.txt","r") as data:
        companys_sent = [line.strip() for line in data.readlines()]


firefox_driver = r'C:\Users\RYCOM10818\Downloads\Compressed\geckodriver.exe'
bridge = Service(executable_path=firefox_driver)
browser = webdriver.Firefox(service=bridge)

browser.get("https://www.e-estekhdam.com/")
###-----------------Functions------------------------###
def find(xpath):
    return browser.find_element("xpath",xpath)

###-----------------Sign in------------------------###
signin_button = find("/html/body/header/div[1]/div/div/div[1]/div[2]/div/a[2]")
signin_button.click()

WebDriverWait(browser,10).until(EC.presence_of_all_elements_located((By.XPATH,'//*[@id="usernamex"]')))

email_input = find('//*[@id="usernamex"]')
email_input.send_keys(EMAIL)
time.sleep(2)
next_button = find('//*[@id="smt-btn"]')
next_button.click()

# WebDriverWait(browser,10).until(EC.presence_of_all_elements_located((By.XPATH,'//*[@id="body-part"]/div[2]/div[1]/input')))
time.sleep(5)

password_input = find('//*[@id="body-part"]/div[2]/div[1]/input')
password_input.send_keys(PASSWORD)
time.sleep(2)
next_button = find('//*[@id="footer-part"]/input')
next_button.click()
time.sleep(5)
###-----------------find jobs------------------------###

for a in range (1,4):
    try:
        browser.get("https://www.e-estekhdam.com/")
        job_search_input = find('//*[@id="tab-job"]/form/div/div[1]/input')
        job_search_input.send_keys("python")
        job_search_button = find('//*[@id="tab-job"]/form/div/div[3]/a')
        job_search_button.click()
        company_name = find(f'//*[@id="content"]/div/div/div/div/div/div[2]/div[4]/div/div[{a}]/a[3]/div[1]/div[2]/div[1]/div[1]/div').text
        if company_name not in companys_sent:
            job_application = find(f"/html/body/div[1]/div/div/div/div/div/div/div[2]/div[4]/div/div[{a}]/a[3]/div[1]/div[1]/span")
            job_application.click()
            send_resume_button = find("/html/body/div[1]/div/div/div/div/div/div/div[2]/div/div[1]/a")
            send_resume_button.click()
            send_resume2_button = find("/html/body/div[1]/div/div/div/div/div/div[2]/div/div/div[2]/div/form/div[9]/div/button")
            send_resume2_button.click()
            with open("resumes_sent.txt","a") as data:
                data.write(f"\n{company_name}")
            time.sleep(5)
        else:
            print("already sent.")
    except NoSuchElementException:
        pass

print("Horray! All jobs have been checked today.")
browser.close()
