SELECT id, inventory_number, name
FROM maintenance_equipment
WHERE status = 'repair';

SELECT status, COUNT(*) AS cnt
FROM maintenance_maintenancerequest
GROUP BY status;

SELECT e.inventory_number, e.name, COUNT(r.id) AS requests_count
FROM maintenance_equipment e
LEFT JOIN maintenance_maintenancerequest r
    ON r.equipment_id = e.id
GROUP BY e.id, e.inventory_number, e.name
ORDER BY requests_count DESC;