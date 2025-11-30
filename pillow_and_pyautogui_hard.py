import pyautogui
import time

time.sleep(1)

steam_app_loc = pyautogui.locateOnScreen("steam_logo.png", confidence=0.8)

print(steam_app_loc)
if steam_app_loc:
    pyautogui.click(steam_app_loc)
    time.sleep(0.5)
    notifications_icon_loc = pyautogui.locateOnScreen("notifications_icon.png", confidence=0.95)
    print(notifications_icon_loc)
    if notifications_icon_loc:
        pyautogui.moveTo(notifications_icon_loc)
        time.sleep(0.5)
        pyautogui.move(xOffset=50, yOffset=0)
        pyautogui.click()
        pyautogui.move(xOffset=0, yOffset=30)
        pyautogui.click()
        time.sleep(1)
        edit_profile_loc = pyautogui.locateOnScreen("edit_profile_button.png", confidence=0.8)
        print(edit_profile_loc)
        if edit_profile_loc:
            pyautogui.click(edit_profile_loc)
            time.sleep(1)
            name_loc = pyautogui.locateOnScreen("name.png", confidence=0.8)
            print(name_loc)
            if name_loc:
                pyautogui.moveTo(name_loc)
                pyautogui.move(xOffset=0, yOffset=35)
                time.sleep(0.5)
                pyautogui.doubleClick()
                pyautogui.click()
                time.sleep(0.5)
                pyautogui.write("Ramzan Kadirov", interval=0.05)
                pyautogui.keyDown("Enter")
                pyautogui.keyUp("Enter")