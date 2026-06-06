# aipm-automation

AIPM 知识库的自动化脚本集。当前包含 RSS 抓取管道：读取信息源 → 飞书去重 → DeepSeek 摘要 → 写入飞书多维表格。

## 脚本

| 脚本 | 用途 |
|------|------|
| `scripts/rss_fetch.py` | 主 ETL：RSS → 飞书去重 → DeepSeek 摘要 → Inbox |
| `scripts/test_lark_write.py` | 飞书多维表格写入测试（不涉及 RSS/LLM） |

## 安装

```bash
git clone https://github.com/M3RCUR2Y/aipm-automation.git
cd aipm-automation
pip install -r scripts/requirements.txt
```

## 环境变量

脚本从环境变量读取配置，不在代码中硬编码凭据：

| 变量 | 必填 | 说明 |
|------|------|------|
| `LARK_APP_ID` | ✓ | 飞书应用 App ID |
| `LARK_APP_SECRET` | ✓ | 飞书应用 App Secret |
| `LARK_BASE_TOKEN` | ✓ | 飞书多维表格 Base Token |
| `LARK_INBOX_TABLE` | ✓ | Inbox 表 ID |
| `DEEPSEEK_API_KEY` | ✓ | DeepSeek API Key |
| `CONFIG_DIR` | | 配置文件目录（`urls.txt`、`mapping.json`）所在路径 |

### CONFIG_DIR

脚本需要读取 `config/urls.txt`（RSS 源列表）和 `config/mapping.json`（飞书字段映射）。这些配置文件由 **AIPM 主仓库** 提供。

- **未设置**：默认查找脚本所在仓库的 `../config/` 目录
- **设置为路径**：使用指定路径

**CI 用法：**
```bash
# 从 AIPM 仓库根目录运行
CONFIG_DIR=./config python _automation/scripts/rss_fetch.py
```

**本地开发：**
```bash
# 假设 AIPM 和 aipm-automation 在同一父目录
CONFIG_DIR=../AIPM/config python scripts/rss_fetch.py
```

## 配合 AIPM 仓库使用

本仓库由 [AIPM](https://github.com/M3RCUR2Y/my-ai-agent-skills) 的 GitHub Actions workflow 在运行时自动克隆。配置（RSS 源、表结构）保留在 AIPM 仓库的 `config/` 目录中。

## 依赖

- `feedparser` — RSS/Atom 解析
- `openai` — DeepSeek API 调用（兼容 OpenAI SDK）
- `requests` — 飞书 REST API

## License

MIT
