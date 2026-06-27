#define LEFT_MOTOR 8   // 왼쪽 모터
#define RIGHT_MOTOR 9   // 오른쪽 모터

void setup() {
  Serial.begin(9600);
  pinMode(LEFT_MOTOR, OUTPUT);
  pinMode(RIGHT_MOTOR, OUTPUT);
  stopMotors();
}

void loop() {
  if (Serial.available()) {
    String command = Serial.readStringUntil('\n');
    command.trim();

    if (command == "straight") {
      goStraight();
    } else if (command == "turn_left") {
      turnLeft();
    } else if (command == "turn_right") {
      turnRight();
    } else if (command == "stop") {
      stopMotors();
    }
  }
}

void goStraight() {
  digitalWrite(LEFT_MOTOR, LOW);
  digitalWrite(RIGHT_MOTOR, LOW);
}

void turnLeft() {
  digitalWrite(LEFT_MOTOR, LOW);
  digitalWrite(RIGHT_MOTOR, HIGH);
}

void turnRight() {
  digitalWrite(LEFT_MOTOR, HIGH);
  digitalWrite(RIGHT_MOTOR, LOW);
}

void stopMotors() {
  digitalWrite(LEFT_MOTOR, HIGH);
  digitalWrite(RIGHT_MOTOR, HIGH);
}
