#因為兩個的程式在不同的虛擬環境，所以需要透過subprocess
# 將兩個程式同時執行(為什麼分兩個下面有註解)
import subprocess

# 會使用到r是因為反斜槓，如果今天不使用我改成雙反斜槓
# 對我而言將路徑複製起來後加一個r以及上標點更快處理完成
# 兩個虛擬環境的路徑，因為在機械手臂需要用到3.8的版本
# 而yolov8再跑程式時出現warning需要用到3.10以上的版本所以我用3.11的版本，
# 因為出現了這個問題所以我更改為使用雙虛擬環境

yolo_python = r'C:\Users\zhanl\datasets\zhanliangyolo\Scripts\python.exe'  
# yolov8影像辨識的虛擬環境路徑
robot_python = r'C:\Users\zhanl\datasets\zhanliang0303\Scripts\python.exe'   
# 機械手臂虛擬環境的路径
yolo_script = r'C:\Users\zhanl\datasets\zhanliangyolo.py'  
# yolov8影像辨識控制路徑
robot_script = r'C:\Users\zhanl\datasets\zhanliangarm.py'  
# 機械手臂控制路徑
# 使用subprocess同時運行兩個虛擬環境下的程式
subprocess.Popen([yolo_python, yolo_script])
subprocess.Popen([robot_python, robot_script])
# 按enter後退出，並且需要下次執行前需要按下enter和按下執行才有辦法重新一次
input("Press Enter to exit...")
