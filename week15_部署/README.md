# HSK 智能教学助手 v2.0

## 安装
- 进入 `week15_部署` 目录
- 执行 `pip install streamlit python-dotenv`
- 本地使用需安装 Ollama 并拉取模型 `qwen2.5:0.5b` 与 `nomic-embed-text`
- 云端使用需在 `.env` 中配置 API Key

## 启动
- `cd week15_部署`
- `streamlit run app.py`
- 浏览器打开 `http://localhost:8501`
- 端口被占可加 `--server.port 8502`

## 已知限制
- 本地 Ollama 在部分 Windows 显卡下存在 CUDA 驱动冲突，可设 `OLLAMA_NO_CUDA=1` 强制 CPU 运行。
- 本地 0.5B 模型生成能力有限，需要完整教案或批改质量时建议切换云端 API。
- 测试素材均为自编/脱敏，真实学生数据不得直接上传第三方 API。
