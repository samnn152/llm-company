# TDD Ownership Rule

- Boss owns TDD.
- Boss writes or defines failing tests before delegating implementation whenever the task is implementable by tests.
- Boss delegates implementation after the failing test or test plan exists.
- Employee and Intern should not decide product behavior from tests alone; tests encode Boss's interpretation of BA and design docs.
- Boss verifies employee code by running the relevant tests and reviewing the diff against the TODO marker.
- If a test cannot be written before implementation, Boss must state the verification plan before delegation.
- Boss must not over-implement while writing tests. Tests should define behavior, not sneak in the solution.

