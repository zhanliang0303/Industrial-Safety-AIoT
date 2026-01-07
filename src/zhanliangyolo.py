import cv2
from ultralytics import YOLO
import time
import os
#cv2用途：開啟和處理攝像頭影像。
# 繪製邊界框、標註文字，顯示和處理每一幀影像。
# 程式中，cv2 被用來從攝像頭讀取影像（cv2.VideoCapture()），
# 以及將檢測結果顯示到視訊畫面上（如 cv2.imshow() 和 cv2.rectangle()）。

#ultralytics、yolo用途：用來加載 YOLO 模型並執行物體檢測。
# 程式中，透過 YOLO('best.pt') 來使用我訓練好的 YOLO 模型。
# 並透過 model(frame) 來對每一幀影像進行物體檢測。

#time用途：計算錄製時間，用來控制程式運行時長。
# 程式中，用 time.time() 來取得當前時間，
# 並通過與錄製開始時間的比較來決定何時停止錄製。

#os用途：檢查資料夾是否存在，並創建儲存檢測結果的資料夾。
# 程式中，用 os.path.exists() 來檢查資料夾是否已經存在，
# 並使用 os.makedirs() 來創建目錄。
# os.path.join() 來生成完整的檔案路徑。

# 套用的模型，best.pt為訓練完最好的模型
# 這個模型已經經過訓練並保存為 'best.pt'，
# 用來進行工安設備（安全帽、安全背心）的辨識
model = YOLO('best.pt')

# 開啟攝像頭
# '0' 表示使用我的電腦並默認攝像頭
cap = cv2.VideoCapture(0)

# 定義需要檢測的類別(會附上檢查類別的程式碼以及結果)
# 0: Hardhat (安全帽), 7: Safety Vest (工安背心), 
# 2: NO-Hardhat (無安全帽), 4: NO-Safety Vest (無工安背心)
class_indices = [0, 2, 4, 7]  

# 設定錄製持續時間為 10 秒
duration = 10  
start_time = time.time()  # 開始錄製的時間點

# 用來存儲檢測到的物體類型和置信度
yolo_objects = []  

# 開始攝像頭讀取和辨識循環
while True:       #無窮迴圈，在還沒遇到break會一直執行後面的程式
    ret, frame = cap.read()  # 讀取攝像頭的影像 
    #ret是一個布林值(True、False)代表是否讀取到影像
    #Frame代表從攝像頭捕捉到的一幀影像
    #cap為cv2.VideoCapture()裡創建的物件，負責與攝像頭互動
    #read()讀當前的參數並丟回結果
    if not ret:     #這邊表示如果布林值為錯誤時在顯示結果時吃現無法讀取攝像頭(如附圖)
        print("無法讀取攝像頭")
        break     #在沒有讀取到攝像頭的話也沒有辦法做到影像辨識

    # 使用模型進行預測，傳入每一幀的圖像
    #results為模型預測的結果，裡面也會包含邊界框、物體類別、置信度，(後續會再加入詳細要求)
    results = model(frame)

    # 解析檢測結果，處理每一幀的預測結果
    for result in results:  
        for box in result.boxes: #result.boxes為所有物體資訊
            class_id = int(box.cls[0])  # 提取物體類別ID
            conf = box.conf[0]  # 提取置信度
            if conf > 0.5:  # 只處理置信度高於 0.5 的物體
                # 只檢測我們設定的物體類別 (安全帽和工安背心)
                if class_id in class_indices:
                    # 取得邊界框的坐標 (x1, y1, x2, y2)
                    # box.xyxy[0] 提供該物體在影像中的邊界框的四個座標點 
                    # (x1, y1, x2, y2)，用來框住物體。
                    x1, y1, x2, y2 = map(int, box.xyxy[0])  
                    # 在圖像上繪製邊界框，使用藍色的矩形框住物體
                    # cv2.rectangle在影像上繪製藍色矩形框，以標示出偵測到的物體。
                    cv2.rectangle(frame, (x1, y1), (x2, y2), (255, 0, 0), 2)
                    # 顯示物體類別和置信度，標註在邊界框的上方
                    # 使用 cv2.putText 將物體的類別名稱和精準度顯示在邊界框的上方。
                    # 這裡的 f"{model.names[class_id]}: {conf:.2f}" 是格式化輸出
                    # 顯示類別名稱以及置信度到小數點後兩位。
                    cv2.putText(frame, f"{model.names[class_id]}: {conf:.2f}", (x1, y1 - 10), 
                                cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 0, 0), 2)

                    # 儲存檢測到的物體類型和置信度到清單
                    # 將每個偵測到的物體類別和精準度加入 
                    # yolo_objects 清單中，方便後續儲存或顯示。
                    yolo_objects.append((model.names[class_id], conf))

    # 顯示處理後的影像（帶有邊界框的預測結果）
    # 這行將加上邊界框和標籤的影像顯示在視窗中，
    # 讓使用者能即時看到 YOLO 模型的偵測結果。
    cv2.imshow('YOLOv8 Detection', frame)

    # 根據錄製時間決定何時結束，達到設定的時間後跳出循環(迴圈)
    if time.time() - start_time > duration:
        break

# 錄製結束，關閉視窗
cap.release()
cv2.destroyAllWindows()

# 創建資料夾來儲存檢測結果，如果資料夾不存在則創建
# output_dir 是要儲存檢測結果的資料夾名稱，我在這取名yolo)。
# os.path.exists(output_dir) 用來檢查資料夾是否已經存在。
# 如果資料夾不存在，os.makedirs(output_dir) 就會創建它，
# 以便後續的檢測結果能夠儲存到這個資料夾中。

output_dir = "yolo_objects"  
if not os.path.exists(output_dir):
    os.makedirs(output_dir)

# 將檢測結果寫入文件，文件名為 "YOLO.txt"
# output_file 是要保存的檔案路徑，
# 使用 os.path.join(output_dir, "YOLO.txt") 
# 將檔案名稱和資料夾路徑組合成一個完整的路徑。
# with open(output_file, "w") as f: 打開（或創建）名為 YOLO.txt 的檔案，
# 以寫入模式 w 來寫入內容。
# yolo_objects 是之前儲存的檢測結果的清單。
# 每個項目由物體類別名稱（obj）和精準度（conf）組成。
# f.write(f"Equipment: {obj}, Accuracy: {conf:.2f}\n")
# 會將每個物體的類別和置信度格式化後寫入檔案，置信度保留兩位小數。

output_file = os.path.join(output_dir, "YOLO.txt")
with open(output_file, "w") as f:
    for obj, conf in yolo_objects:
        f.write(f"Equipment: {obj}, Accuracy: {conf:.2f}\n")

# 這段程式碼會將檢測結果即時顯示在終端。
# 如果不需要在終端顯示結果，可以將這段刪除
for obj, conf in yolo_objects:
   print(f"equipment: {obj}, Accuracy: {conf:.2f}") 

# 打印提示信息，告知結果已保存
print(f"檢測結果已儲存到 {output_file}")