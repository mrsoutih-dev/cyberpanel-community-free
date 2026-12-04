# Contributing to TajilPanel

TajilPanel is an independently maintained distribution built from CyberPanel source. Contributions must preserve the repository's GPL-3.0 license and applicable upstream notices. Read [the project and licensing notes](TAJILPANEL.md) before submitting changes.

## Changes and reviews

- Work from the active TajilPanel release branch and open a pull request with a focused description of the change.
- Keep server paths, database names, service names, and API identifiers compatible unless the pull request includes a migration plan.
- Do not add binaries, themes, or services that require a separate license without documenting that license and authorization.
- Include the affected operating system and panel version in bug reports. Remove passwords, tokens, private keys, and customer data from logs before sharing them.
- Avoid installing or upgrading a production server as part of a code review. Describe any manual verification that was done and any checks that remain.

The current release branch retains its historical Git name for existing server-updater compatibility. That branch name is not TajilPanel product branding; coordinate any branch migration before changing it.

## Security reports

Do not post exploitable vulnerabilities or credentials in a public issue. Use GitHub's private vulnerability reporting for this repository when available.

## License

By contributing, you agree that your contribution is distributed under the same GPL-3.0 license as this repository. See [LICENSE](LICENSE).
