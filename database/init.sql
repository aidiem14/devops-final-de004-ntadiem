CREATE TABLE IF NOT EXISTS equipment (
    id BIGINT PRIMARY KEY,
    name VARCHAR(150) NOT NULL,
    location VARCHAR(100) NOT NULL,
    status VARCHAR(30) NOT NULL
);

INSERT INTO equipment (id, name, location, status) VALUES
(1, 'Máy chiếu', 'Lab A', 'AVAILABLE'),
(2, 'Máy tính số 01', 'Lab A', 'IN_USE'),
(3, 'Router thực hành', 'Lab B', 'AVAILABLE'),
(4, 'Switch 24 cổng', 'Lab B', 'MAINTENANCE'),
(5, 'Màn hình 24 inch', 'Lab C', 'AVAILABLE'),
(6, 'Bộ phát Wi-Fi', 'Lab C', 'IN_USE'),
(7, 'Bàn phím', 'Lab A', 'AVAILABLE'),
(8, 'Máy in', 'Lab D', 'MAINTENANCE')
ON CONFLICT (id) DO NOTHING;
