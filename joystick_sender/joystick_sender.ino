// --- PIN DEFINITIONS ---
// Joystick 1 (Left Stick/Main Axes)
const int X1_PIN = A0; // Joystick 1 VRX
const int Y1_PIN = A1; // Joystick 1 VRY
const int SW1_PIN = 2; // Joystick 1 SW (Digital Pin 2)

// Joystick 2 (Right Stick/Secondary Axes)
const int X2_PIN = A2; // Joystick 2 VRX
const int Y2_PIN = A3; // Joystick 2 VRY
const int SW2_PIN = 3; // Joystick 2 SW (Digital Pin 3)

// External Button Pins (D4 through D7)
const int BTN_PINS[] = {4, 5, 6, 7}; // Example: Buttons 1, 2, 3, 4
const int NUM_BUTTONS = 4;

// --- GLOBAL VARIABLES ---
// Array to hold all 4 axis values (0-1023)
int axisValues[4]; 
// Array to hold all button states (0 or 1)
int buttonStates[6]; // SW1, SW2, BTN4, BTN5, BTN6, BTN7

void setup() {
  // Initialize Serial Communication at a high baud rate (must match PC script)
  Serial.begin(115200);

  // Initialize all digital button pins as inputs with pull-up resistors
  // Pins 2 and 3 (SW1, SW2)
  pinMode(SW1_PIN, INPUT_PULLUP);
  pinMode(SW2_PIN, INPUT_PULLUP);

  // Pins 4 through 7 (External Buttons)
  for (int i = 0; i < NUM_BUTTONS; i++) {
    pinMode(BTN_PINS[i], INPUT_PULLUP);
  }
}

void loop() {
  // 1. Read Analog Joystick Axes
  axisValues[0] = analogRead(X1_PIN); // X1
  axisValues[1] = analogRead(Y1_PIN); // Y1
  axisValues[2] = analogRead(X2_PIN); // X2
  axisValues[3] = analogRead(Y2_PIN); // Y2

  // 2. Read Digital Button States (LOW = Pressed = 1)
  buttonStates[0] = (digitalRead(SW1_PIN) == LOW) ? 1 : 0; // SW1 (Left Stick Click)
  buttonStates[1] = (digitalRead(SW2_PIN) == LOW) ? 1 : 0; // SW2 (Right Stick Click)
  
  // Read external buttons (D4, D5, D6, D7)
  for (int i = 0; i < NUM_BUTTONS; i++) {
    buttonStates[i + 2] = (digitalRead(BTN_PINS[i]) == LOW) ? 1 : 0;
  }

  // 3. Construct the Data String
  // Format: X1,Y1,X2,Y2,SW1,SW2,BTN4,BTN5,BTN6,BTN7\n
  // (Total 4 Axes + 6 Buttons = 10 values)
  String dataString = "";

  // Append Axes (4 values)
  for (int i = 0; i < 4; i++) {
    dataString += String(axisValues[i]) + ",";
  }

  // Append Buttons (6 values, the last one without a trailing comma)
  for (int i = 0; i < 5; i++) {
    dataString += String(buttonStates[i]) + ",";
  }
  dataString += String(buttonStates[5]); // Last button without a comma

  // 4. Send the Data over Serial
  Serial.println(dataString);

  // Small delay to prevent flooding the serial buffer
  delay(10);
}