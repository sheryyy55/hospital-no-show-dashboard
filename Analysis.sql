/* =========================================================
   FILE: Analysis.sql
   PURPOSE: Business analysis queries for the Hospital 
            No-Show Risk Intelligence Dashboard
   ========================================================= */

-- =================================================
-- Q1. How large is the appointment no-show problem?
-- =================================================

-- Overall appointment volume and no-show rate
SELECT
    total_appointments,
    total_no_shows,
    no_show_rate_pct
FROM vw_no_show_summary_kpi;

-- =================================================
-- Q2. Do no-shows follow time-based patterns?
-- =================================================

-- No-show rate by appointment hour
SELECT
    EXTRACT(HOUR FROM appointment_time) AS appointment_hour,
    COUNT(*) AS total_appointments,
    SUM(is_no_show) AS no_shows,
    ROUND(
        100.0 * SUM(is_no_show) / COUNT(*),
        2
    ) AS no_show_rate_pct
FROM vw_appointments_base
GROUP BY appointment_hour
ORDER BY appointment_hour;

-- =================================================
-- Q3. Do first-time patients behave differently from repeat patients?
-- =================================================

WITH patient_visits AS (
    SELECT
        appointment_id,
        patient_id,
        appointment_date,
        is_no_show,
        ROW_NUMBER() OVER (
            PARTITION BY patient_id
            ORDER BY appointment_date
        ) AS visit_number
    FROM vw_appointments_base
)

SELECT
    CASE
        WHEN visit_number = 1 THEN 'First-time'
        ELSE 'Repeat'
    END AS patient_type,
    COUNT(*) AS total_appointments,
    SUM(is_no_show) AS no_shows,
    ROUND(
        100.0 * SUM(is_no_show) / COUNT(*),
        2
    ) AS no_show_rate_pct
FROM patient_visits
GROUP BY patient_type
ORDER BY patient_type;

-- =================================================
-- Q4. Which doctors experience the highest loss of
--     appointment capacity due to no-shows?
-- =================================================

SELECT
    d.doctor_id,
    d.first_name || ' ' || d.last_name AS doctor_name,
    COUNT(*) AS total_appointments,
    SUM(a.is_no_show) AS no_shows,
    ROUND(
        100.0 * SUM(a.is_no_show) / COUNT(*),
        2
    ) AS lost_capacity_pct
FROM vw_appointments_base a
JOIN doctors d
    ON a.doctor_id = d.doctor_id
GROUP BY d.doctor_id, doctor_name
ORDER BY lost_capacity_pct DESC;

-- =================================================
-- Q5. What downstream exposure do no-shows create
--     in treatments and billing?
-- =================================================

SELECT
    b.payment_status,
    COUNT(*) AS bill_count,
    SUM(b.amount) AS total_amount
FROM billing b
GROUP BY b.payment_status
ORDER BY total_amount DESC;