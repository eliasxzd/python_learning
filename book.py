# 账本1，数据存取
import json
from datetime import date

DATA_FILE = "book.json"

# 数据读取
def load_data(path=DATA_FILE):
    try:
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
    except FileNotFoundError:
        return []
    except ValueError:
        return []
    if not isinstance(data, list):
        return []
    return data

# 数据写入文件
def save_record(record,path=DATA_FILE):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(record, f, ensure_ascii=False, indent=2)
# 添加一条记录
def add_record(kind, amount, note=""):
    amount = float(amount)
    if amount < 0:
        raise ValueError("金额不能为负数")
    records = load_data()
    new_id = 1
    if records:
        new_id = max([r["id"] for r in records]) + 1
    record = {
        "id" : new_id,
        "date" : str(date.today()),
        "kind" :kind,
        "amount" : amount,
        "note" : note,
    }
    records.append(record)
    save_record(records)
    return record

# 筛选数据
def find_records(kind=None, keyword=None):
    records = load_data()
    if kind:
        records = [r for r in records if r["kind"] == kind]
    if keyword:
        records = [r for r in records if keyword in r["note"]]
    return records

# 打印数据
def show_records(records):
    if not records:
        print("没有符合条件记录")
        return
    for i in records:
        print(f" #{i['id']:<3} {i['date']} {i['kind']} {i['amount']:>9.2f} {i['note']}")
    print(f"共 {len(records)} 条记录")

# 删除编号
def delete_record(del_id):
    records = load_data()
    before = len(records)
    records = [r for r in records if r["id"] != del_id]

    if len(records) == before:
        return False
    save_record(records)
    return True

if __name__ == "__main__":
    while True:
        cmd = input("\n1:记一笔 2:看全部 3:删除记录 0:退出\n").strip()
        if cmd == "0":
            print("退出")
            break
        elif cmd == "1":
            kind = input("类型（收入/支出）：").strip()
            amount = input("金额：").strip()
            note = input("备注：").strip()
            try:
                r = add_record(kind, float(amount), note)
                print(f"已记下 #{r['id']}")
            except ValueError as e:
                print("记录失败：",e)
        elif cmd == "2":
            show_records(load_data())
        elif cmd == "3":
            try:
                del_id = int(input("请输入要删除的id：").strip())
            except ValueError:
                print("输入只能为数字")
                continue
            if delete_record(del_id):
                print(f"已经删除 #{del_id}")
            else:
                print("没有这个编号")
        else:
            print("没有这个选项")
