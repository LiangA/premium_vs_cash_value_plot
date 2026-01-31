import json
from jinja2 import Environment, FileSystemLoader

# 1. 從 PDF 提取的結構化數據 (假設中分紅 5.5%)
# 資料來源：PDF 第 1-2 頁 [cite: 18, 27]
# 為了節省篇幅，這裡列出關鍵年份，ECharts 會自動連線
timeline_data = [
    {"age": 40, "cumulativePremium": 98490, "cashValue": 23100, "deathBenefit": 101000},
    {"age": 41, "cumulativePremium": 196980, "cashValue": 68600, "deathBenefit": 202000},
    {"age": 42, "cumulativePremium": 295470, "cashValue": 114900, "deathBenefit": 303000},
    {"age": 43, "cumulativePremium": 393960, "cashValue": 172900, "deathBenefit": 404000},
    {"age": 44, "cumulativePremium": 492450, "cashValue": 238200, "deathBenefit": 505000},
    {"age": 45, "cumulativePremium": 590940, "cashValue": 311000, "deathBenefit": 606000},
    {"age": 46, "cumulativePremium": 689430, "cashValue": 391554, "deathBenefit": 707500},
    {"age": 47, "cumulativePremium": 787920, "cashValue": 872624, "deathBenefit": 1798272}, # 繳費期滿 & 保本 & 身價跳升
    {"age": 48, "cumulativePremium": 787920, "cashValue": 903735, "deathBenefit": 1831628},
    {"age": 50, "cumulativePremium": 787920, "cashValue": 975004, "deathBenefit": 1912557},
    {"age": 55, "cumulativePremium": 787920, "cashValue": 1196317, "deathBenefit": 2167592},
    {"age": 60, "cumulativePremium": 787920, "cashValue": 1455054, "deathBenefit": 2439340},
    {"age": 65, "cumulativePremium": 787920, "cashValue": 1759189, "deathBenefit": 2735340}, # 退休
    {"age": 70, "cumulativePremium": 787920, "cashValue": 2110080, "deathBenefit": 3054734},
    {"age": 80, "cumulativePremium": 787920, "cashValue": 3024207, "deathBenefit": 3931078},
    {"age": 90, "cumulativePremium": 787920, "cashValue": 4353537, "deathBenefit": 5317178},
    {"age": 100, "cumulativePremium": 787920, "cashValue": 6295239, "deathBenefit": 7326252}, # 富過三代
    {"age": 109, "cumulativePremium": 787920, "cashValue": 9684541, "deathBenefit": 9806664},
]

# 2. 定義亮點數據 (用於生成左側卡片)
highlights = [
    {
        "title": "繳費期滿即保本",
        "value": "第 8 年",
        "description": "47歲時解約金 87.2萬 > 總繳 78.7萬，資金靈活運用。"
    },
    {
        "title": "身故槓桿倍數",
        "value": "9.3 倍",
        "description": "100歲時身故保額達 732萬美金，實現資產高倍數傳承。"
    },
    {
        "title": "退休資產增值",
        "value": "2.2 倍",
        "description": "65歲時解約金達 175萬美金，為總繳保費的 223%。"
    }
]

# 3. 準備給 Jinja2 的 Context
context = {
    "policy_title": "保誠人壽鑫發達外幣終身壽險",
    "client_name": "貴保戶",
    "min_age": 40,
    "payment_end_age": 47,
    "highlights": highlights,
    "timeline_data": timeline_data, # 這會被轉成 JSON 塞入 JS
    "phases": [
        {"name": "投入期", "start": 40, "end": 47},
        {"name": "財富增值期", "start": 48, "end": 109}
    ]
}

# 4. 執行渲染
def render_report():
    # 建立 Jinja2 環境，讀取當前目錄
    env = Environment(loader=FileSystemLoader('.'))
    template = env.get_template('template.html')
    
    # 產出 HTML
    html_output = template.render(context)
    
    # 寫入檔案
    with open('policy_report.html', 'w', encoding='utf-8') as f:
        f.write(html_output)
    
    print("✅ 成功生成 policy_report.html！請用瀏覽器打開查看。")

if __name__ == "__main__":
    render_report()
