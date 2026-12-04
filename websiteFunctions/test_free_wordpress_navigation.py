"""Unpaid navigation goes to pricing instead of offering a free installer."""
import unittest
from pathlib import Path
try:
    from .test_wordpress_entitlements import load_wordpress_manager
except ImportError:
    from test_wordpress_entitlements import load_wordpress_manager


class PaidWordPressNavigationTests(unittest.TestCase):
    def test_create_and_existing_site_pages_redirect_unpaid_users(self):
        manager, _, services = load_wordpress_manager()
        services['ACLManager'].CheckForPremFeature.return_value = 0
        for name in ('WPCreate', 'wordpressInstall', 'WPHome'):
            with self.subTest(page=name):
                result = getattr(manager(domain='owned.example'), name)(userID=7)
                self.assertEqual(result.status_code, 302)
                self.assertEqual(result.url, 'pricing')
        services['httpProc'].assert_not_called()
        services['Administrator'].objects.get.assert_not_called()
        services['ApplicationInstaller'].assert_not_called()

    def test_website_page_exposes_management_links_for_installed_wordpress_sites(self):
        root = Path(__file__).resolve().parents[1]
        template = (root / 'websiteFunctions/templates/websiteFunctions/website.html').read_text()
        view = (root / 'websiteFunctions/website.py').read_text()

        self.assertIn("Data['wordpressSites'] = WPSites.objects.filter(", view)
        self.assertIn("{% url 'WPHome' %}?ID={{ wp_site.id }}", template)
        self.assertIn("{% url 'ListWPSites' %}", template)


if __name__ == '__main__':
    unittest.main()
