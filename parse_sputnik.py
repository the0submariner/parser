from bs4 import BeautifulSoup
import sys
import json

def parse(filename, filter_day=None):
    with open(filename, encoding="utf-8") as f:
        soup = BeautifulSoup(f, "html.parser")

    trains = []
    for row in soup.find_all("tr", class_="bu2nec6wIQFI_Ny5"):
        tds = row.find_all("td")
        if len(tds) < 3:
            continue

        # 1: маршрут (текст внутри <a>)
        route_a = tds[0].find("a")
        route = route_a.text.strip() if route_a else ""

        # 2: время (текст первого <span>)
        time_span = tds[1].find("span", class_="label_658f11e4")
        time = time_span.text.strip() if time_span else ""

        # 3: дни (текст первого <span>)
        days_span = tds[2].find("span", class_="label_658f11e4")
        days = days_span.text.strip() if days_span else ""

        # Фильтрация
        if filter_day:
            if filter_day == "ежедневно" and "ежедневно" not in days.lower():
                continue
            if filter_day == "будни" and "будни" not in days.lower():
                continue

        trains.append({"route": route, "time": time, "days": days})

    return trains

if __name__ == "__main__":
    # Запуск: python parse_sputnik.py your.html [будни|ежедневно]
    if len(sys.argv) < 2:
        print("Использование: python parse_sputnik.py <HTML-файл> [будни|ежедневно]")
        sys.exit(1)
    fname = sys.argv[1]
    filter_value = sys.argv[2] if len(sys.argv) > 2 else None
    result = parse(fname, filter_value)
    with open("result.json", "w", encoding="utf-8") as f:
        json.dump(result, f, ensure_ascii=False, indent=2)
    for r in result[:5]:  # для примера вывести первые 5
        print(r)
