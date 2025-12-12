This is a great idea for a project README\! A good README should clearly explain *what* the project is, *why* it exists, *how* to build it, and *how* to use it.

Here is a complete `README.md` structure based on your project details, using Markdown formatting common on GitHub.

-----

# 🕹️ Arduino Low-Budget Dual Joystick Controller

## Introduction

This repository contains the hardware instructions and software bridge needed to create a fully functional, low-budget DIY joystick/gamepad using an Arduino Uno/Nano and common electronic components. The final device acts as a **standard Xbox 360 controller** on a Windows PC, making it compatible with almost any modern PC game that supports XInput.

This project is ideal for electronics hobbyists, custom arcade builders, or anyone looking for a highly customizable input device without spending much money.

## ✨ Features

  * **Dual Analog Control:** Emulates the Left and Right analog thumbsticks (4 axes total).
  * **Multi-Button Support:** Includes 6 digital buttons (4 external buttons + 2 joystick clicks).
  * **Low Latency:** Uses a high-speed serial connection (115200 baud) for near real-time input.
  * **Platform Compatible:** Recognized by Windows as a native XInput device (Xbox 360 Controller).

## 🔌 Wiring Diagram

The two joysticks and six buttons are wired to the Arduino's analog and digital input pins.

| Component | Arduino Pin | Function |
| :--- | :--- | :--- |
| Joystick 1 (Left Stick) X-Axis | **A0** | Left Thumbstick X |
| Joystick 1 (Left Stick) Y-Axis | **A1** | Left Thumbstick Y |
| Joystick 1 Switch (SW1) | **D2** | Left Thumbstick Click |
| Joystick 2 (Right Stick) X-Axis | **A2** | Right Thumbstick X |
| Joystick 2 (Right Stick) Y-Axis | **A3** | Right Thumbstick Y |
| Joystick 2 Switch (SW2) | **D3** | Right Thumbstick Click |
| External Button 1 (BTN4) | **D4** | XInput Button **A** |
| External Button 2 (BTN5) | **D5** | XInput Button **B** |
| External Button 3 (BTN6) | **D6** | XInput Button **X** |
| External Button 4 (BTN7) | **D7** | XInput Button **Y** |

*All buttons should be wired between the Digital Pin and **GND** and use the internal **INPUT\_PULLUP** resistors in the Arduino code.*

## 💾 Setup Instructions

### Step 1: Arduino Code (The Sender)

1.  Open the Arduino IDE.
2.  Copy and paste the code from `dual_joystick_sender.ino` into a new sketch.
3.  Upload the sketch to your Arduino board.

This code reads the state of all 10 inputs and sends them over the USB serial port as a single, comma-separated string of 10 values (4 axes, 6 buttons).

### Step 2: PC Software (The Bridge)

The PC acts as a bridge, reading the serial data and using a virtual gamepad library to translate those values into XInput commands.

#### A. Install Dependencies

You need Python installed on your system. Then, install the required libraries:

```bash
# pyserial: Reads data from the Arduino
# vgamepad: Creates the virtual XBox controller
pip install pyserial vgamepad
```

#### B. Install the Virtual Controller Driver (Windows Only)

The `vgamepad` library **requires** the **ViGEmBus driver** to create virtual controllers on Windows.

1.  Search for and download the **ViGEmBus Setup** installer (often an `.msi` file).
2.  Install the driver and **reboot your computer**. **This step is mandatory.**

#### C. Run the Python Script

1.  **Crucial:** Before running, open `dual_joystick_bridge.py` and change the `SERIAL_PORT` variable to match your Arduino's COM port (e.g., `'COM3'`):

    ```python
    SERIAL_PORT = 'COM3'  # <<< CHANGE THIS!
    ```

2.  Run the script from your terminal:

    ```bash
    python dual_joystick_bridge.py
    ```

## 🎮 Usage and Testing

As long as the Python script is running, Windows will detect a connected Xbox 360 controller.

1.  **Verification:** To verify the controller is working, press **Windows Key + R**, type `joy.cpl`, and press Enter.
2.  Look for the **"Controller (XBOX 360 For Windows)"** entry. It should show a status of "OK."
3.  Click **Properties** and navigate to the **Test** tab. Move your physical joysticks and press the buttons—you should see the axes and buttons respond in the test utility.

## 🛑 Troubleshooting

| Error Message | Probable Cause | Solution |
| :--- | :--- | :--- |
| `AttributeError: module 'vgamepad' has no attribute 'XUSB_BTN_...'` | Incompatible/corrupted `vgamepad` installation. | **Use the provided `dual_joystick_bridge.py` script as it uses the correct constant structure.** If it still fails, the ViGEmBus driver is the likely culprit (see below). |
| `ERROR: Could not open serial port COMx` | Incorrect COM port or Arduino IDE is open. | Verify the `SERIAL_PORT` in the Python script is correct. Close the Arduino IDE Serial Monitor. |
| **Controller not recognized** or **Script crashes on gamepad initialization** | **ViGEmBus Driver Missing.** | **Install the ViGEmBus driver and reboot your PC.** This is the most common failure point. |
| **No response in `joy.cpl`** | Code-data mismatch or Y-axis inversion needed. | **Ensure your Arduino is running the latest 10-value sender sketch.** If axis movement is reversed, add a negative sign (`-`) to the corresponding `y_mapped` line in the Python script. |

## 👨‍💻 Contributing

Contributions are welcome\! If you have improvements for the code, wiring diagrams, or documentation, please submit a pull request.