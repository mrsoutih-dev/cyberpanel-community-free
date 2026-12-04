# TajilPanel

TajilPanel is a hosting control panel distribution maintained under the TajilPanel name. It is built from the CyberPanel project and includes TajilPanel interface, deployment, and maintenance changes.

## Product and licensing

TajilPanel is a product name, not a statement that the software must be offered at no charge. Hosting, support, installation, and separately developed services or add-ons may be sold under their own terms.

The source in this repository remains licensed under GPL-3.0. Rebranding, interface changes, and commercial pricing do not replace that license. When redistributing covered source or binaries, follow the license and preserve applicable copyright and attribution notices. See [TAJILPANEL.md](TAJILPANEL.md) and [LICENSE](LICENSE). Third-party software and services keep their own licenses.

TajilPanel is an independent distribution and is not endorsed by or affiliated with the CyberPanel project.

## Panel capabilities

This source includes website and domain management, SSL, PHP management, databases, DNS, email, backups, file management, a web terminal, WordPress tools, and application deployment from public GitHub repositories or uploaded files. Available features depend on the server platform and separately licensed components.

## Upgrade an existing server

The current updater is for an existing compatible installation. It updates the panel in place and does not provide a fresh server installer.

~~~bash
sudo curl -fsSL https://raw.githubusercontent.com/mrsoutih-dev/tajilpanel/community-free-addons/tajilpanel-update.sh -o /root/tajilpanel-update.sh
sudo bash /root/tajilpanel-update.sh
~~~

After the first run, update later with:

~~~bash
sudo tajilpanel-update
~~~

The previous command name, cyberpanel-community-update, remains as a compatibility alias. Review the [upgrade guide](guides/TAJILPANEL_UPGRADE.md) before updating a production server. Create panel and database backups first; services may restart during an update.

## Deploy applications

Use the App Deployment page to publish a public GitHub repository, or upload/extract a ready-to-serve static or PHP application with File Manager. The current publisher does not run arbitrary build scripts or start Node.js and Python processes; those require a configured runtime or container.

## Project files

- [TajilPanel project and licensing notes](TAJILPANEL.md)
- [Upgrade guide](guides/TAJILPANEL_UPGRADE.md)
- [Changelog](CHANGELOG.md)
- [Guides index](guides/INDEX.md)
- [Upstream CyberPanel source](https://github.com/usmannasir/cyberpanel)
