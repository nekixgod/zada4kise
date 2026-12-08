import json
from datetime import datetime

from models import Equipment, MaintenanceRequest
from service import MaintenanceService

def load_equipment(path: str = "equipment.json") -> list[Equipment]:
    with open(path, encoding="utf-8") as f:
        raw = json.load(f)

    result = []
    for item in raw:
        result.append(Equipment(
            inventory_number=item["inventory_number"],
            name=item["name"],
            equipment_type=item["equipment_type"],
            department=item["department"],
            production_year=item["production_year"],
            status=item["status"],
        ))
    return result

def build_report(service: MaintenanceService) -> str:
    high_priority_open = [
        r for r in service.get_all()
        if r.priority in {"high", "critical"}
        and r.status in {"new", "in_progress"}
    ]

    lines = []
    lines.append("=" * 60)
    lines.append("ОТЧЁТ ПО ОБСЛУЖИВАНИЮ ОБОРУДОВАНИЯ")
    lines.append(f"Дата: {datetime.now():%Y-%m-%d %H:%M}")
    lines.append("=" * 60)

    lines.append(f"\nВсего заявок: {len(service.get_all())}")
    lines.append(f"Открытых (high/critical): {len(high_priority_open)}")

    lines.append("\n--- Открытые заявки с высоким/критическим приоритетом ---")
    if not high_priority_open:
        lines.append("  (нет)")
    for r in high_priority_open:
        lines.append(
            f"  #{r.request_id} [{r.priority}/{r.status}] "
            f"{r.equipment.inventory_number} — {r.description}"
        )

    lines.append("\n--- Все заявки ---")
    for r in service.get_all():
        lines.append(
            f"  #{r.request_id} [{r.priority}/{r.status}] "
            f"{r.equipment.inventory_number} — {r.description}"
        )

    lines.append("\n" + "=" * 60)
    return "\n".join(lines)

def main():
    equipment = load_equipment("equipment.json")
    print(f"Загружено оборудование: {len(equipment)}")

    service = MaintenanceService()

    service.add_request(MaintenanceRequest(
        request_id=1,
        equipment=equipment[0],
        description="Повышенный шум при работе",
        priority="high",
    ))
    service.add_request(MaintenanceRequest(
        request_id=2,
        equipment=equipment[1],
        description="Не работает подача СОЖ",
        priority="critical",
    ))
    service.add_request(MaintenanceRequest(
        request_id=3,
        equipment=equipment[2],
        description="Перегрев двигателя",
        priority="medium",
    ))

    service.get_request(2).start()

    print("\n=== Открытые заявки (high/critical) ===")
    for r in service.get_all():
        if r.priority in {"high", "critical"} and r.status in {"new", "in_progress"}:
            print(f"  #{r.request_id} [{r.priority}/{r.status}] "
                  f"{r.equipment.inventory_number} — {r.description}")

    report = build_report(service)
    print("\n" + report)

    with open("report.txt", "w", encoding="utf-8") as f:
        f.write(report)
    print("\nОтчёт сохранён в report.txt")


if __name__ == "__main__":
    main()