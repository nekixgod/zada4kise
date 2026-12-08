import json
from html.parser import HTMLParser


class EquipmentParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.rows = []
        self.current_row = []
        self.in_cell = False
        self.current_data = []

    def handle_starttag(self, tag, attrs):
        if tag == "tr":
            self.current_row = []
        elif tag == "td":
            self.in_cell = True
            self.current_data = []

    def handle_data(self, data):
        if self.in_cell:
            self.current_data.append(data)

    def handle_endtag(self, tag):
        if tag == "td":
            self.in_cell = False
            self.current_row.append("".join(self.current_data).strip())
            self.current_data = []
        elif tag == "tr":
            if self.current_row:
                self.rows.append(self.current_row)
            self.current_row = []


def parse_equipment_html(path="equipment.html"):
    with open(path, encoding="utf-8") as f:
        html = f.read()

    parser = EquipmentParser()
    parser.feed(html)
    parser.close()

    data_rows = parser.rows
    if data_rows and data_rows[0] and "инвентар" in data_rows[0][0].lower():
        data_rows = data_rows[1:]

    result = []
    for row in data_rows:
        if len(row) < 3:
            continue
        result.append({
            "inventory_number": row[0],
            "name": row[1],
            "status": row[2],
        })
    return result


def save_to_json(data, path="parsed_equipment.json"):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


if __name__ == "__main__":
    equipment = parse_equipment_html("equipment.html")
    print("Извлечено из HTML:")
    for item in equipment:
        print(" ", item)

    save_to_json(equipment, "parsed_equipment.json")
    print(f"\nСохранено {len(equipment)} записей в parsed_equipment.json")