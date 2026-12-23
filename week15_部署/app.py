import os
import sys
import csv
import streamlit as st

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import weekpath
weekpath.load_env()

from llm import LLM
from rag_qa import retrieve

st.set_page_config(page_title="HSK 智能教学助手 v2.0", layout="wide")

st.markdown("""
<style>
    .stApp { background-color: #f1f8f4; color: #1e3a2f; }
    h1, h2, h3 { color: #2e7d32 !important; }
    div[data-testid="stVerticalBlock"] > div {
        background-color: #ffffff; border-radius: 12px; padding: 12px;
        box-shadow: 0 2px 8px rgba(46, 125, 50, 0.08);
    }
    div.stButton > button {
        background-color: #4caf50; color: white; border-radius: 8px;
        border: none; font-weight: bold;
    }
    div.stButton > button:hover { background-color: #388e3c; color: white; }
    input, textarea { border-radius: 8px !important; }
    button[data-baseweb="tab"] { color: #2e7d32; font-weight: bold; }
</style>
""", unsafe_allow_html=True)

st.title("🌿 HSK 智能教学助手 v2.0")
st.caption("整合能力：RAG 检索 + 多步备课 + HSK 工具调用 + 三段式作文批改")

with st.sidebar:
    st.header("⚙️ 设置")
    prefer = st.radio("引擎选择", ["local", "api"], index=0)
    use_rag = st.checkbox("启用 RAG 检索", value=True)
    st.markdown("---")
    st.info("本地 Ollama 崩溃时请切换 api；或设 OLLAMA_NO_CUDA=1 强制 CPU")

def hsk_level(word):
    vocab = weekpath.data_path("生词表.csv")
    with open(vocab, encoding="utf-8") as f:
        for row in csv.DictReader(f):
            if row["词汇"].strip() == str(word).strip():
                return f"{word} -> {row['HSK等级']} 级"
    return f"未找到 {word}"

tab1, tab2, tab3, tab4 = st.tabs(["📚 备课方案", "🔍 HSK查词", "✍️ 作文批改", "ℹ️ 使用说明"])

# 1. 备课方案（改进版提示词）
with tab1:
    st.subheader("输入课文名生成完整备课方案")
    lesson = st.text_input("课文名 / 主题", "愚公移山", key="lesson_input")
    if st.button("生成备课方案", key="gen_plan"):
        with st.spinner("正在检索资料并生成完整教案..."):
            try:
                llm = LLM()
                ctx = retrieve(lesson) if use_rag else "未启用检索"
                prompt = (
                    f"资料：{ctx}\n\n"
                    f"你是国际中文教学专家，请为《{lesson}》写一份可直接上课的完整备课方案，包含：\n"
                    "1. 教学目标（知识/能力/情感三个维度）\n"
                    "2. 教学重难点（各一句话）\n"
                    "3. 教学过程（导入-讲解-操练-总结，每步标注时长，如5分钟）\n"
                    "4. 配3道课堂练习（含答案）\n"
                    "5. 布置作业\n\n"
                    "要求：使用 HSK 3-4 级词汇，语言清晰简洁，直接输出教案，不要复述我的指令。\n"
                    "最后标注：【需教师复核】"
                )
                ans = llm.ask(prompt, prefer=prefer)
                st.success("✅ 生成完成")
                st.write(ans)
                st.warning("⚠️ 【需教师复核】以上方案由 AI 生成，请教师审核。")
            except Exception as e:
                st.error(f"运行失败：{e}")

# 2. HSK 查词
with tab2:
    st.subheader("HSK 生词等级查询")
    word = st.text_input("输入要查询的词语", "把", key="word_input")
    if st.button("查询 HSK 等级", key="query_hsk"):
        result = hsk_level(word)
        st.info(f"🔍 {result}")

# 3. 作文批改
with tab3:
    st.subheader("留学生作文三段式批改")
    essay = st.text_area(
        "粘贴学生作文",
        "昨天下午，我和我的同屋一起去公园玩儿。我们看到了很多漂亮的花，有的花是红色的，有的是黄色的，真好看。然后，我们去一家饭馆吃饭，我点了一个麻婆豆腐和一碗米饭。但是，那个菜太辣了，我吃不完。我的同屋笑我，说我是一个不能吃辣的人。吃完饭，我们散步回学校。虽然昨天天气有点儿冷，但是我们都很开心。下次我希望再去这个公园，因为那里的风景很优美。",
        height=150,
        key="essay_input"
    )
    if st.button("开始批改", key="grade_essay"):
        with st.spinner("正在按三段式批改..."):
            try:
                llm = LLM()
                prompt = (
                    "你是国际中文教学助手。请按以下三段式批改这篇留学生作文：\n"
                    "1. 【优点】列出2-3个优点，并引用原文说明；\n"
                    "2. 【问题】列出2-3个语法/词汇/篇章问题，并引用原文说明；\n"
                    "3. 【修改建议】给出具体修改后的句子或升格建议；\n"
                    "4. 每段至少给出一个例句作为支撑；\n"
                    "5. 所有涉及评分或等级判断的结论，必须标注【需教师复核】；\n"
                    "6. 最后一行输出：情绪：鼓励/讲解/纠错（三选一）。\n\n"
                    f"作文：\n{essay}"
                )
                ans = llm.ask(prompt, prefer=prefer)
                st.success("✅ 批改完成")
                st.write(ans)
                st.warning("⚠️ 【需教师复核】以上评语由 AI 生成，请教师审核后使用。")
            except Exception as e:
                st.error(f"批改失败：{e}")

# 4. 说明
with tab4:
    st.markdown("""
    ### 使用说明
    - **📚 备课方案**：输入课文名，调用 W11 多步规划 + RAG 检索生成完整教案。
    - **🔍 HSK 查词**：内置工具，读取 `data/生词表.csv`，不依赖大模型。
    - **✍️ 作文批改**：W12 三段式（优点/问题/修改建议）+ 【需教师复核】+ 情绪标签。
    - **⚙️ 引擎选择**：`local` 本地 Ollama（需开启），`api` 走云端（需配置密钥）。
    - **⚠️ 已知限制**：本地显卡冲突可设 `OLLAMA_NO_CUDA=1` 强制 CPU。
    """)