from datetime import datetime
import openpyxl
from POM.Login import LoginPage


# Data-driven test using Excel
class ExcelDataProvider:
    def __init__(self, file_path):
        self.file_path = file_path #instance variable for storing the file path(test_dta.xlsx)
        self.workbook = openpyxl.load_workbook(file_path) #opening a workbook
        self.sheet = self.workbook.active #opening a active sheet form the workbook

    #creating a function to get test data
    def get_test_data(self):
        #storing an empty list
        test_data = []
        #using for loop getting the required data from the excel file
        for row in range(2, self.sheet.max_row + 1):  # Skip header row
            test_id = self.sheet.cell(row=row, column=1).value
            username = self.sheet.cell(row=row, column=2).value
            password = self.sheet.cell(row=row, column=3).value
            #appending the test_id,username,password in the test_data list
            test_data.append((test_id, username, password)) # [(test_id,username,password)]
        return test_data

    def write_result(self, test_id, result):
        for row in range(2, self.sheet.max_row + 1):
            if self.sheet.cell(row=row, column=1).value == test_id:
                self.sheet.cell(row=row, column=4).value = datetime.now().date() #writing the current date of the test
                self.sheet.cell(row=row,column=5).value = datetime.now().strftime("%I:%M %p") #writing the current time of the test
                self.sheet.cell(row=row,column=6).value = 'Roshan' #writing the name of the tester
                self.sheet.cell(row=row, column=7).value = result #writing the result of the test
                break
        self.workbook.save(self.file_path) #saving the workbook
    #function to close the workbook
    def close(self):
        self.workbook.close()

# Test case
def test_login_with_excel_data(driver):
    # Initialize data provider
    data_provider = ExcelDataProvider("test_data.xlsx")
    test_cases = data_provider.get_test_data() #[(test_id,username,password)]

    # Initialize page object
    login_page = LoginPage(driver)

    for test_id, username, password in test_cases:
        # Navigate to URL
        login_page.navigate_to_url("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")

        # Perform login
        login_page.enter_username(username)
        login_page.enter_password(password)
        login_page.click_login()

        # Check result and write to Excel
        if login_page.is_login_successful():
            data_provider.write_result(test_id, "PASS")
            login_page.logout()
        elif login_page.is_login_failed():
            data_provider.write_result(test_id, "FAIL")
        else:
            data_provider.write_result(test_id, "ERROR")

    data_provider.close()