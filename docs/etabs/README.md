# ETABS Integration Notes

The ETABS API integration should be implemented as allowlisted operations. AI output should never become arbitrary executable code.

Recommended operation flow:

1. Initialize model.
2. Set units.
3. Define materials.
4. Define sections.
5. Define stories and grid.
6. Create frame and shell objects.
7. Assign restraints and loads.
8. Define load cases and combinations.
9. Save model.
10. Run analysis.
11. Extract result tables.

The execution contract is defined in `docs/etabs/etabs-model-plan.md` and `packages/schemas/etabs-model-plan.schema.json`.
