import unittest

from moeralib.naming import NAME_MAX_LENGTH, NAME_WITH_GENERATION_MAX_LENGTH, is_node_name_length_valid


class NodeNameLengthTest(unittest.TestCase):

    def test_base_and_full_name_limits(self) -> None:
        name = 'a' * NAME_MAX_LENGTH
        full_name = name + '_' + '1' * (NAME_WITH_GENERATION_MAX_LENGTH - len(name) - 1)

        self.assertTrue(is_node_name_length_valid(''))
        self.assertTrue(is_node_name_length_valid(name))
        self.assertFalse(is_node_name_length_valid(name + 'a'))
        self.assertFalse(is_node_name_length_valid(name + 'a_0'))
        self.assertTrue(is_node_name_length_valid(full_name))
        self.assertFalse(is_node_name_length_valid(full_name + '1'))
        self.assertTrue(is_node_name_length_valid(name + '_1_2'))

    def test_counts_utf16_code_units(self) -> None:
        name = '😀' * 63 + 'a'

        self.assertTrue(is_node_name_length_valid(name))
        self.assertFalse(is_node_name_length_valid(name + 'a'))
        self.assertTrue(is_node_name_length_valid(name + '_1234567'))
        self.assertFalse(is_node_name_length_valid(name + '_123456😀'))
        self.assertTrue(is_node_name_length_valid('😀' * 63 + '\ud800'))


if __name__ == '__main__':
    unittest.main()
