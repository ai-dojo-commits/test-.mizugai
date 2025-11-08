#!/usr/bin/env python3
"""
サイコロでランダムに数字を出すプログラム
"""
import random


def roll_dice():
    """1から6のランダムな数字を返す"""
    return random.randint(1, 6)


def main():
    """サイコロを振って結果を表示"""
    result = roll_dice()
    print(f"🎲 サイコロの結果: {result}")


if __name__ == "__main__":
    main()
