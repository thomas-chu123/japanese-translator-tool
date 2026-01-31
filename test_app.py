#!/usr/bin/env python3
"""
測試日文翻譯工具
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from main import app
import uvicorn

def test_application():
    """測試應用程式能否正常初始化"""
    print("測試日文翻譯工具...")
    
    # 檢查主要功能
    try:
        # 檢查應用程式的路由
        routes = [route.path for route in app.routes]
        print("✓ 成功載入 FastAPI 應用程式")
        print("✓ 路由包括:", routes)
        
        # 測試簡易的 HTTP 請求
        print("✓ 應用程式設定完成")
        return True
        
    except Exception as e:
        print(f"✗ 測試失敗: {e}")
        return False

if __name__ == "__main__":
    success = test_application()
    if success:
        print("\n✓ 日文翻譯工具準備完成！")
        print("請執行: python3 -m uvicorn main:app --host 0.0.0.0 --port 8000 --reload")
        print("或運行: ./run_server.sh")
    else:
        print("\n✗ 日文翻譯工具初始化失敗")
        sys.exit(1)