"""
满减计算器 —— 解决"再凑一点能减更多"的终极难题
"""

import sys
import os

# 解决 Windows GBK 控制台 emoji 乱码问题
if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8")

# 满减规则（可自定义）
# 格式：[(满X元, 减Y元), ...]
RULES = [
    (200, 25),
    (300, 40),
    (500, 70),
    (800, 120),
]


def analyze(current_total: float):
    """分析当前金额在各满减阶梯的表现"""
    print(f"\n{'='*50}")
    print(f"  当前订单金额：¥{current_total:.2f}")
    print(f"{'='*50}\n")

    print("📋 满减规则 & 凑单分析：")
    print(f"  {'满减档位':<16} {'需再凑':<12} {'凑后实付':<12} {'省了':<10} {'值得吗':<10}")
    print(f"  {'-'*60}")

    best_savings = 0
    best_tier = None

    for threshold, discount in RULES:
        if current_total >= threshold:
            # 已经达到该档
            diff = 0.0
            pay = current_total - discount
            saved = discount
            worth = "✅ 已达"
        else:
            diff = threshold - current_total
            pay = threshold - discount  # 凑单后的实付
            saved = pay - current_total  # 多花了 diff，换来了 discount，实际多付 = diff - discount
            # saved 为负 = 凑单后反而更贵（省了个寂寞）
            if saved < 0:
                worth = "💸 不划算"
            elif saved == 0:
                worth = "⚖️ 持平"
            else:
                worth = f"💰 省{saved:.1f}"

        # saved 对于已达标的是实际省的钱，对于未达标的是'凑单后多付的钱'(负数表示多付)
        if saved > best_savings:
            best_savings = saved
            best_tier = (threshold, discount)

        print(f"  满{threshold}减{discount:<3}     "
              f"差{threshold - current_total if current_total < threshold else 0:.2f} 元{'  ' if threshold < 1000 else ''}"
              f"凑{diff:>6.2f}      "
              f"¥{pay:<10.2f} "
              f"¥{saved:<8.2f} "
              f"{worth}")

    # 如果已超过最高档，提醒不用凑了
    if current_total >= RULES[-1][0]:
        print(f"\n🎉 已超过最高满减档！不用凑了，直接下单吧～")

    # 未达最高档 = 给出建议
    if best_tier is not None:
        threshold, discount = best_tier
        if current_total < threshold:
            diff = threshold - current_total
            print(f"\n🐱 建议：再凑 ¥{diff:.2f} 达到满{threshold}减{discount}，")
            print(f"   凑单后实付 ¥{threshold - discount:.2f}")
            print(f"   比现在直接付 ¥{current_total:.2f} 多付 ¥{(threshold - discount) - current_total:.2f}")
            print(f"   但多得了 ¥{diff:.2f} 的东西！")

    # 总结
    print(f"\n{'='*50}")
    now_pay = current_total
    print(f"  不凑单，直接付：¥{now_pay:.2f}")
    for threshold, discount in RULES:
        if current_total >= threshold:
            print(f"  或享受 满{threshold}减{discount}：¥{current_total - discount:.2f}")
    print(f"{'='*50}\n")


def optimal_fill(current_total: float):
    """反推：假设所有商品都可以按需购买，找到最优凑单金额"""
    print(f"\n🧮 最优凑单金额分析：")
    print(f"{'='*50}")
    for threshold, discount in RULES:
        if current_total < threshold:
            need = threshold - current_total
            # 实际多付 = need - discount，如果 need < discount 就是白嫖
            extra_pay = need - discount
            if extra_pay < 0:
                print(f"  🎉 满{threshold}减{discount}：再买 ¥{need:.2f}")
                print(f"     凑单后总价 ¥{threshold:.2f}，折扣后 ¥{threshold - discount:.2f}")
                print(f"     比现在直接付 ¥{current_total:.2f} 还少 ¥{-extra_pay:.2f}！白赚东西！\n")
            else:
                print(f"  📌 满{threshold}减{discount}：再买 ¥{need:.2f}（多付 ¥{extra_pay:.2f} 得 ¥{need:.2f} 东西 = {need/extra_pay:.1f}x 杠杆）\n")


def main():
    print("🐱" * 25)
    print("    满 减 计 算 器 —— 薅羊毛专用")
    print("🐱" * 25)

    print("\n当前满减规则：")
    for t, d in RULES:
        print(f"  满 ¥{t} 减 ¥{d}")

    while True:
        print()
        try:
            inp = input("💰 请输入当前订单金额（q 退出）：").strip()
            if inp.lower() in ("q", "quit", "exit", ""):
                print("喵～再见，记得吃饱！🐱")
                break
            total = float(inp)
            if total < 0:
                print("金额不能为负喵！")
                continue
            analyze(total)
            optimal_fill(total)
        except ValueError:
            print("请输入有效数字喵～")
        except KeyboardInterrupt:
            print("\n喵～下次再来！")
            break


if __name__ == "__main__":
    main()
