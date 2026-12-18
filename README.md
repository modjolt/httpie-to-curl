# HTTPie, with curl commands to share

<!-- modjolt:generated start -->
<img src="images/modjolt-mark.png" alt="ModJolt" width="160">

**Official [ModJolt](https://github.com/modjolt/modjolt) mod.** ModJolt: you describe the feature you want in an app, Claude Code builds it, and ModJolt keeps it working when the app updates. Not endorsed by HTTPie.

![A terminal: http --curl PUT with a header and two JSON fields prints a curl command with the same method, headers and JSON body](images/http-curl.gif)

Add `--curl` to any HTTPie command, and it prints the same request as a curl command. Send that to anyone, whether they have HTTPie or not. For [HTTPie](https://github.com/httpie/cli) **3.2.4**.

[152 people asked for this](https://github.com/httpie/cli/issues/325), and the request has been open since March 2015 (counted on 2026-12-17).

**Try it now**, without installing anything, if you have [uv](https://docs.astral.sh/uv/):

```bash
uvx --from https://github.com/modjolt/httpie-to-curl/releases/download/v2/httpie-3.2.4+modjolt.1-py3-none-any.whl http --curl pie.dev/post name=Dana
```

**Install it** with uv, pipx or pip:

```bash
uv tool install --force https://github.com/modjolt/httpie-to-curl/releases/download/v2/httpie-3.2.4+modjolt.1-py3-none-any.whl
```

```bash
pipx install --force https://github.com/modjolt/httpie-to-curl/releases/download/v2/httpie-3.2.4+modjolt.1-py3-none-any.whl
```

```bash
pip install https://github.com/modjolt/httpie-to-curl/releases/download/v2/httpie-3.2.4+modjolt.1-py3-none-any.whl
```

Everything else is the HTTPie you know.

**Asked for in** [cli #325](https://github.com/httpie/cli/issues/325) ([our answer](https://github.com/httpie/cli/issues/325#issuecomment-7819158631)).

## Install

**Runs on macOS.** Not tried on Linux yet.

**1.** Once, in Claude Code:

```text
/plugin install modjolt --marketplace modjolt/modjolt
```

**2.** Paste:

```text
Give me httpie/cli with this exact mod: https://github.com/modjolt/httpie-to-curl/tree/5019ec3cf0641956c2c6243db2e21a6c2398e652/curl-command and nothing else. Use ModJolt from its Claude Code plugin; if ModJolt is not installed, stop and ask me to run /plugin install modjolt --marketplace modjolt/modjolt first. Use a fresh copy of the HTTPie version the mod names. Before the import, run modjolt config install 'uv venv -q --clear -p /usr/bin/python3 .apex/venv && uv pip install -q -p .apex/venv/bin/python -e .' in that copy. Show me what the mod changes and stop for my own approval before any third-party code runs. Then open the working app.
```

Nothing from the mod runs until you approve it in your own terminal. The link is pinned to commit `5019ec3cf0641956c2c6243db2e21a6c2398e652`.

## What it does and does not do

```text
$ http --curl PUT api.example.com/users/42 X-API-Key:demo name=Dana admin:=true
curl -X PUT http://api.example.com/users/42 \
  -H 'Accept: application/json, */*;q=0.5' \
  -H 'Content-Type: application/json' \
  -H 'X-API-Key: demo' \
  -d '{"name": "Dana", "admin": true}'
```

Nothing is sent. The command comes from the finished request, not from the text you typed, so these are in it too:

- **Logins.** Basic and digest logins become `-u`, a bearer token becomes a header. Saved [sessions](https://httpie.io/docs/cli/sessions) and `.netrc` are included, and the session file is not changed.
- **Forms and files.** `--form`, `--multipart` and `@file` become `-d`, `-F` and `--data-binary @file`.
- **The connection.** `--follow`, `--verify`, `--proxy`, `--timeout`, `--cert`, `--ssl`, `--output` and `--download`.
- **Your own defaults** from HTTPie's config file.

Quotes, spaces, `$`, new lines and non-English text are quoted so that the shell leaves them alone.

**Good to know.**

- The command can contain your password, token or cookies. HTTPie reminds you when it does. Read it before you send it.
- It is quoted for `sh`, `bash` and `zsh`, not for PowerShell or `cmd`.
- Options that only change how HTTPie prints the answer, such as `--headers` and `--pretty`, are left out.
- `--compress` cannot be combined with it. Logins from plugins are included only as far as they are headers.

**Tests.** 52 requests were sent twice, once by HTTPie and once by the curl command it printed, and the two were compared: method, address, headers and body. 50 were the same. The other two differ in a connection header: curl adds `Proxy-Connection` when it uses a proxy, and it does not send `Transfer-Encoding: chunked` when there is nothing to send. Headers each program writes for itself, such as `User-Agent`, and the random separator between form parts were not compared. HTTPie's own tests give the same results with and without the mod.

**Where the download comes from.** [A public workflow](https://github.com/modjolt/httpie-to-curl/blob/main/.github/workflows/release.yml) builds it from HTTPie's source and [the patch here](curl-command/patch.diff), and tries it on Linux, Windows and macOS before the release. `gh attestation verify <file> --repo modjolt/httpie-to-curl` shows where a file was built.

**Other ways to do this.** [curl2httpie](https://github.com/dcb9/curl2httpie) converts commands in both directions without changing HTTPie. It works from the text of the command, so it does not know your sessions and defaults. HTTPie's own desktop and web apps can export curl too.

To go back: `uv tool install --force httpie`, `pipx install --force httpie`, or `pip install --force-reinstall --no-deps httpie==3.2.4`.

**Create.** Ask Claude to extend this mod and keep these checks. That stays on your machine until you share it.

**Share.** A mod you publish is a community mod under your name. It is not an official ModJolt mod.

## Checks and the tested code

| | Application runtime | Check record |
|---|---|---|
| macOS | Native. | 2026-12-17, on a Mac. Code: HTTPie 3.2.4, mod tree `5019ec3cf0641956c2c6243db2e21a6c2398e652`. Evidence: `curl-command/images/http-curl.gif` in that tree. Checks: `curl-command`, `same-request` and `stock-unchanged`. |
| Linux | The app can run on Linux. | Not recorded. |

No Node.js requirement. Needs uv and Python 3. The download at the top needs no ModJolt; it was tried on Linux, Windows and an Intel Mac in GitHub Actions and on an Apple silicon Mac.

## Licence

Independent mod, not endorsed by HTTPie; the code change follows HTTPie's BSD-3-Clause licence ([UPSTREAM-LICENSE](curl-command/UPSTREAM-LICENSE)); this repository's own files (checks, docs) are MIT ([LICENSE](LICENSE)).

Made with [ModJolt](https://github.com/modjolt/modjolt). Make the feature. Keep the change. Share the feature, not the fork.
<!-- modjolt:generated end -->
