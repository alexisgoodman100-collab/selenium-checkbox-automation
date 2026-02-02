
from sel_fun_ex import (
    enter_password,
    enter_username,
    logout_button,
    my_driver,
    verify_message,
    username_field
)
import sel_fun_ex
import time
print(sel_fun_ex.__file__)

#-- OLD FUNCTIONS--
enter_username(my_driver,"tomsmith")
enter_password(my_driver, "SuperSecretPassword!")

#--ASSERTATIONS--
login_message = verify_message(my_driver)
assert "Welcome to the Secure Area" in login_message, "Login failed"
#print(f"DEBUG: login_message = '{login_message}' (length={len(login_message)})")

#--LOGOUT--
logout_button(my_driver)

#--CLOSE THE BROWSER--
time.sleep(5)
my_driver.quit()




