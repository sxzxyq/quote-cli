# src/quote_cli/main.py

import random
from .quotes import QUOTES  # 使用相对导入，从同一包内的 quotes 模块导入

def get_random_quote():
    """返回一句随机的名言"""
    return random.choice(QUOTES)

def main():
    """程序主入口"""
    print("--- Your Quote of the Day ---")
    quote = get_random_quote()
    print(quote)
    print("-----------------------------")

if __name__ == "__main__":
    main()