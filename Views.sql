-- =====================================================
-- VIEW: vw_appointments_base
-- PURPOSE: Base appointment data with no-show flag
-- =====================================================

CREATE VIEW vw_appointments_base AS
SELECT
    appointment_id,
    patient_id,
    doctor_id,
    appointment_date,
    appointment_time,
    reason_for_visit,
    status,
    CASE
        WHEN status = 'No-show' THEN 1
        ELSE 0
    END AS is_no_show
FROM appointments;

SELECT * FROM vw_appointments_base LIMIT 5;

-- =====================================================
-- VIEW: vw_no_show_summary_kpi
-- QUESTION: How large is the no-show problem?
-- PURPOSE: KPI metrics for reporting & dashboards
-- =====================================================

CREATE VIEW vw_no_show_summary_kpi AS
SELECT
    COUNT(*) AS total_appointments,
    SUM(is_no_show) AS total_no_shows,
    ROUND(
        100.0 * SUM(is_no_show) / COUNT(*),
        2
    ) AS no_show_rate_pct
FROM vw_appointments_base;

SELECT * FROM vw_no_show_summary_kpi;

-- =====================================================
-- VIEW: vw_no_show_by_hour
-- QUESTION: Do no-shows follow time-based patterns?
-- PURPOSE: Hourly no-show rates for operations analysis
-- =====================================================

CREATE OR REPLACE VIEW vw_no_show_by_hour AS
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

-- =====================================================
-- VIEW: vw_patient_visit_sequence
-- QUESTION: First-time vs repeat patient behavior
-- PURPOSE: Patient visit classification for reuse
-- =====================================================

CREATE OR REPLACE VIEW vw_patient_visit_sequence AS
SELECT
    a.appointment_id,
    a.patient_id,
    a.appointment_date,
    a.is_no_show,
    CASE
        WHEN ROW_NUMBER() OVER (
            PARTITION BY a.patient_id
            ORDER BY a.appointment_date
        ) = 1 THEN 'First-time'
        ELSE 'Repeat'
    END AS patient_type
FROM vw_appointments_base a;

-- =====================================================
-- VIEW: vw_doctor_no_show_impact
-- QUESTION: Which doctors experience the highest loss
--           of appointment capacity due to no-shows?
-- PURPOSE: Doctor-level operational impact analysis
-- =====================================================

CREATE OR REPLACE VIEW vw_doctor_no_show_impact AS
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
GROUP BY d.doctor_id, doctor_name;

-- =====================================================
-- VIEW: vw_billing_exposure_summary
-- QUESTION: What downstream exposure do no-shows create
--           in treatments and billing?
-- PURPOSE: Revenue realization risk summary
-- =====================================================

CREATE OR REPLACE VIEW vw_billing_exposure_summary AS
SELECT
    a.status AS appointment_status,
    b.payment_status,
    COUNT(*) AS bill_count,
    SUM(b.amount) AS total_amount
FROM appointments a
JOIN treatments t
    ON a.appointment_id = t.appointment_id
JOIN billing b
    ON t.treatment_id = b.treatment_id
GROUP BY a.status, b.payment_status;

-- =====================================================
-- VIEW: vw_financial_kpi
-- PURPOSE: Centralized financial metrics for dashboards
-- =====================================================

CREATE OR REPLACE VIEW vw_financial_kpi AS
SELECT
    SUM(b.amount) AS total_billing_amount,
    SUM(
        CASE 
            WHEN b.payment_status IN ('Pending', 'Failed') 
            THEN b.amount 
            ELSE 0 
        END
    ) AS revenue_exposure,
    ROUND(
        SUM(b.amount) / NULLIF(COUNT(*), 0),
        2
    ) AS avg_billing_per_visit
FROM billing b;
