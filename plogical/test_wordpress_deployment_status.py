import os
import re
import tempfile
import unittest

from plogical.wordpressInstallerUtilities import (
    build_wordpress_install_path,
    cleanup_wordpress_install_path,
    create_wordpress_status_file,
    parse_wordpress_status,
    redact_wordpress_error,
    wordpress_certificate_is_current,
    wordpress_directory_allows_install,
    write_wordpress_status,
)


class WordPressDeploymentStatusTests(unittest.TestCase):
    @staticmethod
    def read_status(status_path):
        with open(status_path, encoding='utf-8') as status_file:
            return status_file.read()

    def test_status_files_are_unique_private_and_legacy_compatible(self):
        with tempfile.TemporaryDirectory() as directory:
            first = create_wordpress_status_file(directory)
            second = create_wordpress_status_file(directory)

            self.assertNotEqual(first, second)
            self.assertRegex(os.path.basename(first), re.compile(r'^\d+$'))
            self.assertEqual(0o600, os.stat(first).st_mode & 0o777)
            self.assertEqual('running', parse_wordpress_status(self.read_status(first))['state'])

    def test_status_updates_are_atomic_json_and_progress_is_bounded(self):
        with tempfile.TemporaryDirectory() as directory:
            status_path = create_wordpress_status_file(directory)

            write_wordpress_status(
                status_path, 'running', 140, 'Installing core',
            )
            running = parse_wordpress_status(self.read_status(status_path))
            self.assertEqual(100, running['progress'])
            self.assertEqual('Installing core', running['message'])

            write_wordpress_status(
                status_path, 'success', 100, 'Done',
                site_url='https://example.test',
                admin_url='https://example.test/wp-admin/',
            )
            finished = parse_wordpress_status(self.read_status(status_path))
            self.assertEqual('success', finished['state'])
            self.assertEqual('https://example.test/wp-admin/', finished['admin_url'])

    def test_parser_leaves_legacy_status_lines_for_the_existing_endpoint(self):
        self.assertIsNone(parse_wordpress_status('Downloading WordPress Core,30'))
        self.assertIsNone(parse_wordpress_status('Successfully Installed. [200]'))

    def test_errors_redact_credentials_before_returning_them(self):
        message = redact_wordpress_error(
            'Could not log in with AdminPass123 and DbPass456',
            'AdminPass123', 'DbPass456',
        )
        self.assertNotIn('AdminPass123', message)
        self.assertNotIn('DbPass456', message)
        self.assertIn('[redacted]', message)

    def test_install_path_rejects_traversal_and_absolute_paths(self):
        with tempfile.TemporaryDirectory() as directory:
            self.assertEqual(
                os.path.join(directory, 'shop') + '/',
                build_wordpress_install_path(directory, 'shop'),
            )
            for unsafe in ('../outside', 'shop/../../outside', '/etc', 'shop\\outside'):
                with self.subTest(path=unsafe), self.assertRaises(ValueError):
                    build_wordpress_install_path(directory, unsafe)

    def test_install_path_rejects_symlink_components(self):
        with tempfile.TemporaryDirectory() as directory, tempfile.TemporaryDirectory() as outside:
            os.symlink(outside, os.path.join(directory, 'linked'))
            with self.assertRaisesRegex(ValueError, 'symbolic links'):
                build_wordpress_install_path(directory, 'linked')

    def test_install_directory_allows_only_empty_or_default_placeholder(self):
        with tempfile.TemporaryDirectory() as directory:
            self.assertTrue(wordpress_directory_allows_install(directory))
            with open(os.path.join(directory, 'index.html'), 'w', encoding='utf-8') as page:
                page.write('Default placeholder')
            self.assertTrue(wordpress_directory_allows_install(directory))
            with open(os.path.join(directory, 'wp-config.php'), 'w', encoding='utf-8') as config:
                config.write('Existing installation')
            self.assertFalse(wordpress_directory_allows_install(directory))

    def test_failed_root_install_preserves_preexisting_files_and_removes_new_files(self):
        with tempfile.TemporaryDirectory() as document_root:
            placeholder = os.path.join(document_root, 'index.html')
            with open(placeholder, 'w', encoding='utf-8') as page:
                page.write('Existing placeholder')
            with open(os.path.join(document_root, 'wp-config.php'), 'w', encoding='utf-8') as config:
                config.write('Created by failed install')
            os.mkdir(os.path.join(document_root, 'wp-admin'))

            cleanup_wordpress_install_path(
                document_root, document_root + '/', {'index.html'}, [],
            )

            self.assertEqual(['index.html'], os.listdir(document_root))
            with open(placeholder, encoding='utf-8') as page:
                self.assertEqual('Existing placeholder', page.read())

    def test_failed_nested_install_removes_its_new_directories(self):
        with tempfile.TemporaryDirectory() as document_root:
            app_root = os.path.join(document_root, 'apps')
            install_path = os.path.join(app_root, 'shop')
            os.makedirs(install_path)
            with open(os.path.join(install_path, 'index.php'), 'w', encoding='utf-8') as entry:
                entry.write('Created by failed install')

            cleanup_wordpress_install_path(
                document_root, install_path + '/', set(),
                [install_path, app_root],
            )

            self.assertEqual([], os.listdir(document_root))

    def test_missing_or_invalid_certificate_does_not_enable_https(self):
        with tempfile.TemporaryDirectory() as directory:
            self.assertFalse(wordpress_certificate_is_current(
                os.path.join(directory, 'missing.pem')
            ))


if __name__ == '__main__':
    unittest.main()
