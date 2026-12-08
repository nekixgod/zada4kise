CREATE TABLE equipment (
    id                SERIAL PRIMARY KEY,
    inventory_number  VARCHAR(50) NOT NULL UNIQUE,
    name              VARCHAR(200) NOT NULL,
    equipment_type    VARCHAR(100) NOT NULL,
    department        VARCHAR(100) NOT NULL,
    production_year   INTEGER NOT NULL CHECK (production_year BETWEEN 1900 AND 2100),
    status            VARCHAR(20) NOT NULL DEFAULT 'working'
                      CHECK (status IN ('working', 'repair', 'broken'))
);

CREATE TABLE maintenance_request (
    id            SERIAL PRIMARY KEY,
    equipment_id  INTEGER NOT NULL,
    description   TEXT NOT NULL CHECK (length(trim(description)) > 0),
    priority      VARCHAR(20) NOT NULL DEFAULT 'medium'
                  CHECK (priority IN ('low', 'medium', 'high', 'critical')),
    status        VARCHAR(20) NOT NULL DEFAULT 'new'
                  CHECK (status IN ('new', 'in_progress', 'completed', 'cancelled')),
    created_at    TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_request_equipment
        FOREIGN KEY (equipment_id)
        REFERENCES equipment (id)
        ON DELETE RESTRICT
        ON UPDATE CASCADE
);

CREATE INDEX idx_request_equipment ON maintenance_request (equipment_id);
CREATE INDEX idx_request_status    ON maintenance_request (status);
CREATE INDEX idx_request_priority  ON maintenance_request (priority);