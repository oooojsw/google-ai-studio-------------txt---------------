Google AI Studio 对话全自动同步工具 (One-Click Export to Desktop)
![alt text](https://img.shields.io/badge/python-3.8+-blue.svg)

![alt text](https://img.shields.io/badge/license-MIT-green.svg)

本工具是一套专为 Google AI Studio 深度用户打造的自动化方案。它打破了浏览器沙箱限制，实现了从网页端到本地桌面的全自动对话导出与清洗。

🌟 核心特性
一键全自动：在 AI Studio 网页点击同步，文件自动经过 Google Drive 落地到本地桌面，全程无需手动干预。

智能清洗：自动剔除 JSON 冗余、Thinking Signature 等杂质，仅保留纯净的对话文本。

思维链支持：完美支持最新 Gemini 模型的“思维链（Thought Process）”提取。

零感后台监控：Python 哨兵脚本以静默模式运行，发现下载任务即刻处理。

Windows 深度集成：提供右键菜单快捷工具，支持对历史导出文件的手动批量提取。

即时反馈：处理完成后自动发送 Windows 系统弹窗通知。

📂 文件夹结构说明
文件名	类型	说明
油猴脚本.txt	浏览器插件	核心网页自动化代码，负责按钮创建、Drive 跳转及自动点击。
监控.pyw	后台哨兵	全自动核心。监控下载文件夹，执行清洗并发送至桌面。
convert_tool.py	手动工具	供右键菜单调用的核心逻辑脚本。
安装右键菜单.bat	批处理	一键将工具集成至 Windows 鼠标右键菜单。
卸载.bat	批处理	一键清理注册表中的右键菜单项。

🛠️ 安装指南
1. 环境准备
确保电脑已安装 Python 3.x。

重要： 安装时务必勾选 "Add Python to PATH"。

2. 网页端配置 (Tampermonkey)
在浏览器安装 Tampermonkey 插件。

点击“添加新脚本”，将 油猴脚本.txt 中的内容完整粘贴并保存。

3. 本地端配置 (哨兵启动)
将本项目文件夹存放在一个固定位置（如 D:\Tools\AI_Studio_Export）。

双击运行 监控.pyw。它会以静默模式启动（无黑框），即刻开始工作。

开机自启（建议）：

右键点击 监控.pyw 选择“创建快捷方式”。

按下 Win+R 输入 shell:startup。

将快捷方式拖入该文件夹。

4. 右键菜单集成 (可选)
右键点击 安装右键菜单.bat，选择 “以管理员身份运行”。

现在，你可以对着任何文件点击右键，选择 Extract Google AI Chat 进行手动提取。

🖱️ 使用流程
触发：在 Google AI Studio 聊天页面，点击右下角绿色的 “⚡ 自动同步到桌面”。

流转：脚本自动打开 Google Drive 搜索页，锁定目标文件并模拟人工点击下载。

落地：浏览器完成下载。

转化：后台“哨兵”捕获新文件，瞬间转化并在桌面弹出 “提取成功” 提示。

清理：系统会自动删除下载文件夹中臃肿的源文件，保持环境整洁。

⚠️ 注意事项
浏览器拦截：第一次使用点击按钮时，请允许 AI Studio 的弹出窗口。

文件名一致性：本工具依赖对话标题进行搜索，请确保 AI Studio 的对话标题已生成（通常对话两句后会自动生成）。

路径固定：执行完“安装右键菜单”后，请勿移动文件夹位置；如需移动，请在新位置重新运行一次安装脚本。

🛡️ 许可证
本项目采用 MIT License 开源许可证。
