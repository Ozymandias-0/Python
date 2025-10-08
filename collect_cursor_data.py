import pyautogui # Imports external control
import time # Imports time module for delays
import keyboard # Imports keyboard module for key detection

a = 2
print("C to save data, q to quit, s to start")
time.sleep(1)

while True:
    if a == 1:
        if keyboard.is_pressed('c'):
            x, y = pyautogui.position()
            color = pyautogui.pixel(x, y)
            print(f"Position: ({x}, {y}) | Color: {color}", end="\r")
    if keyboard.is_pressed('q'):
        a = 0
        break
    if keyboard.is_pressed('s'):
        a = 1
        print("Starting again")
        time.sleep(1)