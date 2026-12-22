# Command pieces: sources for the added table rows

Rows added to `commands/*.md` on 22 December 2026, so that the options in a "Read the command" line have a row. Pages read the same day.

| Row | Card | Source |
|---|---|---|
| `--plain` | declare / mapfile | <https://man7.org/linux/man-pages/man1/systemctl.1.html>: list instead of a tree, bullet circles omitted |
| `-xdev`, `-printf '%s\t%p\n'` | column / paste / numfmt | <https://man7.org/linux/man-pages/man1/find.1.html>: `-xdev` does not descend into other devices; `%s` is the size in bytes |
| `--app app` | opentelemetry-instrument | <https://flask.palletsprojects.com/en/stable/cli/>: `--app` says how to load the application |
| `-ano`, `-p tcp` | findstr / Get-Content | <https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/netstat>: `-a`, `-o` (process ID), `-p Protocol` |
| `-r` (jq) | terraform | <https://jqlang.org/manual/>: `--raw-output / -r` writes strings without JSON formatting |

The other added rows repeat what the same card or its sibling card already says (`sudo -E`, `sudo -u postgres`, `--format`, `-w '%{http_code}\n'`, `tail -5`, `head -20`).
