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

-- (a)
WITH rider_spend AS (
SELECT rider, COUNT(*) AS rides, SUM(fare) AS spend
FROM rides
WHERE status = 'Completed'
GROUP BY rider
)
SELECT rider, rides, spend,
CASE WHEN spend >= 800 THEN 'Premium'
WHEN spend >= 400 THEN 'Regular'
ELSE 'Low' END AS segment
FROM rider_spend
ORDER BY spend DESC;

-- (b)
WITH rider_spend AS (
SELECT rider, SUM(fare) AS spend
FROM rides
WHERE status = 'Completed'
GROUP BY rider
),
segmented AS (
SELECT rider, spend,
CASE WHEN spend >= 800 THEN 'Premium'
WHEN spend >= 400 THEN 'Regular'
ELSE 'Low' END AS segment
FROM rider_spend
)
SELECT segment, COUNT(*) AS riders, SUM(spend) AS total_spend
FROM segmented
GROUP BY segment
ORDER BY total_spend DESC;

-- (c)
SELECT COALESCE(status, 'Unknown') AS status, COUNT(*) AS rides
FROM rides
GROUP BY COALESCE(status, 'Unknown')
ORDER BY rides DESC;

-- (d)
SELECT d.name,
ROUND(SUM(CASE WHEN r.status = 'Cancelled' THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2) AS cancel_pct
FROM rides r
JOIN drivers d ON r.driver_id = d.driver_id
GROUP BY d.driver_id, d.name
HAVING SUM(CASE WHEN r.status = 'Cancelled' THEN 1 ELSE 0 END) >= 1
ORDER BY cancel_pct DESC;