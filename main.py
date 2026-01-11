## 100% 顶 流畅
import pyautogui
import cv2
import numpy as np
import time
import os
from pynput import keyboard  # 新增：键盘监听
import threading  # 新增：多线程处理键盘监听

# ===================== 配置参数（请根据实际情况修改）=====================
# 图像文件路径（确保图片为游戏内实际截图，分辨率匹配）
img_dir = "imgs/"

# 图像识别参数
CONFIDENCE = 0.8                # 匹配置信度（0-1，越高越精准）
SCREENSHOT_REGION = (448,228,1959,1167)            # 截图区域（None为全屏，格式：(x,y,width,height)）
CLICK_DELAY = 0.2           # 点击后延迟（秒）
SLEEP_AFTER_TIMER = 0.2               # 识别计时圆圈后的等待时间


EXIT_FLAG = False


# ===================== 核心工具函数 =====================
def load_image(img_path):
    """加载图像并转换为灰度图（用于匹配）"""
    if not os.path.exists(img_path):
        raise FileNotFoundError(f"图像文件不存在：{img_path}")
    img = cv2.imread(img_path, 0)  # 0表示灰度图
    return img

def find_image_on_screen(target_img, confidence=CONFIDENCE, region=SCREENSHOT_REGION):
    """
    在屏幕上查找目标图像
    返回：匹配位置的中心坐标(x,y)，未找到返回None
    """
    # 截取屏幕图像
    screenshot = pyautogui.screenshot(region=region)
    screenshot_gray = cv2.cvtColor(np.array(screenshot), cv2.COLOR_RGB2GRAY)
    
    # 模板匹配
    result = cv2.matchTemplate(screenshot_gray, target_img, cv2.TM_CCOEFF_NORMED)
    min_val, max_val, min_loc, max_loc = cv2.minMaxLoc(result)
    
    # 判断是否匹配成功
    if max_val >= confidence:
        # 计算目标图像中心坐标
        h, w = target_img.shape
        center_x = max_loc[0] + w // 2
        center_y = max_loc[1] + h // 2
        # 如果指定了截图区域，修正坐标
        if region:
            center_x += region[0]
            center_y += region[1]
        return (center_x, center_y)
    return None

def safe_click(pos, delay=CLICK_DELAY):
    """安全点击：移动鼠标到目标位置并点击，添加延迟"""
    if not pos:
        return
    pyautogui.moveTo(pos[0], pos[1], duration=0.1)  # 平滑移动鼠标
    pyautogui.click()
    time.sleep(delay)


def on_key_press(key):
    global EXIT_FLAG
    try:
        # 检测空格键按下
        if key == keyboard.Key.space:
            print("\n检测到空格键按下，准备退出程序...")
            EXIT_FLAG = True
            # 停止键盘监听
            return False
    except Exception as e:
        print(f"键盘监听出错：{e}")


# ===================== 主逻辑 =====================

map_mode = False
type = "normal"

def main():
    print("Program Start!")
    time.sleep(2)

    global EXIT_FLAG
    listener = keyboard.Listener(on_press=on_key_press)
    listener.start()


    try:
        start_img = load_image(img_dir + "starts.png")
        battle_img = load_image(img_dir + "quick_battle.png")
        reward_img = load_image(img_dir + "reward.png")
        limited_img = load_image(img_dir + "limited.png")
        if map_mode:
            map_img = load_image(img_dir + "lqsg.png")
            normal_img = load_image(img_dir + "normal.png")
            crazy_img = load_image(img_dir + "crazy.png")
    except Exception as e:
        print(f"加载图像失败：{e}")
        return

    print("脚本已启动，按 Ctrl+C 停止...")
    pyautogui.FAILSAFE = True  # 移动鼠标到左上角可紧急停止
    pyautogui.PAUSE = 0.05     # 所有pyautogui操作的默认延迟

    # no_game_cnt = 0
    try:
        while not EXIT_FLAG:

            if map_mode: # map_mode
                map_pos = find_image_on_screen(map_img)
                if map_pos:
                    safe_click(map_pos, 0.2)
                    time.sleep(1)
                    if type == "normal":
                        print("normal battle!")
                        normal_pos = find_image_on_screen(normal_img)
                        if normal_pos :
                            safe_click(normal_pos, 0.2)
                            time.sleep(1)
                    else:
                        crazy_pos = find_image_on_screen(crazy_img)
                        if crazy_pos:
                            safe_click(crazy_pos, 0.2)
                            time.sleep(1)
            
            else: # boss_mode
                start_pos = find_image_on_screen(start_img)
                if EXIT_FLAG:
                    break
                if start_pos:
                    print("检测到「确定」按钮，点击进入游戏...")
                    safe_click(start_pos, 0.2)
                    time.sleep(1)
                    continue 


            battle_pos = find_image_on_screen(battle_img)
            if EXIT_FLAG:
                break
            if battle_pos:
                safe_click(battle_pos,0.2)
                time.sleep(3)

            reward_pos = find_image_on_screen(reward_img)
            if EXIT_FLAG:
                break
            if reward_pos:
                safe_click(reward_pos,0.2)
                time.sleep(1)


            limited_pos = find_image_on_screen(limited_img)
            if(limited_pos):
                break

            
            # safe_click(MONSTER_CLICK_POS, 0.2)

            

            

    except KeyboardInterrupt:
        print("\n脚本已手动停止")
    except Exception as e:
        print(f"脚本运行出错：{e}")

if __name__ == "__main__":
    main()