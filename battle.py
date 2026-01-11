## 75% 顶 右
## 高画质


import pyautogui
from pynput import keyboard
import time

# 配置区域
CONFIDENCE_LEVEL = 0.8 
img_dir = "battle_imgs/"
targets = [img_dir + "hot.png", 
           img_dir + "go.png", 
           img_dir + "auto.png", 
           img_dir + "reward.png"
           ]

# 停止标志位
stop_flag = False

def on_press(key):
    """监听按键回调"""
    global stop_flag
    try:
        if key == keyboard.Key.space:
            print("\n[检测到空格键] 正在准备停止程序...")
            stop_flag = True
            return False  # 停止监听器
    except Exception as e:
        print(f"监听异常: {e}")

# 启动全局监听器（非阻塞）
listener = keyboard.Listener(on_press=on_press)
listener.start()

# 获取屏幕尺寸并定义区域
screen_width, screen_height = pyautogui.size()
left_region = (0, 0, screen_width // 2, screen_height)
right_region = (screen_width // 2, 0, screen_width // 2, screen_height)
regions = [("左侧", left_region), ("右侧", right_region)]

def click_image_in_regions(image_path):
    """在屏幕左半部分寻找并点击，然后再在右半部分寻找并点击"""
    global stop_flag
    
    for name, rect in regions:
        if stop_flag:
            return False

        # print(f"正在尝试在 {name} 区域识别: {image_path}")
        
        try:
            # 寻找图像
            location = pyautogui.locateCenterOnScreen(
                image_path, 
                region=rect, 
                confidence=CONFIDENCE_LEVEL
            )
            
            if location:
                pyautogui.click(location)
                # print(f"  -> 已点击 {name} 区域的 {image_path}")
                time.sleep(0.5)
            else:
                print(f"  -> {name} 区域未找到")
        except Exception:
            # 捕获可能的 ImageNotFoundException 或其他图像处理异常
            # print(f"  -> {name} 区域扫描跳过")
            continue
            
    return True

def main():
    global stop_flag
    print("程序已启动。按 【空格键】 可随时停止。")
    print("5秒后开始执行，请切换到目标窗口...")
    time.sleep(5)

    try:
        while not stop_flag:
            for target in targets:
                if stop_flag:
                    break
                
                # 执行点击逻辑
                if not click_image_in_regions(target):
                    break
            
            if not stop_flag:
                # print("--- 一轮检测结束，1秒后继续 ---")
                time.sleep(1)
            
    except Exception as e:
        print(f"发生错误: {e}")
    finally:
        listener.stop()
        print("程序运行结束。")

if __name__ == "__main__":
    main()