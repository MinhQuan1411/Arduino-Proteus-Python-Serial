#include <Servo.h>

Servo myServo;
const int servoPin = 9;
int currentAngle = 0;

void setup() {
  myServo.attach(servoPin);
  Serial.begin(9600);
}

void loop() {
  if (Serial.available()) {
    String input = Serial.readStringUntil('\n');
    int angle = input.toInt();
    angle = constrain(angle, 0, 180);  // Giới hạn trong khoảng 0–180
    myServo.write(angle);
    currentAngle = angle;
  }
}
