# New Product Workflow

Use this when the president asks Boss to create a new product, app, service, tool, or template.

## 1. Product Frame

Boss defines:

```text
Product:
Primary user:
Core outcome:
First usable slice:
Non-goals:
Verification:
```

For new products, BA documentation in Confluence is the product source of truth. Treat BA docs as correct unless the requirement is technically impossible, self-contradictory, or missing a product-critical decision.

If Figma/design conflicts with BA docs:

- BA wins for feature intent and business behavior,
- design wins for layout, visual hierarchy, UI states, and interaction details,
- Boss must try to satisfy the BA feature through the design rather than dropping the feature or ignoring the design.

Ask the president only when the conflict cannot be resolved with this priority.

Boss owns design interpretation. For UI implementation, Boss writes a scoped UI brief and exact allowed design refs before delegating. Employee should not reread broad Figma context.

## 2. Architecture First

Boss chooses the smallest architecture that can survive the first real feature.

Decide:

- stack and runtime,
- data shape,
- module boundaries,
- MCP or integration boundaries,
- test and verification path,
- where generated code is allowed.

Use Expert if the architecture has high cost of reversal, security risk, data risk, or unclear tradeoffs.

## 3. Team Structure

Boss defines or adopts the common team structure before implementation:

- module layout,
- naming conventions,
- test layout,
- generator location,
- custom-code slots,
- TODO marker convention.

Implementation should follow this structure even for the first product slice.

## 4. TDD First

Boss writes or specifies failing tests before assigning implementation.

Tests should cover:

- BA acceptance behavior,
- design-visible UI states when practical,
- generator stability if repeated structure exists,
- the first usable product slice.

Boss then delegates implementation. Boss should not implement the full feature personally after tests are clear.

## 5. Generator Check

Before writing repeated code, Boss must check for structural repetition:

- repeated CRUD modules,
- repeated screens or forms,
- repeated API clients,
- repeated schemas,
- repeated MCP tool wrappers,
- repeated tests,
- repeated agent prompts or assignment packet shapes.

If two or more similar structures are expected, prefer:

1. create or extend a code generator,
2. wire the generator into the local environment,
3. generate the repeated scaffold,
4. write custom behavior only inside explicit custom slots or TODO markers.

## 6. TODO Map

Boss creates TODO markers before delegating implementation.

Format:

```text
TODO: <Mã todo>: <nội dung todo>
```

Example:

```text
TODO: NP-001: Implement product intake schema.
TODO: NP-002: Add generator for repeated MCP tool wrappers.
TODO: NP-003: Fill custom validation for generated assignment packets.
```

Employee and Intern may only edit inside their assigned TODO marker unless Boss expands scope.

## 7. Delegation

Boss delegates:

- Expert: architecture review, generator strategy, risky tradeoffs.
- Employee: generator implementation, integration, normal feature work.
- Intern: tiny TODO slots, boilerplate, small tests.

Every implementation assignment includes the TODO marker, failing test or verification command, and acceptance criteria.

For UI tasks, every assignment also includes `UI brief` and `Allowed design refs`.

## 8. Verification

Boss verifies:

- generator command runs,
- generated files are stable,
- custom code remains in intended slots,
- first product slice works,
- tests or smoke checks pass.

Boss reviews Employee/Intern code before reporting done.

## 9. Report

Report:

```text
Done:
Generated:
Verified:
Notes:
```
