CREATE TABLE drivers (
driver_id INT PRIMARY KEY,
name VARCHAR(50),
city VARCHAR(50),
referred_by INT,
rating NUMERIC(2,1)
);

CREATE TABLE rides (
ride_id INT PRIMARY KEY,
driver_id INT REFERENCES drivers(driver_id),
rider VARCHAR(10),
fare INT,
distance_km NUMERIC(5,1),
ride_date DATE,
status VARCHAR(20)
);

INSERT INTO drivers VALUES
(1, 'Arjun', 'Jaipur', NULL, 4.8),
(2, 'Bela', 'Delhi', 1, 4.5),
(3, 'Chirag', 'Jaipur', 1, 4.2),
(4, 'Dimple', 'Mumbai', 2, 4.9),
(5, 'Eshan', 'Delhi', 2, 3.9),
(6, 'Farah', 'Mumbai', NULL, 4.6),
(7, 'Gopal', 'Pune', 3, 4.0);

INSERT INTO rides VALUES
(301, 1, 'R1', 250, 10.0, '2026-11-01', 'Completed'),
(302, 2, 'R2', 400, 18.5, '2026-11-01', 'Completed'),
(303, 1, 'R3', 180, 6.0, '2026-11-02', 'Cancelled'),
(304, 3, 'R1', 320, 14.0, '2026-11-03', 'Completed'),
(305, 4, 'R4', 600, 25.0, '2026-11-03', 'Completed'),
(306, 2, 'R5', 150, 5.0, '2026-11-04', NULL),
(307, 5, 'R2', 280, 12.0, '2026-11-05', 'Completed'),
(308, 1, 'R4', 350, 15.0, '2026-11-06', 'Completed'),
(309, 4, 'R3', 500, 20.0, '2026-11-07', 'Cancelled'),
(310, 3, 'R5', 220, 9.0, '2026-11-08', 'Completed'),
(311, 7, 'R1', 300, 11.0, '2026-11-09', 'Completed'),
(312, 5, 'R4', 450, 19.0, '2026-11-10', 'Completed');

-- C1
WITH driver_stats AS (
SELECT d.driver_id, d.name, d.city, d.referred_by,
COUNT(*) AS completed_rides, SUM(r.fare) AS total_fare
FROM drivers d
JOIN rides r ON d.driver_id = r.driver_id
WHERE r.status = 'Completed'
GROUP BY d.driver_id, d.name, d.city, d.referred_by
),
city_avg AS (
SELECT city, AVG(total_fare) AS city_avg
FROM driver_stats
GROUP BY city
)
SELECT s.name, s.city, s.total_fare,
ROUND(c.city_avg, 2) AS city_avg,
ROUND((s.total_fare - c.city_avg) * 100.0 / c.city_avg, 2) AS pct_above,
COALESCE(ref.name, 'Direct') AS referrer
FROM driver_stats s
JOIN city_avg c ON s.city = c.city
LEFT JOIN drivers ref ON s.referred_by = ref.driver_id
WHERE s.total_fare > c.city_avg
ORDER BY pct_above DESC;