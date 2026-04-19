from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
import time
import os

# 1. Configure Chrome Options for Headless Execution
chrome_options = Options()
chrome_options.add_argument("--headless")  # Essential for LocalSystem/Jenkins
chrome_options.add_argument("--no-sandbox") # Bypasses OS security model
chrome_options.add_argument("--disable-dev-shm-usage") # Overcomes limited resource problems
chrome_options.add_argument("--window-size=1920,1080") # Set a virtual window size

# Initialize the Chrome Driver with options
driver = webdriver.Chrome(options=chrome_options)

try:
    # 2. Check whether the form page opens successfully
    # IMPORTANT: Ensure Jenkins has access to this path. 
    # It's better to use a relative path if the file is in the Jenkins workspace.


    current_dir = os.getcwd()
    file_path = "file:///" + os.path.join(current_dir, "index.html").replace("\\", "/")

    driver.get(file_path)    
    assert "Student Feedback Registration" in driver.title
    print("Test 1: Page opened successfully (Headless).")

    # 3. Leave mandatory fields blank and check error messages
    submit_btn = driver.find_element(By.ID, "submitBtn")
    submit_btn.click()
    time.sleep(1)
    name_error = driver.find_element(By.ID, "nameError").text
    assert "Student Name is required" in name_error
    print("Test 2: Blank field validation working.")

    # 4. Enter invalid email format
    driver.find_element(By.ID, "email").send_keys("invalid-email")
    submit_btn.click()
    email_error = driver.find_element(By.ID, "emailError").text
    assert "valid email" in email_error
    print("Test 3: Email validation working.")

    # 5. Check Reset Button
    driver.find_element(By.ID, "studentName").send_keys("Test User")
    driver.find_element(By.ID, "resetBtn").click()
    assert driver.find_element(By.ID, "studentName").get_attribute("value") == ""
    print("Test 4: Reset button working.")

    # 6. Enter valid data and verify submission
    driver.find_element(By.ID, "studentName").send_keys("John Doe")
    driver.find_element(By.ID, "email").send_keys("john@example.com")
    driver.find_element(By.ID, "mobile").send_keys("9876543210")
    
    dept_dropdown = Select(driver.find_element(By.ID, "department"))
    dept_dropdown.select_by_visible_text("Computer Science")
    
    driver.find_element(By.ID, "male").click()
    
    feedback = "This is a great course and I am learning a lot from these tasks."
    driver.find_element(By.ID, "comments").send_keys(feedback)
    
    submit_btn.click()
    
    # Note: Alerts can sometimes be tricky in headless mode.
    # If the alert doesn't fire, you may need to check the DOM for success indicators.
    time.sleep(1)
    alert = driver.switch_to.alert
    assert "successfully" in alert.text
    alert.accept()
    print("Test 5: Valid submission working.")

except Exception as e:
    print(f"Test failed due to: {e}")
    # Optional: Take a screenshot to debug what Jenkins "sees"
    driver.save_screenshot("error_screenshot.png")
    raise e

finally:
    driver.quit()