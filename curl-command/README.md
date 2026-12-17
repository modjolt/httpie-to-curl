<!-- modjolt:generated start -->

# httpie/cli: I want --curl to print any HTTPie request as a curl command I can send to…

**Author not named**

A community mod. Not reviewed by ModJolt. Not endorsed by cli.

I want --curl to print any HTTPie request as a curl command I can send to someone who does not have HTTPie

No evidence has been approved.

## Use

**1.** Once, in Claude Code:

```text
/plugin install modjolt --marketplace modjolt/modjolt
```

**2.** There is no link to paste. The request appears when the mod is published. Until then this copy is the mod.

To run it yourself: approve it in your own terminal, then `modjolt use`.

Nothing from the mod runs until you approve it in your own terminal. ModJolt is tested with Node.js 20, 22 and 24.

## Share

Nothing is sent until you approve a publish plan in your own terminal. The repository would be under your GitHub account. The description would not call it an official ModJolt mod.

## Where it runs, and what was checked

| | Application runtime | Check record |
|---|---|---|
| macOS | Native. The checks ran the app on the host. | Code: commit `2105caa49bae` (from tag `3.2.4`), mod content `4eb7f4484d52`. Environment: macOS 27.3 (Apple silicon), on the host. Checks: curl-command passed, same-request passed, stock-unchanged passed. Date: 2026-12-17. ModJolt 0.4.0-rc.6. |
| Linux | Not recorded. | Not recorded. |

ModJolt has not reviewed this mod. The author's own verification is not assumed: ModJolt runs every check again on your machine when you import it.

## What it does and does not do

It changes these files of httpie/cli at commit `2105caa49bae` (from tag `3.2.4`):

- `CHANGELOG.md`
- `docs/README.md`
- `extras/httpie-completion.fish`
- `extras/man/http.1`
- `extras/man/https.1`
- `httpie/cli/argparser.py`
- `httpie/cli/definition.py`
- `httpie/client.py`
- `httpie/core.py`
- `httpie/output/curl.py`
- `tests/test_curl.py`

| Check | What it shows | Command |
|---|---|---|
| `curl-command` | proof: failed without the mod, passed with it | `.apex/venv/bin/python "$MODJOLT_CHECKS/curl_command.py"` |
| `same-request` | proof: failed without the mod, passed with it | `.apex/venv/bin/python "$MODJOLT_CHECKS/same_request.py"` |
| `stock-unchanged` | guard: passed with and without the mod | `.apex/venv/bin/python "$MODJOLT_CHECKS/stock_unchanged.py"` |

Flagged by the automatic screen (shown again before you approve):

- names a new network address: github.com (CHANGELOG.md)
- names a new network address: curl.se (docs/README.md)
- names a new network address: pie.dev (docs/README.md)
- runs other programs or evaluates code (tests/test_curl.py)
- names a new network address: this-should.never-resolve (tests/test_curl.py)
- names a new network address: user (tests/test_curl.py)

It does not touch your existing copies of cli or their data: your agent fetches a fresh copy. Undo restores code, not data the app stored while the mod ran. A check proves the behaviour it tests, not that the code is safe.

**Safety.** Someone else's code. Its checks, dependency install and build then run in the operating system's sandbox and with no network (the dependency download alone reaches package hosts, pinned by the lock file, and runs nothing; the rest of the install and builds then run sandboxed without network). The app then runs with your own rights.

## Licence

- Upstream: [httpie/cli](https://github.com/httpie/cli), BSD; its licence file: [UPSTREAM-LICENSE](UPSTREAM-LICENSE) (`LICENSE`). The change follows the upstream licence.
- This repository's own files (checks, docs) are MIT ([LICENSE](LICENSE)), unless their creator says otherwise.
- Independent of the httpie/cli project. Licence notices stay if the credit below is removed.

<!-- modjolt:generated end -->

Made with [ModJolt](https://github.com/modjolt/modjolt). This line may be removed. The licence notice stays.
