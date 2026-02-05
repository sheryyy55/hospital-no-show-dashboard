-- =============================================
-- FILE: Data_Validation.sql
-- PURPOSE: Validate data loading and integrity
-- =============================================

-- Row counts
SELECT 'patients' AS table_name, COUNT(*) FROM patients
UNION ALL
SELECT 'doctors', COUNT(*) FROM doctors
UNION ALL
SELECT 'appointments', COUNT(*) FROM appointments
UNION ALL
SELECT 'treatments', COUNT(*) FROM treatments
UNION ALL
SELECT 'billing', COUNT(*) FROM billing;

-- Foreign key integrity checks
SELECT COUNT(*) AS orphan_appointments_patients
FROM appointments a
LEFT JOIN patients p ON a.patient_id = p.patient_id
WHERE p.patient_id IS NULL;

SELECT COUNT(*) AS orphan_appointments_doctors
FROM appointments a
LEFT JOIN doctors d ON a.doctor_id = d.doctor_id
WHERE d.doctor_id IS NULL;

SELECT COUNT(*) AS orphan_treatments
FROM treatments t
LEFT JOIN appointments a ON t.appointment_id = a.appointment_id
WHERE a.appointment_id IS NULL;

SELECT COUNT(*) AS orphan_billing
FROM billing b
LEFT JOIN treatments t ON b.treatment_id = t.treatment_id
WHERE t.treatment_id IS NULL;
