from dotenv import load_dotenv
import os

load_dotenv()
'''- import is a Python keyword used to load a module.
- os is a built-in Python module.
- It provides functions to interact with the operating system.
- One of its features is accessing environment variables
'''


BASE_URL = os.getenv(
    "ORANGEHRM_BASE_URL",
    "https://opensource-demo.orangehrmlive.com",
).rstrip("/")
# The os.getenv function retrieves the value of the environment variable ORANGEHRM_BASE_URL.
#Below line sets a default value of "https://opensource-demo.orangehrmlive.com" if the environment variable is not set.
#ORANGEHRM_USERNAME the os.getenv function retrieves the value of the environment variable ORANGEHRM_USERNAME.
USERNAME = os.getenv("ORANGEHRM_USERNAME", "Admin")
PASSWORD = os.getenv("ORANGEHRM_PASSWORD", "admin123")
LOGIN_URL = f"{BASE_URL}/web/index.php/auth/login"

INVALID_LOGINS = (
    ("wrongUser", "wrong123"),
    ("Admin", "badPassword"),
    ("fakeAdmin", "admin123"),
)
INVALID_EMPLOYEE = "Zzxqwvk Nonexisting"
NEW_EMPLOYEE_FIRST_NAME = "Graduation"
NEW_EMPLOYEE_LAST_NAME = "Tester"
ADD_USER_FIELDS = ("User Role", "Employee Name", "Username", "Password")
SIDEBAR_ITEMS = (
    "Admin",
    "PIM",
    "Leave",
    "Time",
    "Recruitment",
    "My Info",
    "Performance",
    "Dashboard",
    "Directory",
)
