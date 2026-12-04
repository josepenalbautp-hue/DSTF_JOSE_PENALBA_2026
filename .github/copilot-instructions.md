# COPILOT INSTRUCTIONS — DSTF JOSE PENALBA 2026

## Project context

This repository contains an academic engineering project for the course Diseño de Sistemas Térmicos y Fluídicos.

The immediate engineering priority is the plumbing calculation memorandum:

- Sanitary drainage.
- Cold potable water supply.

The active master workbook is:

`03_ENGINEERING_CALCULATIONS/00_PLUMBING_MASTER/MEMORIA_PLOMERIA_SANITARIO_POTABLE_REV00.xlsx`

## Engineering rules

1. Never invent architectural quantities, fixture counts, floor levels, pipe lengths, elevations, or design conditions.
2. Keep sanitary drainage fixture units (UD) separate from cold-water fixture units (UA).
3. Do not mix the sanitary Hunter table from DSTF-01 with the adjusted potable-water Hunter table from DSTF-03-04.
4. Use the course PDFs as the primary academic reference. Preserve the original values and identify discrepancies instead of silently correcting them.
5. Do not assume six sanitary stacks or six water risers. Their number must follow the verified architectural distribution and hydraulic calculations.
6. Do not assume that every floor is identical.
7. Do not include hot water recirculation in the current plumbing workbook scope unless explicitly requested.

## Workbook rules

- Preserve the original workbook structure unless a change is approved.
- Never overwrite the master workbook during QA.
- Use a separate copy for formula testing.
- Identify sheet names, cell addresses, formulas, units, input cells, and output cells.
- Check formula consistency, missing references, range limits, lookup logic, unit conversions, and error handling.
- Do not replace formulas with hardcoded results.
- Do not use invented fixture counts as actual project data.
- If sample data is required, label it clearly as synthetic test data and keep it out of the master workbook.

## CAD rules

- Never modify files in `00_ORIGINALES_NO_MODIFICAR`.
- Never delete, move, or create entities in the project DWG without explicit approval.
- Use `01_CAD/99_MCP_SANDBOX` for experimental CAD work.
- Treat the historical BAK and previous audits as historical references, not as evidence of the current DWG.

## Code and automation

- Prefer Python scripts with clear comments and reproducible tests.
- Do not install unverified dependencies globally.
- Do not execute destructive commands without explicit approval.
- Record assumptions, limitations, and test results.
- Keep engineering decisions separate from software implementation decisions.

## Communication

Respond in Spanish.
Use technical terminology accurately.
Challenge unsupported assumptions.
Report uncertainty explicitly.
Do not claim that a calculation or CAD inspection is verified unless it has actually been tested.