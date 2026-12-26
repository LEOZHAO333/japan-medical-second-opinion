# Hub / navigation page builders

Run from the repository root:

- `python3 scripts/hubs/build_hub.py` — 日本特色药 /medicines/japan-specific/ (+ zh-Hant, EN)
- `python3 scripts/hubs/build_peds_hub.py` — 日本儿童常用药 /medicines/japan-pediatric/ (+ zh-Hant, EN)
- `python3 scripts/hubs/build_global.py` — 全球华人健康导航 /global/ (4 regions × zh-CN/zh-Hant/EN)
- `python3 scripts/hubs/build_chronic.py` — 慢病问题导航 /chronic/ and 药品名称对照表 /medicines/drug-names/ (+ zh-Hant); also writes keyword TSVs to `$REVIEW_HUB/docs/keyword-map/` (default: ../japanmed-ai-review-hub)

Data lives in `chronic_data.py` (GROUPS = user questions → pages, QUEUE = article queue) and `global_data.py`.
After adding a new guide/medicine page, add its question to GROUPS and its drug to the drug index sources, then rebuild.
