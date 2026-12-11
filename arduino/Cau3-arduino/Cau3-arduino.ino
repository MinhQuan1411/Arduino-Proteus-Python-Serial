#include <Servo.h>

Servo myServo;         // Tạo đối tượng servo
const int servoPin = 9; // Chân kết nối servo (D9)

void setup() {
  myServo.attach(servoPin);  // Gán servo vào chân D9
}

void loop() {
  // Quay từ 0 lên 180 độ
  for (int angle = 0; angle <= 180; angle += 5) {
    myServo.write(angle);    // Gửi góc đến servo
    delay(200);              // Chờ để quan sát chuyển động
  }

  // Quay từ 180 xuống 0 độ
  for (int angle = 180; angle >= 0; angle -= 5) {
    myServo.write(angle);
    delay(200);
  }
}
