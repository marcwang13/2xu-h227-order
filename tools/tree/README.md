# 系列樹狀圖
頁首「季節商品資訊」旁的「系列樹狀圖」按鈕開 `tree/`（網頁版＋PDF）。
- 大類／產品線篩選、系列卡預設展開列出所有款（款式圖、色數、台灣建議售價）、角色標籤（艾盟仕內部判斷）。
- 有去年銷售資料的品牌：大類上方放 2025/12–2026/11 品類銷售佔比（只放百分比與資料區間），產品線再拆佔比；資料來自 emers-whl-system 的直營（internal/data/direct_chain_sales.json）與經銷（dealer/data/chain_*_sales.json）。
重產：`python3 gen.py cfg/x2u.py`（設定檔與 sales.py 的路徑改成本機），再把 `out/2xu-h227/` 複製成 repo 的 `tree/`。
