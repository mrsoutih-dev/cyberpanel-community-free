# Update TajilPanel on an existing server

Use this procedure to move an existing compatible panel installation to the TajilPanel release branch. The updater runs the panel's in-place upgrade process and does not uninstall the panel or remove hosted site directories.

## Before updating

1. Back up the panel and databases.
2. Confirm free disk space and access to GitHub and package repositories.
3. Run as root during a maintenance window. Panel and web services can restart.

## First update

~~~bash
sudo curl -fsSL https://raw.githubusercontent.com/mrsoutih-dev/tajilpanel/community-free-addons/tajilpanel-update.sh -o /root/tajilpanel-update.sh
sudo bash /root/tajilpanel-update.sh
~~~

The updater selects the maintained TajilPanel source branch and refreshes panel files, Python dependencies, and database migrations through the existing in-place upgrade procedure. It installs the command below for later updates and keeps the former command name as an alias for compatibility with existing servers.

~~~bash
sudo tajilpanel-update
~~~

Do not use the upstream updater if you want to remain on the TajilPanel release branch.

## Check the result

Review /var/log/cyberpanel_upgrade_debug.log and confirm the updater reports success. If the upgrade fails, stop and resolve the logged failure before retrying. Do not assume a failed run completed all source, dependency, or database steps.

## Deploy an application

Open a website and choose **App Deployment**. The GitHub option imports public repositories into public_html/apps/<app-name> without overwriting an existing folder. The File Manager option supports uploading or extracting ready-to-serve static or PHP applications in that directory.

This publisher does not run arbitrary build scripts or start Node.js or Python services. Use a configured application runtime or Docker for those. Private GitHub repositories are not accepted by the public repository importer.
