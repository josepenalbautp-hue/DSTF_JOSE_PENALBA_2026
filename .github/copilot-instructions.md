# COPILOT INSTRUCTIONS — DSTF JOSE PENALBA 2026

## Project context
Academic project for Diseño de Sistemas Térmicos y Fluídicos. Independent work packages:
- Sanitary drainage and ventilation.
- Cold potable water.
- Domestic hot water (DHW) supply and recirculation, now explicitly included by the designer.

Master workbook for sanitary/cold water:
`03_ENGINEERING_CALCULATIONS/00_PLUMBING_MASTER/MEMORIA_PLOMERIA_SANITARIO_POTABLE_REV00.xlsx`

Separate DHW workbook:
`03_ENGINEERING_CALCULATIONS/05_HOT_WATER/BALANCES_RECIRCULACION_REV00.xlsx`

## Engineering rules
1. Never invent architectural quantities, floor levels, pipe lengths, elevations, occupancy, fixture flows, pipe material, insulation, or design conditions.
2. Record designer-authorized assumptions separately from CAD-verified facts.
3. Keep sanitary UD, cold-water units, and hot-water units separate. Do not reuse cold-water Hunter values as hot-water demand.
4. Use course PDFs as primary academic references. Preserve their original values and identify dimensional/editorial inconsistencies instead of silently correcting them.
5. Do not assume six sanitary stacks or six water risers. Their number must follow verified geometry and calculations.
6. Do not assume every floor is identical. Second and Third floors must be checked separately.
7. The designer authorized including 20 room showers (10 on Second and 10 on Third) as an explicit design-scope assumption, although the base CAD does not show shower blocks. Keep this status visible.
8. DSTF-03-04 p.37 does not show a shower row in the hot-water appliance-unit table. Do not invent hot-water units for showers. Obtain a source/teacher criterion or a separately documented flow basis.
9. DSTF-03-04 p.35 prints a demand table labelled L/s at 60 °C. Do not use its values as actual flow rates until the units and meaning are clarified.
10. Do not choose hotel class, laundry service, guest occupancy, or heater temperature without explicit basis. Keep alternatives visible until resolved.

## Workbook rules
- Preserve the sanitary/cold-water master. DHW calculations belong in the separate hot-water workbook.
- Never overwrite the master during QA. Use a working copy for tests.
- Identify inputs, outputs, formulas, units, sources and statuses.
- Prefer formula-driven calculations; do not replace formulas with hardcoded results.
- Scan formula errors and validate units/dimensional consistency.
- Distinguish blank "not supplied" from zero.

## CAD rules
- Never modify files in `00_ORIGINALES_NO_MODIFICAR`.
- Create a separate working copy for MEP design. Do not edit the original architecture DWG.
- Keep the six architectural REV02 PDFs as current geometric reference; do not extrapolate an unshown seventh level.
- Check INSUNITS/geometry before inserting blocks or XREFs. Never perform blind 39.37/0.0254 conversions.
- Use prior-year CAD/PDF examples only for graphical organization, layers, linetypes, annotation, plans and isometrics. Do not copy dimensions, lengths, pipe sizes, capacities, fixture counts or hydraulic design.
- Mark the 20 assumed showers with an explicit assumption note/layer; do not represent them as CAD-verified.
- Do not select pipe diameters or pump models before routing, lengths, fittings, materials, insulation and loads are documented.
- Keep AutoCAD MCP read-only for audit/export. Draw only in an authorized working copy.

## Code and automation
- Prefer reproducible Python scripts with tests.
- Do not install unverified dependencies globally.
- Do not execute destructive commands without explicit approval.
- Record assumptions, limitations and test results.
- Keep engineering decisions separate from software implementation decisions.

## Communication
Respond in Spanish. Use technical terminology accurately. Challenge unsupported assumptions. Report uncertainty explicitly. Never claim a calculation or CAD inspection is verified unless actually tested.
