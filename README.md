# Content Intelligence

基于 [LangGraph](https://github.com/langchain-ai/langgraph) 的多平台内容生成代理。将输入文本转换为小红书、抖音、快手、微信公众号等平台优化内容，并通过 Tavily 调研增强质量，保持品牌一致性。

配套 Web 前端（`index.html`）按 Figma 设计实现：创作表单、加载进度、多平台结果卡片。


## 工作流

```mermaid
flowchart LR
    A[输入文本] --> B[摘要]
    B --> C[调研]
    C --> D[意图匹配]
    D --> E1[Instagram]
    D --> E2[Twitter]
    D --> E3[LinkedIn]
    D --> E4[Blog]
    E1 --> F[合并输出]
    E2 --> F
    E3 --> F
    E4 --> F
```

## 环境要求

- Python 3.10+
- [火山引擎 Ark](https://www.volcengine.com/product/ark) API 密钥（DeepSeek-V3.2）
- [Tavily API](https://tavily.com/) 密钥（研究节点）

## 快速开始

### 1. 安装依赖

```bash
cd contentintelligence
python -m venv .venv

# Windows
.venv\Scripts\activate

# macOS / Linux
# source .venv/bin/activate

pip install -r requirements.txt
```

### 2. 配置密钥

```bash
copy .env.example .env
```

编辑 `.env`，填入 `LLM_API_KEY` 和 `TAVILY_API_KEY`。默认使用 DeepSeek-V3.2（`deepseek-v3-2-251201`）。

### 3. 运行

```bash
# 使用内置示例（Twitter + Blog）
python main.py --demo

# 指定平台
python main.py --demo --platforms Twitter,Linkedin

# 自定义文本
python main.py --text "你的产品发布说明..." --platforms Twitter,Blog

# 从文件读取并保存结果
python main.py --file input.txt --platforms Linkedin,Blog -o output.md

# 中文平台示例
python main.py --text "新品智能家居中枢发布" --platforms Xiaohongshu,Douyin,WeChat
```

### 4. Web 界面

```bash
# 安装依赖后，在项目根目录启动 API + 前端
pip install -r requirements.txt
python serve.py
```

浏览器打开 [http://127.0.0.1:8000](http://127.0.0.1:8000)：

1. 输入创作 brief，选择目标平台（小红书 / 抖音 / 快手 / 微信公众号）
2. 点击 **Generate content**，等待 LangGraph 流水线完成
3. 在 2×2 结果网格中查看并复制各平台文案

预览固定 UI 状态（不调用 API）：`?screen=loading` 或 `?screen=results`
```

## 自定义品牌信息

编辑 `src/content_intelligence/config.py` 中的 `DEFAULT_USER_DETAILS`（行业、受众、语气、禁用词等），研究节点会据此生成调研问题。

## 项目结构

```
contentintelligence/
├── main.py                 # CLI 入口
├── index.html              # Web 前端（Figma 设计）
├── requirements.txt
├── .env.example
├── ContentIntelligence.ipynb  # 原始教程笔记本
└── src/content_intelligence/
    ├── server.py           # FastAPI（/api/generate + 静态页）
    ├── config.py           # 环境与品牌配置
    ├── state.py            # LangGraph 状态定义
    ├── prompts.py          # 各节点提示词
    ├── nodes.py            # 图节点实现
    └── graph.py            # 图构建与运行
```

## 注意事项

- 每次运行会调用大模型（默认 DeepSeek-V3.2）与 Tavily，产生 API 费用。
- 仅生成文本内容；不包含自动发帖或图片生成。
- 未选中的平台节点会跳过，不写入最终输出。

## 许可证

教程代码遵循原仓库许可；使用前请查阅 [GenAI_Agents](https://github.com/NirDiamant/GenAI_Agents) 仓库说明。
