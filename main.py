import sys
from shop import JewelryShop


def print_help():
    help_text = """
手工饰品网店管理系统

使用方法:
  python main.py add-product <商品名> --category <类别> --cost <成本> --price <售价> --stock <库存>
  python main.py sell <商品名> --qty <数量> --channel <渠道> --date <日期>
  python main.py restock <商品名> --qty <数量>
  python main.py monthly-profit --month <年月>
  python main.py bestseller

可用类别: 手链/项链/耳环/戒指/发饰/其他
可用渠道: 微信/淘宝/闲鱼/线下/其他
"""
    print(help_text)


def parse_args(args):
    parsed = {}
    i = 0
    while i < len(args):
        arg = args[i]
        if arg.startswith("--"):
            key = arg[2:]
            if i + 1 < len(args) and not args[i + 1].startswith("--"):
                parsed[key] = args[i + 1]
                i += 2
            else:
                parsed[key] = True
                i += 1
        else:
            if "positional" not in parsed:
                parsed["positional"] = []
            parsed["positional"].append(arg)
            i += 1
    return parsed


def main():
    if len(sys.argv) < 2:
        print_help()
        return

    command = sys.argv[1]
    args = parse_args(sys.argv[2:])
    shop = JewelryShop()

    try:
        if command == "add-product":
            if not args.get("positional"):
                print("错误: 请指定商品名称")
                return
            name = args["positional"][0]
            category = args.get("category")

            if not category:
                print("错误: 请用 --category 指定类别")
                return
            if category not in JewelryShop.CATEGORIES:
                print(f"错误: 类别必须是以下之一: {', '.join(JewelryShop.CATEGORIES)}")
                return

            try:
                cost = int(args.get("cost", 0))
                price = int(args.get("price", 0))
                stock = int(args.get("stock", 0))
            except ValueError:
                print("错误: 成本、售价、库存必须是整数")
                return

            print(shop.add_product(name, category, cost, price, stock))

        elif command == "sell":
            if not args.get("positional"):
                print("错误: 请指定商品名称")
                return
            product_name = args["positional"][0]
            channel = args.get("channel")
            date = args.get("date")

            if not channel:
                print("错误: 请用 --channel 指定渠道")
                return
            if channel not in JewelryShop.CHANNELS:
                print(f"错误: 渠道必须是以下之一: {', '.join(JewelryShop.CHANNELS)}")
                return
            if not date:
                print("错误: 请用 --date 指定日期")
                return

            try:
                qty = int(args.get("qty", 1))
            except ValueError:
                print("错误: 数量必须是整数")
                return

            print(shop.sell(product_name, qty, channel, date))

        elif command == "restock":
            if not args.get("positional"):
                print("错误: 请指定商品名称")
                return
            product_name = args["positional"][0]

            try:
                qty = int(args.get("qty", 0))
            except ValueError:
                print("错误: 数量必须是整数")
                return

            if qty <= 0:
                print("错误: 请用 --qty 指定补货数量")
                return
            print(shop.restock(product_name, qty))

        elif command == "monthly-profit":
            month = args.get("month")
            if not month:
                print("错误: 请用 --month 指定月份 (如: 2024-03)")
                return

            result = shop.monthly_profit(month)
            print(f"\n{result['month']} 月销售统计")
            print("=" * 40)
            for channel, data in result["channels"].items():
                if data["revenue"] > 0:
                    print(f"{channel}:")
                    print(f"  销售额: {data['revenue']} 分 ({data['revenue'] / 100:.2f} 元)")
                    print(f"  利润: {data['profit']} 分 ({data['profit'] / 100:.2f} 元)")
            print("=" * 40)
            print(f"总销售额: {result['total_revenue']} 分 ({result['total_revenue'] / 100:.2f} 元)")
            print(f"总利润: {result['total_profit']} 分 ({result['total_profit'] / 100:.2f} 元)")

        elif command == "bestseller":
            top = shop.bestseller(5)
            print("\nTop 5 畅销商品")
            print("=" * 40)
            for i, (name, qty) in enumerate(top, 1):
                print(f"{i}. {name}: {qty} 件")
            if not top:
                print("暂无销售记录")

        else:
            print(f"未知命令: {command}")
            print_help()

    except ValueError as e:
        print(f"错误: {e}")
    except Exception as e:
        print(f"发生错误: {e}")


if __name__ == "__main__":
    main()
