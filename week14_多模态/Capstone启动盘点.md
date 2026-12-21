# Capstone 启动盘点表

## 一、作品清单（W8-W13 可运行作品，至少4件）
1. **W8 学科智能问答助手 v1.0**（`week08_助手v1.0/assistant_v1.py`）：RAG检索 + 双引擎问答，可运行。
2. **W9 工具调用智能体**（`week09_工具调用/tool_agent.py`）：自主决定调用 get_time/calc/hsk_level 三个工具。
3. **W10 MCP 服务端与客户端**（`week10_MCP/hsk_mcp_server.py` + `hsk_client.py`）：标准化暴露 HSK 查询工具并成功调用。
4. **W11 多步备课智能体**（`week11_智能体/planner_agent.py`）：Plan-then-Execute 四步备课，带人工确认和防注入。
5. **W12 低代码智能体**（Dify/Coze 平台）：三段式作文批改 + 情绪标签。
6. **W13 成语接龙小游戏**（`week13_小游戏/subject_game.html`）：可玩，含情绪标签表情驱动。

## 二、v2.0 范围（下周演示什么）
将 W8 的学科问答、W9 的工具调用、W12 的三段式反馈能力，整合进一个基于 Streamlit 的统一 Web 演示界面；同时嵌入 W13 小游戏的情绪标签与简单交互。核心展示：输入问题 → 检索资料 → 调用工具 → 三段式输出 + 情绪标签。

## 三、上线方式
采用 **Streamlit 本地运行**（`streamlit run app.py`），通过本机 localhost 演示；如有需要可使用局域网/隧道分享链接。选择本地方式是因为数据安全可控、部署最快，符合课程对隐私的要求。

## 四、README 三节草稿
- **安装**：`pip install -r requirements.txt`，配置 `.env` 密钥。
- **启动**：在项目根目录运行 `streamlit run app.py`。
- **已知限制**：本地 Ollama 在部分 Windows 显卡驱动下存在 CUDA 冲突，可改用云端 API（设置 prefer="api"）；低配设备建议使用云端链路。
