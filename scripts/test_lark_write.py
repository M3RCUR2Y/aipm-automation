"""测试飞书写入功能（不涉及 RSS 抓取）"""

import os
import sys
from datetime import datetime, timezone
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent))

import requests

# 飞书配置
LARK_APP_ID = os.environ.get("LARK_APP_ID")
LARK_APP_SECRET = os.environ.get("LARK_APP_SECRET")
LARK_BASE_TOKEN = os.environ.get("LARK_BASE_TOKEN", "")
LARK_INBOX_TABLE = os.environ.get("LARK_INBOX_TABLE", "")
LARK_API_BASE = "https://open.feishu.cn/open-apis"

# 字段映射
FIELD_MAP = {
    "title": "标题",
    "source": "来源",
    "url": "URL",
    "date": "日期",
    "tags": "标签",
    "status": "状态",
    "content": "内容摘要",
}


def get_lark_access_token():
    """获取飞书 bot access_token"""
    if not LARK_APP_ID or not LARK_APP_SECRET:
        print("错误: 未配置 LARK_APP_ID 或 LARK_APP_SECRET")
        return None

    url = f"{LARK_API_BASE}/auth/v3/tenant_access_token/internal"
    data = {"app_id": LARK_APP_ID, "app_secret": LARK_APP_SECRET}

    resp = requests.post(url, json=data, timeout=10)
    result = resp.json()
    if result.get("code") == 0:
        print(f"✓ 获取 token 成功")
        return result.get("tenant_access_token")
    else:
        print(f"✗ 获取 token 失败: {result.get('msg')}")
        return None


def test_write():
    """测试写入飞书"""
    token = get_lark_access_token()
    if not token:
        return

    # 测试数据 - 使用毫秒时间戳
    test_data = {
        FIELD_MAP["title"]: "测试写入 - 飞书API验证",
        FIELD_MAP["source"]: "测试脚本",
        FIELD_MAP["url"]: "https://test.com/" + str(int(datetime.now().timestamp())),
        FIELD_MAP["date"]: int(datetime.now(timezone.utc).timestamp() * 1000),
        FIELD_MAP["tags"]: "测试",
        FIELD_MAP["status"]: "未读",
        FIELD_MAP["content"]: "这是测试内容，用于验证飞书 API 写入功能是否正常。",
    }

    print(f"\n写入数据: {test_data}")

    url = f"{LARK_API_BASE}/bitable/v1/apps/{LARK_BASE_TOKEN}/tables/{LARK_INBOX_TABLE}/records"
    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json",
    }

    resp = requests.post(url, headers=headers, json={"fields": test_data}, timeout=30)
    result = resp.json()

    print(f"\n响应: {result}")

    if result.get("code") == 0:
        record_id = result.get("record", {}).get("record_id")
        print(f"\n✓ 写入成功! record_id: {record_id}")
        print(f"查看记录: https://vcnzu3yoxpxn.feishu.cn/base/FoRNbilijaVQy8sPWkEcHT5Ln7f")
        return record_id
    else:
        print(f"\n✗ 写入失败: {result.get('msg')}")
        return None


if __name__ == "__main__":
    print("=" * 50)
    print("飞书写入功能测试")
    print("=" * 50)
    test_write()
