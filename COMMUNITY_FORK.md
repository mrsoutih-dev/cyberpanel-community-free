# CyberPanel GPL Community Fork

This is an unofficial community fork of the public CyberPanel source repository. It retains the upstream GPLv3 license and attribution.

## What this fork changes

The upstream `ACLManager.CheckForPremFeature()` method now reports a fixed allowlist of source-included features as available without contacting the upstream add-on entitlement service. This fork uses namespaced `community:` keys for those features; generic keys such as `all` and unknown add-on keys are denied.

The allowlist covers the modules present in this repository: WordPress Manager, Backup V2, Google Drive backup retention, SSL V2, Root File Manager, Email Debugger and Rspamd, Apache Manager, Docker Manager, MySQL Manager, Email Limits, resource limits, SSH security tools, and Web Terminal. The source paths that previously contacted the add-on service directly now use these same explicit community keys.

The change is limited to the commercial entitlement lookup. Existing authentication, user ACL, site ownership, request validation, and filesystem checks in feature handlers are left intact.

## What this fork does not provide

This change does not include or license separate proprietary products, binaries, or hosted services. In particular, it does not unlock LiteSpeed Web Server Enterprise, the separately distributed CyberPanel `.htaccess` module, Roundcube integration, paid cloud services, or any add-on whose implementation is not present in this repository. Those products remain subject to their own licenses and terms.

## Attribution

The upstream project is [usmannasir/cyberpanel](https://github.com/usmannasir/cyberpanel). The repository's `LICENSE` file applies to this fork. Keep the license and upstream copyright notices when redistributing modified copies, and mark your changes clearly.
