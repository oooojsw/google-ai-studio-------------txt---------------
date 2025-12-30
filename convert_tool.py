import json
import os
import sys
import ctypes

# --- 配置区域 ---
OUTPUT_SUFFIX = "_对话提取.txt"
# ----------------

def msgbox(title, text, style):
    """
    调用 Windows 弹窗
    style: 0=纯OK按钮, 64=信息图标, 16=错误图标
    """
    ctypes.windll.user32.MessageBoxW(0, text, title, style)

def is_google_ai_file(content):
    head = content[:5000]
    if '"chunkedPrompt"' in head or '"runSettings"' in head:
        return True
    return False

def extract_content_from_file(file_path):
    try:
        with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
            raw_content = f.read()

        if not is_google_ai_file(raw_content):
            return False, "文件内容不符合 Google AI Studio 格式"

        start_index = raw_content.find('{')
        end_index = raw_content.rfind('}')
        
        if start_index == -1 or end_index == -1:
            return False, "未找到有效 JSON 数据"

        json_str = raw_content[start_index : end_index+1]
        try:
            data = json.loads(json_str)
        except json.JSONDecodeError:
            return False, "JSON 解析失败"

        chunks = []
        if 'chunkedPrompt' in data and 'chunks' in data['chunkedPrompt']:
             chunks = data['chunkedPrompt']['chunks']
        elif 'chunks' in data:
             chunks = data['chunks']
        
        if not chunks:
            return False, "未找到对话数据"

        output_lines = []
        output_lines.append(f"源文件名: {os.path.basename(file_path)}")
        output_lines.append("=" * 50 + "\n")

        for chunk in chunks:
            role = chunk.get('role', 'unknown')
            text = ""
            if 'parts' in chunk and chunk['parts']:
                part_texts = []
                for part in chunk['parts']:
                    if 'text' in part and part['text']:
                        part_texts.append(part['text'])
                text = "".join(part_texts)
            elif 'text' in chunk:
                text = chunk['text']

            if not text or not text.strip(): continue

            role_name = role
            if role == 'user': role_name = "【用户】"
            if role == 'model': role_name = "【AI 模型】"

            output_lines.append(f"{role_name}:")
            output_lines.append(text.strip())
            output_lines.append("-" * 30 + "\n")

        return True, "\n".join(output_lines)

    except Exception as e:
        return False, f"异常: {str(e)}"

def main():
    if len(sys.argv) < 2:
        # 如果用户直接双击脚本，还是弹窗提示一下
        msgbox("提示", "请通过右键菜单使用此工具。", 64)
        return

    file_path = sys.argv[1]

    if not os.path.isfile(file_path):
        msgbox("错误", "路径无效", 16)
        return

    success, result = extract_content_from_file(file_path)

    if success:
        output_filename = os.path.basename(file_path) + OUTPUT_SUFFIX
        output_path = os.path.join(os.path.dirname(file_path), output_filename)
        
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(result)
        
        # 成功后弹窗提示 (如果你连成功弹窗都不想要，可以把下面这行注释掉)
        msgbox("处理成功", f"已生成文件：\n{output_filename}", 64)
    else:
        # 失败了一定要弹窗，不然不知道为什么没反应
        msgbox("处理失败", f"原因: {result}", 16)

if __name__ == '__main__':
    main()