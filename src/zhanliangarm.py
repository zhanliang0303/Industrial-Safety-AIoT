import os  # 用於處理檔案和目錄相關的操作
from wlkata_mirobot import WlkataMirobot  # 引入 WlkataMirobot 庫來控制機械臂

# 創建機械臂(會自動讀取在哪個孔)
arm = WlkataMirobot()
# 回歸機械臂的初始零點（同步模式），確保機械臂在標準位置上
arm.home()

# 讀取檔案並計算安全帽和背心的次數
def count_objects(file_path):
    no_hardhat_count = 0  # 記錄戴安全帽的次數
    vest_count = 0  # 記錄沒有穿工安背心的次數
    
    # 檢查檔案是否存在
    if os.path.exists(file_path):
        with open(file_path, 'r') as file:  # 開啟檔案讀取
            # 逐行讀取檢測結果，並根據類型增加計數
            for line in file:
                if "NO-Hardhat" in line:  # "Hardhat" 是戴安全帽的名稱
                    no_hardhat_count += 1
                elif "Safety Vest" in line:  
                    # "NO-Safety Vest" 表示沒有穿工安背心
                    vest_count += 1

    # 返回計算結果
    return no_hardhat_count, vest_count

# 指定檢測結果的檔案路徑
detected_file = "yolo_objects/YOLO.txt"
# 調用函數來得到沒有安全帽和有工安背心的次數
no_hardhat_count, vest_count = count_objects(detected_file)

# 判斷次數並抓取相應的牌子
if no_hardhat_count >= 10:
    print("安全帽未達到10次")
    # 移動到打叉的牌子位置
    arm.set_tool_pose(30,  -220,  200, roll=30.0, pitch=-70, yaw=-10)  
    # 這是打叉牌子的位置
    arm.gripper_open()
    # 打開夾子準備抓取
    arm.set_tool_pose(30,  -220,  140, roll=30.0, pitch=-70, yaw=-10) 
    # 移動到牌子的高度以便抓取
    arm.gripper_close()
    # 關閉夾子抓取
    arm.set_tool_pose(30,  -220,  200, roll=30.0, pitch=-70, yaw=-10) 
    # 提升機械臂到原始高度
else:
    print("背心達到十次")
    # 移動到打勾的牌子位置
    arm.set_tool_pose(200,  -50,  180, roll=50.0, pitch=-30, yaw=-10) 
    # 這是打勾牌子的高點
    arm.gripper_open()
    # 打開夾子準備抓取
    arm.set_tool_pose(240,  -50,  140, roll=50.0, pitch=-30, yaw=-10)  
    # 移動到牌子的高度以便抓取
    arm.gripper_close()
    # 關閉夾子抓取
    arm.set_tool_pose(200,  -50,  180, roll=50.0, pitch=-30, yaw=-10)   
    # 提升到原始高度

# 斷開機械臂的連接
arm.disconnect()