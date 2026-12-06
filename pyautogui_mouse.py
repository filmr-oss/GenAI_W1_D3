import pyautogui
from PIL import ImageGrab

pyautogui.moveTo(500, 300, duration=1)
pyautogui.click()

pyautogui.write("Hello, World!", interval=0.1)

pyautogui.rightClick()
pyautogui.scroll(-5)
pyautogui.scroll(5)

ImageGrab.grab().save("screenshot.png")

print("Screenshot saved!")