import json
import os
import time
import sys
import ctypes
import threading

# ================= 配置区域 =================
DOWNLOAD_PATH = os.path.join(os.path.expanduser("~"), "Downloads")
DESKTOP_PATH = os.path.join(os.path.expanduser("~"), "Desktop")
DELETE_SOURCE = True 
# ===========================================

# 记录最近处理过的文件，防止重复触发
# 格式：{文件名: 处理时间}
recent_processed_files = {}

def log(msg):
    cur_time = time.strftime("%H:%M:%S", time.localtime())
    print(f"[{cur_time}] {msg}")

def async_alert(title, message, style):
    def run_box():
        ctypes.windll.user32.MessageBoxW(0, message, title, style | 0x1000)
    threading.Thread(target=run_box, daemon=True).start()

def is_google_ai_file(file_path):
    try:
        # 严格过滤后缀
        if any(file_path.lower().endswith(ext) for ext in ['.crdownload', '.tmp', '.part', '.zip']):
            return False
        with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
            head = f.read(5000)
            if '"chunkedPrompt"' in head or '"runSettings"' in head:
                return True
    except:
        pass
    return False

def wait_for_file_stable(file_path, timeout=30):
    last_size = -1
    start_time = time.time()
    while time.time() - start_time < timeout:
        try:
            if not os.path.exists(file_path): return False
            current_size = os.path.getsize(file_path)
            # 文件大小稳定且大于 0 
            if current_size == last_size and current_size > 0:
                return True
            last_size = current_size
        except:
            pass
        time.sleep(1)
    return False

def clean_and_extract(input_path):
    try:
        with open(input_path, 'r', encoding='utf-8', errors='ignore') as f:
            raw = f.read()
        start, end = raw.find('{'), raw.rfind('}')
        if start == -1 or end == -1: return None
        data = json.loads(raw[start:end+1])
        chunks = data.get('chunkedPrompt', {}).get('chunks', []) or data.get('chunks', [])
        if not chunks: return None

        lines = [f"对话提取自: {os.path.basename(input_path)}", "="*60 + "\n"]
        for chunk in chunks:
            role = chunk.get('role', 'Unknown')
            text = ""
            if 'parts' in chunk and chunk['parts']:
                text = "".join([p['text'] for p in chunk['parts'] if 'text' in p])
            elif 'text' in chunk:
                text = chunk['text']
            if not text.strip(): continue
            name = "【用户】" if role == 'user' else "【AI 模型】"
            if 'thoughtSignature' in str(chunk): name = "【AI 思维链 + 回答】"
            lines.append(f"{name}:\n{text.strip()}\n" + "-"*40 + "\n")

        clean_name = os.path.basename(input_path).split('.')[0][:30]
        output_path = os.path.join(DESKTOP_PATH, f"{clean_name}_清洗版.txt")
        
        counter = 1
        while os.path.exists(output_path):
            output_path = os.path.join(DESKTOP_PATH, f"{clean_name}_清洗版_{counter}.txt")
            counter += 1
        
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write("\n".join(lines))
        return os.path.basename(output_path)
    except:
        return None

def main():
    log("哨兵 V8.0 (防重版) 已启动。")
    # 初始记录名单
    known_files = set(os.listdir(DOWNLOAD_PATH))

    while True:
        try:
            # 清理超过 30 秒的过时处理记录
            now = time.time()
            for fname in list(recent_processed_files.keys()):
                if now - recent_processed_files[fname] > 30:
                    del recent_processed_files[fname]

            current_files = set(os.listdir(DOWNLOAD_PATH))
            new_files = current_files - known_files

            for filename in new_files:
                file_path = os.path.join(DOWNLOAD_PATH, filename)
                
                # --- 防重逻辑 A：检查是否是临时文件 ---
                if not os.path.isfile(file_path): continue
                
                # --- 防重逻辑 B：检查 30 秒内是否处理过同名文件 ---
                if filename in recent_processed_files:
                    continue

                if is_google_ai_file(file_path):
                    # 标记正在处理
                    recent_processed_files[filename] = time.time()
                    
                    log(f"发现新文件: {filename}，正在验证稳定性...")
                    if wait_for_file_stable(file_path):
                        processed = clean_and_extract(file_path)
                        if processed:
                            log(f"✨ 处理成功: {processed}")
                            async_alert("Google AI 提取成功", f"文件已送到桌面：\n{processed}", 0x40)
                            if DELETE_SOURCE:
                                try:
                                    # 彻底删除前检查文件是否还在
                                    if os.path.exists(file_path): os.remove(file_path)
                                except: pass
                    else:
                        # 如果没处理成，从记录中移除，允许以后重试
                        if filename in recent_processed_files: del recent_processed_files[filename]

            # 更新已知名单
            known_files = current_files
            time.sleep(1)

        except KeyboardInterrupt:
            break
        except Exception as e:
            time.sleep(1)

if __name__ == "__main__":
    main()