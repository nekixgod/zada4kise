from models import Equipment, MaintenanceRequest
from service import MaintenanceService
from parser import load_equipment

def main():
    machine = Equipment(
        inventory_number="ТД-001",
        name="Токарный станок К20",
        equipment_type="станок",
        department="Цех Механообработки",
        production_year=2023
    )
    machine.show_info()
    print("\nМеняем состояние...")
    machine.change_status("repair")
    print("Требуется ремонт:", machine.needs_repair())

    request = MaintenanceRequest(
        request_id=1,
        equipment=machine,
        description="Повышенный шум при работе",
        priority="high"
    )
    print(request.status)
    request.start()
    print(request.status)
    request.complete()
    print(request.status)

    service = MaintenanceService()
    service.add_request(request)

    second = MaintenanceRequest(
        request_id=2,
        equipment=machine,
        description="Перегрев двигателя",
        priority="critical"
    )
    service.add_request(second)

    print("Всего заявок:", len(service.get_all()))
    print("Критические:", len(service.by_priority("critical")))

    equipment_list=load_equipment("equipment.json")
    for item in equipment_list:
        if item.needs_repair():
            item.show_info()


if __name__ == "__main__":
    main()