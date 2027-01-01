# DECISIONS

- 2027-01-01: public repository, GPL-3.0, starting with one Python test workflow.
- 2027-01-01: fixed tags per release (`v1.0.0`), `v1` moves to the latest compatible one.
- 2027-01-01: optional `pytest-version` input. Empty keeps `unittest`; set, that pytest version is
  installed and run.
- 2027-01-01: optional `working-directory`, `test-directory`, `pip-install` and
  `playwright-browsers` inputs (`v1.2.0`), needed by callers with subfolders or dependencies.
  Values reach the shell through environment variables. Defaults keep the `v1.1.0` behaviour.
- 2027-01-01: separate `lua-test.yml` (`v1.3.0`): LuaJIT, as Windower uses Lua 5.1, and no inputs.
  No test files fails the run.
- 2027-01-01: `userscript-check.yml` (`v1.4.0`) parses `*.user.js` and requires `@version`; no
  package installs, scripts never run. Version bumps are not checked.
- 2027-01-01: `shell-check.yml` (`v1.5.0`) runs `-n` and ShellCheck at error severity on `sh`,
  `bash` and `dash` scripts, found by shebang or `.sh`/`.bash` extension; `gradlew` is skipped.
  No inputs, scripts never run. No scripts fails the run.
