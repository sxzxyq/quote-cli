# src/quote_cli/main.py

import random
import argparse # 导入 argparse
from .quotes import QUOTES

def get_random_quote():
    """返回一句随机的名言"""
    return random.choice(QUOTES)

def list_all_quotes():
    """打印所有名言"""
    for quote in QUOTES:
        print(f"- {quote}")

def main():
    """程序主入口，增加命令行参数处理"""
    parser = argparse.ArgumentParser(description="A simple CLI to get random quotes.")
    parser.add_argument(
        "--list",
        action="store_true", # 当出现 --list 参数时，这个值为 True
        help="List all available quotes."
    )
    args = parser.parse_args()

    if args.list:
        print("--- All Available Quotes ---")
        list_all_quotes()
    else:
        print("--- Your Quote of the Day ---")
        quote = get_random_quote()
        print(quote)
    
    print("-----------------------------")

if __name__ == "__main__":
    main()