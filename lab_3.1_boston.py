import json
import requests
from bs4 import BeautifulSoup

URL = "https://www.thebostoncalendar.com/"
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
}


def get_prices(text):
    """Извлекает цены в долларах ('FREE' -> [0.0], '$25 - $40' -> [25.0, 40.0]) без regex."""
    if "free" in text.lower():
        return [0.0]

    prices = []
    # Разбиваем строку по знаку '$': каждый кусок после '$' начинается с цифры цены
    for part in text.split("$")[1:]:
        num = ""
        for ch in part.lstrip():
            if ch.isdigit() or ch == ".":
                num += ch
            elif num:
                break
        if num and num != ".":
            prices.append(float(num))

    return prices


def get_age(text):
    """Ищет возрастное ограничение ('18+', '21+', '16+') без regex."""
    for word in text.split():
        clean = word.strip("().,!?:;\"'")
        if clean.endswith("+") and clean[:-1].isdigit() and len(clean) <= 3:
            return clean
    return "All Ages"


def get_busiest_place(events):
    """Находит самую загруженную площадку через обычный словарь (без Counter)."""
    counts = {}
    for event in events:
        place = event["place"]
        if place == "Boston":
            continue
        counts[place] = counts.get(place, 0) + 1

    if not counts:
        return "Boston", 0

    busiest = max(counts, key=counts.get)
    return busiest, counts[busiest]


def parse_boston_calendar():
    """Загружает страницу афиши и парсит список мероприятий."""
    response = requests.get(URL, headers=HEADERS, timeout=15)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")
    events = []

    # Каждое мероприятие на сайте оформлено в виде тега <li class="event">
    cards = soup.find_all("li", class_="event")

    for card in cards:
        full_text = card.get_text(" ", strip=True)

        # 1. Название мероприятия
        title_tag = card.find("h3") or card.find("a")
        if not title_tag:
            continue
        title = title_tag.get_text(" ", strip=True)

        # 2. Дата и время
        time_tag = card.find("p", class_="time") or card.find("time")
        date_time = time_tag.get_text(" ", strip=True) if time_tag else "See schedule"

        # 3. Место проведения
        place_tag = card.find("p", class_="location")
        place = place_tag.get_text(" ", strip=True) if place_tag else "Boston"

        # 4. Возрастное ограничение и стоимость билетов
        age_limit = get_age(full_text)
        prices = get_prices(full_text)

        # Пропускаем карточки, где цена не указана
        if not prices:
            continue

        events.append({
            "title": title,
            "date_time": date_time,
            "place": place,
            "age_limit": age_limit,
            "min_price": min(prices),
            "max_price": max(prices),
        })

    return events


def analyze_and_save(events):
    """Считает статистику по разделу, выводит отчет и сохраняет в JSON."""
    if not events:
        print("События не найдены.")
        return

    min_prices = [e["min_price"] for e in events]
    max_prices = [e["max_price"] for e in events]

    overall_min = min(min_prices)
    overall_max = max(max_prices)
    avg_price = round(sum(min_prices) / len(min_prices), 2)

    cheapest = min(events, key=lambda e: e["min_price"])
    most_expensive = max(events, key=lambda e: e["max_price"])
    busiest_place, count = get_busiest_place(events)

    print(f"Собрано событий: {len(events)}")
    print(f"Мин. цена: ${overall_min} | Макс. цена: ${overall_max} | Средняя: ${avg_price}")
    print(f"Самая загруженная площадка: {busiest_place} ({count} событий)")
    print(f"Самое дешевое: «{cheapest['title']}» — ${cheapest['min_price']}")
    print(f"Самое дорогое: «{most_expensive['title']}» — ${most_expensive['max_price']}")

    result = {
        "analytics": {
            "total_events": len(events),
            "min_price_usd": overall_min,
            "max_price_usd": overall_max,
            "average_price_usd": avg_price,
            "busiest_place": {"name": busiest_place, "count": count},
            "cheapest_event": cheapest,
            "most_expensive_event": most_expensive,
        },
        "events": events,
    }

    with open("boston_afisha.json", "w", encoding="utf-8") as f:
        json.dump(result, f, ensure_ascii=False, indent=4)


if __name__ == "__main__":
    data = parse_boston_calendar()
    analyze_and_save(data)
