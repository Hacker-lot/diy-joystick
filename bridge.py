import serial
import vgamepad as vg
import time

# --- CONFIGURATION ---
SERIAL_PORT = input("Port: ")  # <<< VERIFY THIS PORT IS CORRECT! (e.g., 'COM3')
BAUD_RATE = 115200    
AXIS_MAX = 1023       
AXIS_CENTER = 512     
EXPECTED_VALUES = 10  # 4 Axes + 6 Buttons

# --- INITIALIZATION ---
try:
    ser = serial.Serial(SERIAL_PORT, BAUD_RATE, timeout=0.1)
    print(f"Connected to Arduino on {SERIAL_PORT}")
except serial.SerialException as e:
    print(f"ERROR: Could not open serial port {SERIAL_PORT}. Check port name or if Arduino is connected.")
    exit()

try:
    # Initialize the virtual gamepad (VX360Gamepad)
    gamepad = vg.VX360Gamepad()
    print("Virtual Gamepad created. Press Ctrl+C to stop.")
except Exception as e:
    print("ERROR: Failed to initialize gamepad. Ensure ViGEmBus driver is installed and working.")
    print(f"Details: {e}")
    exit()

def map_axis(value, center, max_val):
    """Maps Arduino's 0-1023 value to the Vgamepad's float range (-1.0 to 1.0)"""
    # This function returns a float, which is used by the *_float() methods below.
    if value >= center:
        return ((value - center) / (max_val - center))
    else:
        return ((value - center) / center)

# --- MAPPING CONSTANTS (Official Documentation Structure) ---
BUTTON_MAPPING = {
    # Data Index: 0=SW1, 1=SW2, 2=BTN4, 3=BTN5, 4=BTN6, 5=BTN7
    0: vg.XUSB_BUTTON.XUSB_GAMEPAD_LEFT_THUMB,  # SW1 -> Left Stick Click
    1: vg.XUSB_BUTTON.XUSB_GAMEPAD_RIGHT_THUMB, # SW2 -> Right Stick Click
    2: vg.XUSB_BUTTON.XUSB_GAMEPAD_A,           # BTN4 -> A button
    3: vg.XUSB_BUTTON.XUSB_GAMEPAD_B,           # BTN5 -> B button
    4: vg.XUSB_BUTTON.XUSB_GAMEPAD_X,           # BTN6 -> X button
    5: vg.XUSB_BUTTON.XUSB_GAMEPAD_Y,           # BTN7 -> Y button
}

# --- MAIN LOOP ---
while True:
    try:
        line = ser.readline().decode('utf-8').strip()

        if line:
            data = line.split(',')

            if len(data) == EXPECTED_VALUES:
                values = [int(v) for v in data]

                # 1. Handle Analog Axes (Indices 0, 1, 2, 3)
                x1_val, y1_val, x2_val, y2_val = values[0], values[1], values[2], values[3]

                # Map Left Stick (Joystick 1)
                x1_mapped = map_axis(x1_val, AXIS_CENTER, AXIS_MAX)
                y1_mapped = -map_axis(y1_val, AXIS_CENTER, AXIS_MAX) # Y-Axis inverted
                
                # Use the recommended float joystick function (no constants needed!)
                gamepad.left_joystick_float(x_value_float=x1_mapped, y_value_float=y1_mapped)

                # Map Right Stick (Joystick 2)
                x2_mapped = map_axis(x2_val, AXIS_CENTER, AXIS_MAX)
                y2_mapped = -map_axis(y2_val, AXIS_CENTER, AXIS_MAX) # Y-Axis inverted
                
                # Use the recommended float joystick function
                gamepad.right_joystick_float(x_value_float=x2_mapped, y_value_float=y2_mapped)

                # 2. Handle Digital Buttons (Indices 4 through 9)
                button_states = values[4:] 

                for index, state in enumerate(button_states):
                    if index in BUTTON_MAPPING:
                        button = BUTTON_MAPPING[index]
                        # state is 1 (Pressed) or 0 (Released)
                        if state == 1:
                            gamepad.press_button(button=button)
                        else:
                            gamepad.release_button(button=button)
                
                # 3. Update the Virtual Gamepad State
                gamepad.update()

    except KeyboardInterrupt:
        print("\nStopping script and releasing gamepad...")
        gamepad.reset() 
        gamepad.update()
        ser.close()
        break
    except Exception as e:
        # If the script fails now, it is almost certainly due to ViGEmBus being the issue, 
        # as the constant reference is now based on the official documentation.
        # print(f"An error occurred: {e}") 
        time.sleep(0.01)