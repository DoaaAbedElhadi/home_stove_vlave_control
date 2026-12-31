# Stove valve project rules

Stated by Doaa on 2026-12-30. These apply to this Project.

## Saved rules

1. Push all project work to GitHub and auto-merge it. This includes the code, the handoff notes, and the plans. Do not push chat files.
2. Write every important step in handoff files, so the next session can continue from them.
3. Keep the code clear, and document it well.
4. Keep a map from each test to the git commit that was tested. Do not keep a full copy of the code for every test. Push that map to git, with a short status summary, as the regression record.
5. Commit and push every change before testing it as a release. Temporary tests, and tests before a release, do not need a recovery copy.
6. The controller is off the heating system, so tests may run on it. Use room temperature, or cold or hot water that Doaa brings. Check the water temperature with another thermometer.
7. Each handoff must say what changed, the pin names, and how to test.
8. Keep the recovered board code in GitHub as the initial code and the initial commit.
9. Test everything, and confirm that everything works before treating it as done.
10. Use a fixed script when the same check or action can be repeated. Do not rely on a one-off manual step when a script can do it.
11. After a saved board-code change, copy the new files onto the pyboard without asking again. Keep a backup of the board files first.
12. Keep the pyboard storage as clean as we can. Remove unused files. Keep the code clean. Copy only relevant files. The board has small space.
13. Use deterministic scripts for copy, for testing, and wherever we can use them.
