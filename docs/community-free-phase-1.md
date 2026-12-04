# Community fork progress: Phase 1

Updated 4 December 2026.

This report covers the WordPress deployment and management work in the existing
CyberPanel fork. It does not describe the broader customer or administrator
panel as complete.

## Implemented in this phase

- Website settings now list WordPress installations attached to that website
  and link each one to the existing WordPress Manager screen. A link to the
  complete WordPress site list is also available.
- WordPress deployment status uses private, high-entropy numeric filenames so
  it remains compatible with CyberPanel's status endpoint without the former
  four-digit collision risk.
- The deployment worker now monitors the installation worker while it runs and
  reports progress from actual website creation and WordPress installation
  stages. Failures stop polling and return a stage message instead of leaving a
  stale percentage on screen.
- Completion returns links to the deployed site and its WordPress admin page.
- Apache Backend selection continues through the website-creation request.
  Apache sites receive a front-controller priority rule in `.htaccess`; the
  OpenLiteSpeed vhost's proxy configuration is left intact.
- WordPress install paths are resolved inside the selected document root and
  reject traversal and symbolic-link components. Installation is limited to an
  empty directory or one containing only `index.html`.
- Failed attempts remove databases whose creation was confirmed by the panel,
  plus new document-root entries created by that attempt, while preserving files
  that existed before it. If SQL provisioning fails partway through, its private
  database-provisioning journal is preserved for administrator review rather
  than deleting an unverified SQL namespace.
- Site-install and database-password commands are redacted from CyberPanel
  debug logging. Submitted credentials are also removed from install error
  messages.
- The WordPress CLI status endpoint reads status files directly and supports
  the new JSON format while retaining legacy text statuses used by other panel
  operations.
- The existing in-place community updater was checked: `communityPreUpgrade.sh`
  selects `community-free-addons`, `cyberpanel_upgrade.sh` fetches source from
  this fork, and `plogical/upgrade.py` clones the fork and checks out the
  selected branch. The updater code was reviewed, but an upgrade was not run
  against a live server.

## Verification status

The focused helper, navigation, Apache-entitlement, and WordPress-entitlement
tests run locally. Python compilation and `git diff --check` also run as part of
the implementation check.

The repository environment does not include the full CyberPanel runtime or a
configured web server, database, PHP-FPM, Apache backend, or certificate store.
Therefore live OpenLiteSpeed and Apache installs, database ownership on a real
server, browser rendering, and valid-certificate behavior still require an
integration run on a CyberPanel host. This commit must not be treated as proof
that those server-level paths were exercised here.

## Remaining work

- Confirm that the deployed updater pulls this fork branch so the WordPress
  manager and deployment fixes survive panel upgrades by running it on a
  backed-up test server.
- Run integration installs with OpenLiteSpeed and Apache Backend enabled,
  including a failure-injection run and a valid/expired TLS certificate pair.
- Check WordPress Manager access for customer, reseller, and administrator
  accounts on a configured panel.
- Phases 2 through 5 from the hosting-panel plan have not started. Dashboard,
  DNS, file manager, mail, databases, security, metrics, package permissions,
  reseller, and administrator work remain open unless separately implemented
  elsewhere in this repository.
