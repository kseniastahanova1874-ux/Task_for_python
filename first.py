import json
import os 
import datetime , timedelta 

DATA_FILE = "habits.json"

def load_habits():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
        return {}

def save_habits(habits):
    with open(DATA_FILE, "w" , encoding="utf-8") as f:
        json.dump(habits, f, indent=4 , ensure_ascii=False)


def add_habit(habits):
    name = input("Название привычки: ").strip()
    if not name:
        print("Название не может быть пустым.")
        return
    try:
        period = int(input("Период в днях: "))
    except ValueError:
        print("Введите число.")
        return
    habits[name] = {
        "period": period,
        "history": []
    }
    save_habits(habits)
    print("Привычка добавлена!")

def mark_done(habits):
    if not habits:
        print("Нет привычек. Сначала добавьте.")
        return
    names = list(habits.keys())
    for i, name in enumerate(names, 1):
        print(f"{i}. {name} (каждые {habits[name]['period']} дн.)")
    try:
        choice = int(input("Номер привычки: ")) - 1
        name = names[choice]
    except (ValueError, IndexError):
        print("Неверный номер.")
        return
    today = datetime.now().strftime("%Y-%m-%d")
    if today in habits[name]["history"]:
        print("Вы уже отмечали сегодня!")
        return
    habits[name]["history"].append(today)
    save_habits(habits)
    print("Выполнение отмечено!")




def show_stats(habits):
    if not habits:
        print("Нет привычек.")
        return
    today = datetime.now().date()
    for name, data in habits.items():
        history = sorted(data["history"])
        streak = 0
        check_date = today
        while check_date.strftime("%Y-%m-%d") in history:
            streak += 1
            check_date -= timedelta(days=1)
        week_ago = today - timedelta(days=6)
        week_dates = [(week_ago + timedelta(days=i)).strftime("%Y-%m-%d") for i in range(7)]
        done_week = sum(1 for d in week_dates if d in history)
        print(f"\n{name}")
        print(f"  Период: {data['period']} дн.")
        print(f"  Текущая серия: {streak} дн.")
        print(f"  Выполнено за неделю: {done_week}/7")




def main():
    habits = load_habits()
    while True:
        print("\n1. Добавить привычку")
        print("2. Отметить выполнение")
        print("3. Показать статистику")
        print("4. Выход")
        choice = input("Выбор: ")
        if choice == "1":
            add_habit(habits)
        elif choice == "2":
            mark_done(habits)
        elif choice == "3":
            show_stats(habits)
        elif choice == "4":
            break
        else:
            print("Неверный выбор.")   