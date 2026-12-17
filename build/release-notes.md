Add `--curl` to any HTTPie command and it prints the same request as a curl command. Nothing is sent.

```bash
uv tool install --force https://github.com/modjolt/httpie-to-curl/releases/download/v2/httpie-3.2.4+modjolt.1-py3-none-any.whl
```

The same address works with `pipx install --force` and `pip install`. This is HTTPie 3.2.4 with one patch. What it does, its limits and the source are in the [README](https://github.com/modjolt/httpie-to-curl#readme).
