#!/usr/bin/env python3
"""
日文翻譯工具 - 提供日文、讀音和羅馬拼音
使用 FastAPI 建立網頁界面
"""

import re
from fastapi import FastAPI, Form, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
import jaconv
import mojimoji

app = FastAPI(title="日文翻譯工具", description="輸入日文文字，顯示日文、讀音和羅馬拼音")
templates = Jinja2Templates(directory="templates")

# 將平假名轉換為片假名的正則表達式
KATAKANA_PATTERN = re.compile(r'[あ-ん]+')

def convert_to_romaji(text):
    """將日文轉換為羅馬拼音"""
    # 先將平假名轉為片假名
    katakana_text = jaconv.hira2kata(text)
    
    # 簡單的轉換邏輯（基於常見模式）
    # 注意：這個只是基本轉換，真實的ROMAJI轉換需要更複雜的函式庫
    romaji_map = {
        # 母音
        'あ': 'a', 'い': 'i', 'う': 'u', 'え': 'e', 'お': 'o',
        'ア': 'a', 'イ': 'i', 'ウ': 'u', 'エ': 'e', 'オ': 'o',
        # 基本音節
        'か': 'ka', 'き': 'ki', 'く': 'ku', 'け': 'ke', 'こ': 'ko',
        'カ': 'ka', 'キ': 'ki', 'ク': 'ku', 'ケ': 'ke', 'コ': 'ko',
        'さ': 'sa', 'し': 'shi', 'す': 'su', 'せ': 'se', 'そ': 'so',
        'サ': 'sa', 'シ': 'shi', 'ス': 'su', 'セ': 'se', 'ソ': 'so',
        'た': 'ta', 'ち': 'chi', 'つ': 'tsu', 'て': 'te', 'と': 'to',
        'タ': 'ta', 'チ': 'chi', 'ツ': 'tsu', 'テ': 'te', 'ト': 'to',
        'な': 'na', 'に': 'ni', 'ぬ': 'nu', 'ね': 'ne', 'の': 'no',
        'ナ': 'na', 'ニ': 'ni', 'ヌ': 'nu', 'ネ': 'ne', 'ノ': 'no',
        'は': 'ha', 'ひ': 'hi', 'ふ': 'fu', 'へ': 'he', 'ほ': 'ho',
        'ハ': 'ha', 'ヒ': 'hi', 'フ': 'fu', 'ヘ': 'he', 'ホ': 'ho',
        'ま': 'ma', 'み': 'mi', 'む': 'mu', 'め': 'me', 'も': 'mo',
        'マ': 'ma', 'ミ': 'mi', 'ム': 'mu', 'メ': 'me', 'モ': 'mo',
        'や': 'ya', 'ゆ': 'yu', 'よ': 'yo',
        'ヤ': 'ya', 'ユ': 'yu', 'ヨ': 'yo',
        'ら': 'ra', 'り': 'ri', 'る': 'ru', 'れ': 're', 'ろ': 'ro',
        'ラ': 'ra', 'リ': 'ri', 'ル': 'ru', 'レ': 're', 'ロ': 'ro',
        'わ': 'wa', 'を': 'wo', 'ん': 'n',
        'ワ': 'wa', 'ヲ': 'wo', 'ン': 'n',
        # 特殊音節
        'きゃ': 'kya', 'きゅ': 'kyu', 'きょ': 'kyo',
        'しゃ': 'sha', 'しゅ': 'shu', 'しょ': 'sho',
        'ちゃ': 'cha', 'ちゅ': 'chu', 'ちょ': 'cho',
        'にゃ': 'nya', 'にゅ': 'nyu', 'にょ': 'nyo',
        'ひゃ': 'hya', 'ひゅ': 'hyu', 'ひょ': 'hyo',
        'みゃ': 'mya', 'みゅ': 'myu', 'みょ': 'myo',
        'りゃ': 'rya', 'りゅ': 'ryu', 'りょ': 'ryo',
        'ぎゃ': 'gya', 'ぎゅ': 'gyu', 'ぎょ': 'gyo',
        'じゃ': 'ja', 'じゅ': 'ju', 'じょ': 'jo',
        'びゃ': 'bya', 'びゅ': 'byu', 'びょ': 'byo',
        'ぴゃ': 'pya', 'ぴゅ': 'pyu', 'ぴょ': 'pyo',
        # 促音
        'っ': 'tsu', 'ッ': 'tsu',
        # 長音
        'ー': '-'
    }
    
    # 先處理特定的組合
    result = text
    for kana, romaji in romaji_map.items():
        result = result.replace(kana, romaji)
    
    # 特殊處理：促音
    result = result.replace('っ', 'tsu')
    result = result.replace('ッ', 'tsu')
    
    # 長音處理
    result = result.replace('ー', '-')
    
    return result

@app.get("/", response_class=HTMLResponse)
async def read_root(request: Request):
    """主頁面"""
    return templates.TemplateResponse("index.html", {"request": request})

@app.post("/translate", response_class=HTMLResponse)
async def translate_text(text: str = Form(...)):
    """翻譯日文文字"""
    
    # 將文本轉為片假名（作為讀音）
    reading = jaconv.hira2kata(text)
    
    # 轉換為羅馬拼音
    romaji = convert_to_romaji(text)
    
    # 分割成字符以便於觀察
    characters = list(text)
    
    # 提供字符的對應關係
    char_info = []
    for char in characters:
        # 這部分主要是展示如何對應每個字符
        original_char = char
        char_reading = jaconv.hira2kata(char)
        char_romaji = convert_to_romaji(char)
        char_info.append({
            'original': original_char,
            'reading': char_reading,
            'romaji': char_romaji
        })
    
    return templates.TemplateResponse("result.html", {
        "request": request,
        "text": text,
        "reading": reading,
        "romaji": romaji,
        "chars": char_info
    })

# 錯誤處理
@app.exception_handler(404)
async def not_found_handler(request: Request, exc):
    return templates.TemplateResponse("404.html", {"request": request}, status_code=404)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)