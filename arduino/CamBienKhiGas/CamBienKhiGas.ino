#include <LiquidCrystal.h>

LiquidCrystal lcd(12, 11, 5, 4, 3, 2);

#define greenLed 6
#define redLed 7
#define MQ2_DigitalPin 8

unsigned long elapsedTime = 0;
bool state = LOW, preState = LOW;

void setup() {
  lcd.begin(16, 2);
  Serial.begin(9600);
  pinMode(MQ2_DigitalPin, INPUT);
  pinMode(greenLed, OUTPUT);
  pinMode(redLed, OUTPUT);

  // Khởi tạo trạng thái LED khi chưa phát hiện khí gas
  digitalWrite(greenLed, HIGH);  // LED xanh sáng (anode chung)
  digitalWrite(redLed, LOW);     // LED đỏ tắt
  lcd.setCursor(0, 0);
  lcd.print("No Gas Detected");
}

void loop() {
  if (millis() - elapsedTime >= 100) {
    state = digitalRead(MQ2_DigitalPin);

    if (state != preState) {
      lcd.clear();

      if (state == HIGH) {
        lcd.setCursor(0, 0);
        lcd.print("Gas Detected!");
        digitalWrite(greenLed, LOW);   // LED xanh tắt
        digitalWrite(redLed, HIGH);    // LED đỏ sáng
        Serial.println("DETECTED");
      } else {
        lcd.setCursor(0, 0);
        lcd.print("No Gas Detected");
        digitalWrite(greenLed, HIGH);  // LED xanh sáng
        digitalWrite(redLed, LOW);     // LED đỏ tắt
        Serial.println("SAFE");
      }

      preState = state;
    }

    elapsedTime = millis();
  }
}
