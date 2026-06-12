# -*- coding: utf-8 -*-
"""
蓝发猫耳休闲装猫娘 ASCII 艺术展示程序
直接在CMD中运行: python anime_catgirl.py
"""

import sys
import os
import time

def clear_screen():
    """清屏"""
    os.system('cls' if os.name == 'nt' else 'clear')

def print_slow(text, delay=0.03):
    """逐字打印效果"""
    for char in text:
        print(char, end='', flush=True)
        time.sleep(delay)
    print()

def catgirl_art():
    """蓝发猫耳休闲装猫娘ASCII艺术"""
    return r"""
                    /\_/\
                   ( o.o )
                    > ^ <
           ┌─────────────────────┐
           │    ∧＿∧  ╭────╮     │
           │   (｡•ω•｡) │蓝蓝│    │
           │   /   づ∞  ╰────╯    │
           │  ╱  ╱    ╲          │
           │ (  (    ╱ ╲         │
           │  ╲__,───'───，       │
           │    ╱    ╱    ＼     │
           │   （__／╱     ╲___）  │
           │    ╲────────────╲   │
           │    │   ~ω~  │   │
           │    ╰────┬┬────╯   │
           │       ╱ ╲         │
           │      ╱   ╲        │
           │     猫耳萝莉       │
           └─────────────────────┘

        ╭──────────────────────────────────╮
        │     ～ 休闲时光猫娘 ～            │
        │   蓝色长发 × 猫耳 × 轻松笑容      │
        ╰──────────────────────────────────╯
"""

def info_panel():
    """信息面板"""
    info = """
    ╔══════════════════════════════════════╗
    ║     ♡ 角色信息 ♡                     ║
    ╠══════════════════════════════════════╣
    ║  名称: 蓝蓝 (Lanlan)                 ║
    ║  发色: 蓝色长发                      ║
    ║  特征: 猫耳 / 猫尾巴                 ║
    ║  服装: 休闲装 (卫衣+短裙)            ║
    ║  性格: 温柔 / 活泼 / 有点懒洋洋      ║
    ║  喜好: 晒太阳 / 鱼干 / 蹭蹭          ║
    ╚══════════════════════════════════════╝
    """
    return info

def main():
    clear_screen()
    print("\n" + "=" * 40)
    print_slow("  ✧ 欢迎来到二次元ASCII艺术世界 ✧", 0.05)
    print("=" * 40 + "\n")
    
    time.sleep(0.5)
    print(catgirl_art())
    
    time.sleep(0.3)
    print(info_panel())
    
    print("\n" + "-" * 40)
    print("  按 Enter 键重新显示...")
    print("  输入 'q' 退出程序")
    print("-" * 40 + "\n")
    
    while True:
        try:
            user_input = input()
            if user_input.lower() == 'q':
                print("\n  下次见啦～ 喵！ (^ω^)")
                time.sleep(0.5)
                break
            else:
                clear_screen()
                print("\n" + "=" * 40)
                print_slow("  ✧ 重新显示 ASCII 艺术 ✧", 0.05)
                print("=" * 40 + "\n")
                time.sleep(0.3)
                print(catgirl_art())
                print(info_panel())
                print("\n" + "-" * 40)
                print("  按 Enter 键重新显示...")
                print("  输入 'q' 退出程序")
                print("-" * 40 + "\n")
        except KeyboardInterrupt:
            print("\n\n  下次见啦～ 喵！ (^ω^)")
            break

if __name__ == "__main__":
    main()
