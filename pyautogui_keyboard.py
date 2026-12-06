import pyautogui
import time

time.sleep(5)   

pyautogui.typewrite("Hello, World!", interval=0.1)

pyautogui.hotkey('cmd', 'a')  # Select all text
pyautogui.hotkey('cmd', 'c')  # Copy selected text 
pyautogui.hotkey('cmd', 'v')  # Paste copied text
pyautogui.press('enter')  # Press Enter key
pyautogui.press('backspace')  # Press Backspace key

#holding down the shift key while typing
pyautogui.keyDown('shift')
pyautogui.typewrite("This text is in uppercase.", interval=0.1)
pyautogui.keyUp('shift')    


screensot = pyautogui.screenshot()
screensot.save("screenshot.png")
