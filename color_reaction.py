# This is meant to detect for a specific color and position that the user can set with other inputs 
# Make sure to install the required libraries:
import pyautogui
import time
import keyboard

print("Press 's' to start/stop clicking the saved data")
print("'z' to quit and start input detection, ")
print("and 'c' to calibrate the color detection.")
a = 0
b = 0

while True:
    if keyboard.is_pressed('z'):
        if a == 1:
            a = 0
            print("Stopping input detection for 30 seconds.")
            time.sleep(30)
            
        if a == 0:
            a = 1
            print("Starting input detection")
            time.sleep(2)
            
    if a == 1:
        if keyboard.is_pressed('c'):
            x, y = pyautogui.position()
            color = pyautogui.pixel(x, y)
            print(f"Calibrated Position: ({x}, {y}) | Color: {color}")
        if keyboard.is_pressed('s'):
            if b == 0:
                b = 1
                print("Starting clicking")
                time.sleep(1)
            elif b == 1:
                b = 0
                print("Stopping clicking")
                time.sleep(1)
    if b == 1:
        if pyautogui.pixel(x, y) == color:
                x2, y2 = pyautogui.position()
                pyautogui.click(x, y)
                print("Clicked!")
                pyautogui.click(x2, y2)
                print("Returned to original position")

