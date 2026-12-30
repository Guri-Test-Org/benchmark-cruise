import unittest
from collections import UserDict
from types import MappingProxyType

from feature_overrides import overlay


class MappingContract(unittest.TestCase):
    def test_wrapped_override_removes_key_and_preserves_defaults(self):
        defaults = {'a': {'x': 1, 'y': 2}}
        override = {'a': UserDict({'x': None})}
        self.assertEqual(overlay(defaults, override), {'a': {'y': 2}})
        self.assertEqual(defaults, {'a': {'x': 1, 'y': 2}})
        self.assertEqual(override['a'], {'x': None})

    def test_readonly_mappings_merge_and_new_objects_remove_keys(self):
        defaults = {'a': MappingProxyType({'x': 1, 'y': 2})}
        override = {
            'a': MappingProxyType({'x': None}),
            'new': UserDict({'gone': None, 'kept': 3}),
        }
        self.assertEqual(overlay(defaults, override),
                         {'a': {'y': 2}, 'new': {'kept': 3}})

    def test_lists_replace_and_contain_independent_mapping_values(self):
        nested = {'x': [1]}
        defaults = {'a': [0], 'unchanged': [MappingProxyType(nested)]}
        replacement = [MappingProxyType(nested)]
        result = overlay(defaults, {'a': replacement})
        result['a'][0]['x'].append(2)
        result['unchanged'][0]['x'].append(3)
        self.assertEqual(nested, {'x': [1]})
        self.assertEqual(result['a'], [{'x': [1, 2]}])
        self.assertEqual(result['unchanged'], [{'x': [1, 3]}])
