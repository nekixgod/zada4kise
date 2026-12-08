SELECT r.id,
       r.description,
       r.priority,
       r.status,
       e.inventory_number,
       e.name AS equipment_name
FROM maintenance_request r
JOIN equipment e ON e.id = r.equipment_id
WHERE r.priority = 'high'
ORDER BY r.created_at DESC;


SELECT status,
       COUNT(*) AS requests_count
FROM maintenance_request
GROUP BY status
ORDER BY requests_count DESC;


SELECT e.id,
       e.inventory_number,
       e.name,
       e.status
FROM equipment e
WHERE NOT EXISTS (
    SELECT 1
    FROM maintenance_request r
    WHERE r.equipment_id = e.id
      AND r.status IN ('new', 'in_progress')
)
ORDER BY e.inventory_number;


SELECT e.id,
       e.inventory_number,
       e.name,
       COUNT(r.id) AS total_requests
FROM equipment e
JOIN maintenance_request r ON r.equipment_id = e.id
GROUP BY e.id, e.inventory_number, e.name
ORDER BY total_requests DESC
LIMIT 10;