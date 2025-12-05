import random

maplength = 4
MAP = [0] * maplength
islose = False


def check_lose():
    """检查是否游戏失败：无空位且无相邻相同数字"""
    if 0 in MAP:
        return False
    for i in range(maplength - 1):
        if MAP[i] == MAP[i + 1]:
            return False
    return True


def right():
    # 步骤1：过滤掉所有0，只保留非零数字
    map1 = [num for num in MAP if num != 0]
    # 步骤2：补0到左侧，让非零数字靠右（右移基础）
    map1 = [0] * (maplength - len(map1)) + map1
    # 步骤3：从右往左合并相邻相同数字
    for i in range(maplength - 1, 0, -1):
        if map1[i] == map1[i - 1] and map1[i] != 0:
            map1[i] *= 2
            map1[i - 1] = 0
    # 步骤4：再次过滤0，重新补0到左侧（完成合并后的右移）
    map1 = [num for num in map1 if num != 0]
    map1 = map1 + [0] * (maplength - len(map1))  # 原错误：多拼接了map1，导致长度翻倍
    return map1


def left():
    """向左移动并合并相同数字"""
    # 步骤1：过滤掉所有0，只保留非零数字
    map1 = [num for num in MAP if num != 0]
    # 步骤2：补0到右侧，让非零数字靠左（左移基础）
    map1 = map1 + [0] * (maplength - len(map1))  # 原错误：直接赋值为0列表，丢失非零数字
    # 步骤3：从左往右合并相邻相同数字
    for i in range(maplength - 1):  # 原错误：遍历范围正确，但前置步骤错误导致无意义
        if map1[i] == map1[i + 1] and map1[i] != 0:
            map1[i] *= 2
            map1[i + 1] = 0
    # 步骤4：再次过滤0，重新补0到右侧（完成合并后的左移）
    map1 = [num for num in map1 if num != 0]
    map1 = map1 + [0] * (maplength - len(map1))
    return map1


def generate_random_2():
    """在随机空位生成数字2"""
    zero_positions = [i for i, num in enumerate(MAP) if num == 0]
    if zero_positions:
        pos = random.choice(zero_positions)
        MAP[pos] = 2


# 游戏主循环
while not islose:
    # 生成随机2（如果有空位）
    generate_random_2()
    print("当前棋盘：", MAP)

    # 检查是否失败
    if check_lose():
        islose = True
        print("游戏结束！你输了")
        break

    # 获取用户输入
    anjian = input("请输入A(左)/D(右)，输入Q退出：").strip().upper()
    if anjian == "Q":
        print("游戏已退出")
        break
    elif anjian == "A":
        MAP = left()
    elif anjian == "D":
        MAP = right()
    else:
        print("输入错误！请输入A/D/Q")  # 原错误：缺少print，无提示