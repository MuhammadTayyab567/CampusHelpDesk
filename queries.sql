-- Q1: Which devices need repair?
SELECT * FROM devices WHERE status = 'Repair';

-- Q2: How many devices of each type?
SELECT device_type, COUNT(*) AS total FROM devices GROUP BY device_type;

-- Q3: Who has an active laptop?
SELECT device_id, assigned_to FROM devices WHERE device_type = 'Laptop' AND status = 'Active';