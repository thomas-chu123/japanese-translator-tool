#!/bin/bash
# 日文翻譯工具啟動腳本

# 進入專案目錄
cd /home/skynet/japanese_translator

# 啟動服務
echo "正在啟動日文翻譯工具伺服器..."
echo "請在瀏覽器中開啟 http://localhost:8000"

# 使用 uvicorn 執行 FastAPI 應用
python3 -m uvicorn main:app --host 0.0.0.0 --port 8000 --reload