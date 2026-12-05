# COPILOT INSTRUCTIONS — DSTF JOSE PENALBA 2026

## Project context
Academic project for Diseño de Sistemas Térmicos y Fluídicos. Independent work packages:
- Sanitary drainage and ventilation.
- Cold potable water.
- Domestic hot water (DHW) supply and recirculation.

Master workbook for sanitary/cold water:
`03_ENGINEERING_CALCULATIONS/00_PLUMBING_MASTER/MEMORIA_PLOMERIA_SANITARIO_POTABLE_REV00.xlsx`

Separate DHW workbook:
`03_ENGINEERING_CALCULATIONS/05_HOT_WATER/BALANCES_RECIRCULACION_REV00.xlsx`

## Engineering rules
1. Never invent architectural quantities, floor levels, pipe lengths, elevations, occupancy, fixture flows, pipe material, insulation, or design conditions.
2. Record designer-authorized assumptions separately from CAD-verified facts.
3. Keep sanitary UD, course UA for cold water, course UA_AC for hot water, and external IPC/UPC WSFU in separate columns and calculation methods.
4. Do not add WSFU to UA_AC. Do not interpret WSFU as L/s or as recirculation flow.
5. Use course PDFs as primary academic references. Preserve original values and identify dimensional/editorial inconsistencies instead of silently correcting them.
6. For preliminary external pipe-sizing comparison, the designer has authorized IPC 2024 Appendix E Table E103.3(2): private shower head = 1.0 hot WSFU, 1.0 cold WSFU, 1.4 total; private lavatory = 0.5 hot, 0.5 cold, 0.7 total. This is an external preliminary reference only; do not state that IPC is the locally adopted Panamanian code. Use one consistent method for each hydraulic run.
7. The designer authorized 20 room showers (10 on Second and 10 on Third) as an explicit scope assumption, although the base CAD does not show shower blocks. Keep this status visible.
8. DSTF-03-04 p.37 does not show a shower row. Do not invent course UA_AC for showers or use the course row "Baño" by analogy.
9. DSTF-03-04 p.35 prints a demand table labelled L/s at 60 °C. Do not use its values as actual flow rates until units/meaning are clarified.
10. Preliminary temperature scenario: hotel for personal hygiene, heater 140–150 °F and service 130–140 °F per DSTF-03-04 p.36. Do not adopt 180 °F for the whole building unless hotel laundry/sanitization requirement is confirmed; evaluate a local booster separately if justified.
11. Recirculation flow is derived from thermal losses and allowable temperature drop; it is not the same as peak shower flow or WSFU.
12. Do not choose hotel class, laundry service, guest occupancy, or equipment location without evidence. Keep alternatives visible.

## Workbook rules
- Preserve the sanitary/cold-water master. DHW calculations belong in the separate hot-water workbook.
- Never overwrite the master during QA. Use a working copy for tests.
- Identify inputs, outputs, formulas, units, sources and statuses.
- Prefer formula-driven calculations; do not replace formulas with hardcoded results.
- Scan formula errors and validate units/dimensional consistency.
- Distinguish blank "not supplied" from zero.
- If using IPC WSFU, keep hot, cold and combined columns separate and use the matching Appendix E demand procedure.

## CAD rules
- Never modify files in `00_ORIGINALES_NO_MODIFICAR`.
- Create a separate working copy for MEP design. Do not edit the original architecture DWG.
- Do not assume MCP_TEST is the same revision as the six REV02 floor PDFs; reconcile first.
- Check INSUNITS/geometry before inserting blocks or XREFs. Never perform blind 39.37/0.0254 conversions.
- Use prior-year CAD/PDF examples only for graphical organization, layers, linetypes, annotation, plans and isometrics. Do not copy dimensions, lengths, pipe sizes, capacities, fixture counts or hydraulic design.
- Mark 20 assumed showers with an explicit assumption note/layer; do not represent them as CAD-verified.
- Keep ACS supply and ACS return on separate layers; never use the cold-water layer to represent recirculation return.
- Autodesk Assistant REV01 reports 10 unique LAV-2 in Second (handles 30AC, 30B1, 30BB, 30C0, 30CD, 30DD, 30E0, 30EB, 30F0, 30F3) and 10 in Third. Handle 30F3 is one entity; its repetition in REV00 was a transcription error. Treat these as reported MCP results until evidence/log is attached.
- No final correspondence between MCP_TEST.dwg and the six REV02 PDFs has been established.
- Do not select pipe diameters or pump models before routing, lengths, fittings, materials, insulation and loads are documented.
- Keep AutoCAD MCP read-only for audit/export. Draw only in an authorized working copy.

## Workspace and deliverable rules
- Open the local repository workspace and confirm its root before editing.
- Write requested deliverables to their exact repository paths. A chat answer alone is not a completed task.
- After writing, verify files exist (Test-Path/Get-Item in PowerShell or equivalent), report file size, and show git status --short.
- Never claim that a file, DWG, PDF, or CSV was created unless it was verified to exist and open.
- Do not overwrite user changes. If the Git tree is dirty, inspect and stop before pull/merge.
- Do not commit or push concurrently with other agents. Consolidate and commit only after reviewing all outputs.
- Use synthetic data only for software tests and label it TEST; never present it as project measurements.

## Code and automation
- Prefer reproducible Python scripts with tests.
- Do not install unverified dependencies globally.
- Do not execute destructive commands without explicit approval.
- Record assumptions, limitations and test results.
- Keep engineering decisions separate from software implementation decisions.

## Communication
Respond in Spanish. Use technical terminology accurately. Challenge unsupported assumptions. Report uncertainty explicitly. Never claim a calculation or CAD inspection is verified unless actually tested.
