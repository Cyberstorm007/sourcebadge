# SourceBadge

Check a project for missing author comments without editing source files.

[Cyberstorm007](https://github.com/Cyberstorm007) · [MIT](LICENSE) · [Tests](https://github.com/Cyberstorm007/sourcebadge/actions/workflows/tests.yml)

## Run the example

Use Python 3.11 or newer. No external packages, accounts or network connections are needed after download.

```sh
git clone https://github.com/Cyberstorm007/sourcebadge.git
cd sourcebadge
python3 sourcebadge.py .
python3 -m unittest -v
```

Compare the output with [report.json](report.json).

## Interpretation

Run `python3 sourcebadge.py /path/to/project --mark "Team Delta"` to look for a custom attribution. Use an exact, standalone comment such as `# Team Delta` in Python or `// Team Delta` in JavaScript. The default mark is `Cyberstorm007 | github.com/Cyberstorm007`.

The scanner checks the first five lines within the first 8 KiB of each supported file. It accepts UTF-8 with or without a byte order mark. See PREFIX and SKIP in sourcebadge.py for the extension and directory lists. It skips file symlinks and common vendor folders. It does not parse language syntax or .gitignore files. Review the paths before sharing reports.

| Exit | Meaning |
| --- | --- |
| 0 | All checked files contain the mark |
| 1 | At least one mark is missing |
| 2 | Invalid input, unreadable paths or no supported files |

Use the exit code in continuous integration. The check is textual. It cannot prove identity, authorship or code integrity.

## Contributions

Open an issue with a minimal synthetic input, command and expected result. For code changes, add a regression test and run the example and test suite above. Preserve existing author credits.


## Leave third-party code untouched

Pass `--exclude 'third_party/*' --exclude 'generated/*.py'` to omit vendored or generated files from the check. Patterns match the complete relative POSIX path, are case sensitive and allow * to cross directory separators. No files are modified. If all supported files are excluded the command still exits 2.
