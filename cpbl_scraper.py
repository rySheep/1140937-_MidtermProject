from selenium import webdriver
import pandas as pd
import time
import io
import os
import matplotlib.pyplot as plt

# 1. 基礎設定
pd.set_option('display.unicode.east_asian_width', True)
plt.rcParams['font.sans-serif'] = ['Microsoft JhengHei'] 
plt.rcParams['axes.unicode_minus'] = False 

def fetch_cpbl_data(url, target_cols=None, is_leader_mode=False):
    options = webdriver.ChromeOptions()
    options.add_argument('--headless')
    driver = webdriver.Chrome(options=options)
    
    print(f"正在抓取數據：{url}")
    driver.get(url)
    time.sleep(8) 
    
    html = driver.page_source
    driver.quit()
    
    try:
        tables = pd.read_html(io.StringIO(html))
        df = tables[0]
        if isinstance(df.columns, pd.MultiIndex):
            df.columns = df.columns.droplevel(0)
        
        if '排名/球員' in df.columns:
            df[['排名', '球員']] = df['排名/球員'].str.extract(r'(\d+)(.*)')
        
        if is_leader_mode:
            return df
        
        final_cols = ['排名', '球員'] + target_cols
        return df[final_cols].head(15)
    except Exception as e:
        print(f"🛑 抓取失敗：{e}")
        return None

def find_column(df, keywords):
    """ 在表格中尋找包含關鍵字的欄位名稱 """
    for col in df.columns:
        for key in keywords:
            if key in str(col): # 只要關鍵字在欄位名稱裡面就抓（例如「勝」在「勝」或「勝場」裡）
                return col
    return None

def generate_image(df, title, filename, honors=None):
    if df is None: return

    # 調整畫布尺寸與佈局 (figsize加高，並留出底部空間)
    fig, ax = plt.subplots(figsize=(12, 14)) 
    # 關鍵：調整邊距，top=0.95 將表格往上頂，bottom=0.3 留出底部 30% 空間
    plt.subplots_adjust(top=0.92, bottom=0.28)
    
    ax.axis('off')

    # 繪製主表格，loc='upper center' 確保表格在繪圖區頂部
    table = ax.table(cellText=df.values, colLabels=df.columns, cellLoc='center', loc='upper center')
    
    for j, col in enumerate(df.columns):
        cell = table.get_celld()[(0, j)]
        cell.set_facecolor('#1f3b7a') 
        cell.set_text_props(color='white', fontweight='bold') 
    
    table.auto_set_font_size(False)
    table.set_fontsize(11)
    table.scale(1.1, 2.3) # 稍微縮小一點行高，避免佔用過多空間

    plt.title(f" {title}\n(本戰報由 Chris Wu 製作)", 
              fontsize=22, fontweight='bold', pad=40)

    # --- 榮譽榜區塊調整 ---
    if honors:
        honor_header = "★ 聯盟目前個人獎項領先者 ★"
        items = [f"{k}: {v}" for k, v in honors.items()]
        line1 = "  |  ".join(items[:2])
        line2 = "  |  ".join(items[2:])
        final_text = f"{honor_header}\n\n{line1}\n{line2}"
        
        # y=0.02 表示位置放在剩餘空白區的中央
        ax.text(0.5, 0.02, final_text, transform=ax.transAxes, fontsize=16,
                ha='center', va='center', fontweight='bold', color='white',
                bbox=dict(boxstyle='round,pad=2.0', facecolor='#0E1D50', edgecolor='gold', linewidth=3))

    plt.savefig(filename, bbox_inches='tight', dpi=300)
    print(f"✅ 戰報生成成功：{filename}")

# ==================== 主程式區 ====================

u_b_adv = "https://www.rebas.tw/season/CPBL-2026-oB/leaderboard?stats=batter&section=advanced"
u_b_std = "https://www.rebas.tw/season/CPBL-2026-oB/leaderboard?stats=batter&section=standard"
u_p_adv = "https://www.rebas.tw/season/CPBL-2026-oB/leaderboard?stats=pitcher&section=advanced"
u_p_std = "https://www.rebas.tw/season/CPBL-2026-oB/leaderboard?stats=pitcher&section=standard"

print("--- 🚀 開始執行 CPBL 戰報生成 ---")

# 1. 打者
df_b_adv = fetch_cpbl_data(u_b_adv, ['AVG', 'OBP', 'SLG', 'OPS', 'OPS+'])
df_b_std = fetch_cpbl_data(u_b_std, is_leader_mode=True)
batter_honors = {}
if df_b_std is not None:
    # 關鍵字：安, 全, 打點, 盜
    b_map = {"安打王": ["安"], "全壘打王": ["全"], "打點王": ["打點"], "盜壘王": ["盜"]}
    for title, keys in b_map.items():
        col = find_column(df_b_std, keys)
        if col:
            top = df_b_std.sort_values(col, ascending=False).iloc[0]
            unit = "支" if "打點" not in title else "分"
            if "盜壘" in title: unit = "次"
            batter_honors[title] = f"{top['球員']} ({int(top[col])}{unit})"
    generate_image(df_b_adv, "CPBL中華職棒打者進階數據 Top 15", "CPBL_Batter_Report.png", batter_honors)

# 2. 投手
df_p_adv = fetch_cpbl_data(u_p_adv, ['ERA', 'ERA+', 'WHIP', 'K%', 'BB%'])
df_p_std = fetch_cpbl_data(u_p_std, is_leader_mode=True)
pitcher_honors = {}
if df_p_std is not None:
    # 關鍵字簡化：勝, 振, 中繼, 救援 (只要有這個字就抓)
    p_map = {"勝投王": ["勝"], "三振王": ["振"], "中繼王": ["中繼"], "救援王": ["救援"]}
    for title, keys in p_map.items():
        col = find_column(df_p_std, keys)
        if col:
            top = df_p_std.sort_values(col, ascending=False).iloc[0]
            unit = "勝" if "勝" in title else "次"
            pitcher_honors[title] = f"{top['球員']} ({int(top[col])}{unit})"
    generate_image(df_p_adv, "CPBL中華職棒投手進階數據 Top 15", "CPBL_Pitcher_Report.png", pitcher_honors)

print("\n--- ✨ 任務完成！ ---")
if os.path.exists("CPBL_Batter_Report.png"): os.startfile("CPBL_Batter_Report.png")
if os.path.exists("CPBL_Pitcher_Report.png"): os.startfile("CPBL_Pitcher_Report.png")