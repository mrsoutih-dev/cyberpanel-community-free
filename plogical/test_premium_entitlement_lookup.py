"""Exercise the community fork's local source-feature allowlist."""
import ast
from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]
SOURCE_FEATURES = (
    'community:apache-manager',
    'community:backup-v2',
    'community:backup-retention',
    'community:docker-manager',
    'community:email-debugger',
    'community:email-limits',
    'community:mysql-manager',
    'community:resource-limits',
    'community:root-file-manager',
    'community:security-tools',
    'community:ssl-v2',
    'community:web-terminal',
    'community:wordpress-manager',
)


def load_lookup():
    path = ROOT / 'plogical/acl.py'
    tree = ast.parse(path.read_text())
    owner = next(node for node in tree.body
                 if isinstance(node, ast.ClassDef) and node.name == 'ACLManager')
    members = [node for node in owner.body
               if isinstance(node, ast.FunctionDef)
               and node.name == 'CheckForPremFeature']
    members.extend(node for node in owner.body
                   if isinstance(node, ast.Assign)
                   and any(isinstance(target, ast.Name)
                           and target.id == 'COMMUNITY_FEATURE_ENTITLEMENTS'
                           for target in node.targets))
    owner.body = members
    module = ast.Module(body=[owner], type_ignores=[])
    namespace = {}
    exec(compile(module, str(path), 'exec'), namespace)
    return namespace['ACLManager']


class PremiumEntitlementLookupTests(unittest.TestCase):
    def setUp(self):
        self.manager = load_lookup()

    def test_source_included_features_are_enabled(self):
        for feature in SOURCE_FEATURES:
            with self.subTest(feature=feature):
                result = self.manager.CheckForPremFeature(feature)
                self.assertIs(type(result), int)
                self.assertEqual(result, 1)

    def test_generic_legacy_and_unknown_keys_are_denied(self):
        for feature in ('all', 'backups-retention', 'wp-manager', 'email-debugger',
                        'Filemanager', 'roundcube', 'unknown-feature', None, True, 1):
            with self.subTest(feature=feature):
                result = self.manager.CheckForPremFeature(feature)
                self.assertIs(type(result), int)
                self.assertEqual(result, 0)


if __name__ == '__main__':
    unittest.main()
