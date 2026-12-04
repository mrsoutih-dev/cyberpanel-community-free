import unittest
from unittest import mock

from plogical.processUtilities import ProcessUtilities


class SensitiveCommandLoggingTests(unittest.TestCase):
    @mock.patch('plogical.processUtilities.getpass.getuser', return_value='root')
    @mock.patch('plogical.processUtilities.os.path.exists', return_value=True)
    @mock.patch('plogical.processUtilities.logging.writeToFile')
    @mock.patch('plogical.processUtilities.subprocess.Popen')
    def test_sensitive_commands_are_not_written_to_debug_log(
            self, popen, write_log, _exists, _get_user):
        popen.return_value.returncode = 0
        popen.return_value.communicate.return_value = ('Success: configured', None)

        result = ProcessUtilities.outputExecutioner(
            'wp config create --dbpass=super-secret',
            user='siteuser',
            retRequired=True,
            sensitive=True,
        )

        self.assertEqual((1, 'Success: configured'), result)
        logged = '\n'.join(str(call.args[0]) for call in write_log.call_args_list)
        self.assertIn('[sensitive command redacted]', logged)
        self.assertNotIn('super-secret', logged)


if __name__ == '__main__':
    unittest.main()
