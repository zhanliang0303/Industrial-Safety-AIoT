#include <Wire.h> //Wire用於控制 I2C， ex:mfrc522 i2c,lcd 
#include <MFRC522_I2C.h>  //導入mfrc522的庫
#include <LiquidCrystal_I2C.h>  // 引入 LCD 库
#include <WiFi.h>  //導入wifi 
#include <HTTPClient.h> //http進行網路通信
#include <ESP32Servo.h> // 導入控制micro servo 9g 的庫
#define I2C_RFID_ADDRESS 0x28 //MFRC I2C位置
#define I2C_LCD_ADDRESS 0x27   //LCD I2C位置
#define RST_PIN 5        // Reset 腳位
#define RED_LED_PIN 12   // 红色 LED 腳位
#define GREEN_LED_PIN 14 // 綠色 LED 腳位
#define BLUE_LED_PIN 27  // 藍色 LED 腳位
#define BUZZER_PIN 13    // 蜂鳴器引脚
Servo myServo; 
int servoPin = 15; 
MFRC522_I2C mfrc522(I2C_RFID_ADDRESS, RST_PIN, &Wire);  // 創建 RFID 对象
LiquidCrystal_I2C lcd(I2C_LCD_ADDRESS, 16, 2); // 創建 LCD 對象
// 自己的兩張卡片的 UID
byte card1UID[] = {0x98, 0xF0, 0x3F, 0x6E}; // 卡片1的 UID
byte card2UID[] = {0xD3, 0xA4, 0xE1, 0x07}; // 卡片2的 UID
// 網路名稱和密碼
const char* ssid = "zhanliang";
const char* password = "bncc97679";
// Google Sheets 連接的表格
const char* googleScriptURL = "https://script.google.com/macros/s/AKfycbxrUxoJRd5soZYTWkUabRffewy189wEYQf8cc7fHL5sZ4NdRIouaQ0FmYx_qKmVBqOU/exec";
// 宣告sendToGoogleSheets函数
void sendToGoogleSheets(String uid, String name);

void setup() 
{
  Serial.begin(115200);
  WiFi.begin(ssid, password); //連接wifi
  while (WiFi.status() != WL_CONNECTED) 
  {
    delay(1000);  //1秒
    Serial.println("Connecting to WiFi...");
  }
  Serial.println("Connected to WiFi"); //連接到wifi顯示Connected to WiFi
   // 伺服馬達初始化
  myServo.attach(servoPin);
  myServo.write(0); // 將伺服馬達設置為初始位置 (0 度)
  // 初始化RFID和LCD
  Wire.begin();         
  mfrc522.PCD_Init();   
  lcd.init();           
  lcd.backlight();      
  // 設置腳位模式
  pinMode(BUZZER_PIN, OUTPUT);
  pinMode(RED_LED_PIN, OUTPUT);
  pinMode(GREEN_LED_PIN, OUTPUT);
  pinMode(BLUE_LED_PIN, OUTPUT);
  // 初始時顯示藍燈
  digitalWrite(BLUE_LED_PIN, HIGH);
  digitalWrite(RED_LED_PIN, LOW);
  digitalWrite(GREEN_LED_PIN, LOW);
  digitalWrite(BUZZER_PIN, LOW);
  //lcd顯示
  lcd.setCursor(0, 0); //第一行
  lcd.print("Put whitecard or");
  lcd.setCursor(0, 1); //第二行
  lcd.print("magneticbuckle");
  Serial.println(F("Scan PICC to see UID...")); //serial moton 顯示
}
void loop() 
{
  if (mfrc522.PICC_IsNewCardPresent() && mfrc522.PICC_ReadCardSerial()) 
  //檢查新卡片並讀取卡片序號 
  {
    byte cardUID[4]; //將讀取到的UID儲存到cardUID
    for (byte i = 0; i < 4; i++) 
    {
      cardUID[i] = mfrc522.uid.uidByte[i];
    }
    // 比较 UID
    bool isCard1 = true;
    bool isCard2 = true;
    for (byte i = 0; i < 4; i++) 
    {
      if (cardUID[i] != card1UID[i]) 
      {
        isCard1 = false;
      }
      if (cardUID[i] != card2UID[i]) 
      {
        isCard2 = false;
      }
    }
    // 將UID轉換為字串
    String uidStr = "";
    for (byte i = 0; i < 4; i++) 
    {
      uidStr += String(cardUID[i], HEX);
      if (i < 3) uidStr += ":";
    }
    // 確定卡的名稱並顯示名稱
    String name = "";
    if (isCard1 && !isCard2) 
    {
      name = "Zhanliang";
    } 
    else if (!isCard1 && isCard2) 
    {
      name = "Zongxun";
    } 
    else 
    {
      name = "Unknown";
    }
    //上傳UID以及名稱至GOOGLE SHEETS
    sendToGoogleSheets(uidStr, name);
    
    if (isCard1 && !isCard2) 
    {
      Serial.println(F("hello Zhanliang!"));
      lcd.clear();
      lcd.setCursor(0, 0);
      lcd.print("Hello Zhanliang!");
      // 讀取到卡片一顯示綠燈
      myServo.write(90);
      delay(2000);
      digitalWrite(BLUE_LED_PIN, LOW);
      digitalWrite(RED_LED_PIN, LOW);
      digitalWrite(GREEN_LED_PIN, HIGH);
      digitalWrite(BUZZER_PIN, HIGH);
      delay(500);
    } 
    else if (!isCard1 && isCard2) 
    {
      Serial.println(F("hello Zongxun!"));
      lcd.clear();
      lcd.setCursor(0, 0);
      lcd.print("Hello Zongxun!");
      myServo.write(90);
      delay(2000);
      // 讀取到卡片二顯示綠燈
      digitalWrite(BLUE_LED_PIN, LOW);
      digitalWrite(RED_LED_PIN, LOW);
      digitalWrite(GREEN_LED_PIN, HIGH);
      digitalWrite(BUZZER_PIN, HIGH);
      delay(500);
    } 
    else 
    {
      Serial.println(F("No valid card detected!"));
      lcd.clear();
      lcd.setCursor(0, 0);
      lcd.print("Invalid Card!");
      myServo.write(0);
      // 讀取卡片無效顯示紅燈
      digitalWrite(BLUE_LED_PIN, LOW);
      digitalWrite(RED_LED_PIN, HIGH);
      digitalWrite(GREEN_LED_PIN, LOW);
      digitalWrite(BUZZER_PIN, HIGH);
      delay(3000);
    }
    mfrc522.PICC_HaltA(); // 停止讀取
    mfrc522.PCD_StopCrypto1(); // 结束加密
  } 
  else 
  {
     myServo.write(0);
    // 待機時顯示藍燈
    digitalWrite(BLUE_LED_PIN, HIGH);
    digitalWrite(RED_LED_PIN, LOW);
    digitalWrite(GREEN_LED_PIN, LOW);
    digitalWrite(BUZZER_PIN, LOW);
  }
}
void sendToGoogleSheets(String uid, String name) 
{
  if (WiFi.status() == WL_CONNECTED) //檢查是否連接到網路
  {
    HTTPClient http;  //發送HTTP請求
    String url = String(googleScriptURL) + "?uid=" + uid + "&name=" + name; 
    http.begin(url);  //初始化HTTP請求至上面指定的URL
    int httpResponseCode = http.GET(); //發送http.GET得到回應代碼
    if (httpResponseCode > 0) //檢查回應是否大於0以確定是否成功
    {  
      String response = http.getString();  //獲取伺服器返回的內容
      Serial.println(response);  //返回內容顯示於SERIAL MOTION
    } 
    else 
    {
      Serial.println("Error on HTTP request");  //當大於0時顯示錯誤信息
    }
    http.end();  //結束HTTP請求
  } 
  else 
  {
    Serial.println("WiFi not connected");  //未連接網路顯示沒連線
  }
}
