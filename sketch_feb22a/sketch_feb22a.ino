// 핀 번호 설정 (우리가 전선을 꽂은 번호)
const int trigPin = 9;
const int echoPin = 10;

void setup() {
  // 노트북과 대화하기 위한 통속(Baud Rate) 설정
  Serial.begin(9600); 
  pinMode(trigPin, OUTPUT); // 초음파 나가는 통로
  pinMode(echoPin, INPUT);  // 초음파 들어오는 통로
}

void loop() {
  // 1. 초음파 발사 신호 보내기
  digitalWrite(trigPin, LOW);
  delayMicroseconds(2);
  digitalWrite(trigPin, HIGH);
  delayMicroseconds(10);
  digitalWrite(trigPin, LOW);

  // 2. 돌아온 시간(us) 측정
  long duration = pulseIn(echoPin, HIGH);

  // 3. 측정된 시간 데이터를 시리얼 포트로 전송
  Serial.println(duration);

  // 4. 데이터가 너무 빠르면 읽기 힘드니 0.1초 쉼
  delay(100); 
}
