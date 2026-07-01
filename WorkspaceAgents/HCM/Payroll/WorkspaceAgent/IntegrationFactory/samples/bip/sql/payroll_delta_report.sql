/* Sample BIP data model SQL placeholder. Replace with approved Fusion HCM SQL. */
SELECT papf.person_number, ppnf.first_name, ppnf.last_name, paam.assignment_number, :P_EFFECTIVE_DATE effective_date
FROM per_all_people_f papf, per_person_names_f ppnf, per_all_assignments_m paam
WHERE papf.person_id = ppnf.person_id AND papf.person_id = paam.person_id AND ppnf.name_type = 'GLOBAL'
