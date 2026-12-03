# Update the CyberPanel Community Fork

Use this procedure on a server that already has CyberPanel installed. It updates the panel in place and keeps the existing website directories, databases, and server configuration. It does not reinstall the operating system or remove hosted sites.

## Before updating

1. Create a CyberPanel backup and a database backup.
2. Confirm that the server has enough free disk space and can reach GitHub and the package repositories.
3. Run the update as root during a maintenance window. CyberPanel and related services may restart while the upgrade runs.

## Update command

```bash
sudo curl -fsSL https://raw.githubusercontent.com/mrsoutih-dev/cyberpanel-community-free/community-free-addons/communityPreUpgrade.sh -o /root/communityPreUpgrade.sh
sudo bash /root/communityPreUpgrade.sh
```

The updater checks for an existing installation, downloads the upgrade engine from this fork, and pins source downloads to the `community-free-addons` branch. It uses CyberPanel's existing in-place upgrade procedure to refresh panel files, Python requirements, and database migrations. It does not uninstall CyberPanel.

The first run installs `/usr/local/bin/cyberpanel-community-update`. For later updates, become root and run:

```bash
sudo cyberpanel-community-update
```

The official `preUpgrade.sh` and the generic CyberPanel Utility upgrade action target upstream CyberPanel. Use the command above when you want to remain on this community fork.

## Check the result

Review `/var/log/cyberpanel_upgrade_debug.log`. A successful run ends with **CyberPanel Upgraded**. If the updater reports failure, do not run the upstream updater afterward; resolve the reported issue and retry this community updater.

## Deploy an application

Open a website, then choose **App Deployment**. The GitHub option clones a public repository into `public_html/apps/<app-name>` without overwriting an existing folder. The resulting URL is `https://your-domain.example/apps/<app-name>/` after SSL is active.

For File Manager deployment, upload or extract a ready-to-serve static or PHP application into that same `apps/<app-name>` directory. The domain's File Manager and Git Deployment tools are linked from the App Deployment page.

This publisher does not run arbitrary build scripts or start Node.js or Python processes. Use a configured application runtime or Docker for those services. Private GitHub repositories are not accepted by the public-repository importer.
