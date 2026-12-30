"""Check service arguments only. The desktop window exercises the original closures."""
from pathlib import Path
import sys
import unittest
from unittest.mock import Mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'tools'))
from welcome_entry import original_operations


class RecordingRealm:
    def core(self, name, *values):
        if name == 'jsUndefined':
            return None
        if name == 'jsTypeof':
            return 'string' if isinstance(values[0], str) else 'other'
        if name in ('jsString','jsToString','jsBoolean'):
            return values[0]
        raise AssertionError(name)

    def callback(self, _name, _arity, action):
        return action

    def invoke(self, *args, **kwargs):
        self.selection = args[:3], kwargs
        return args[3:]

    object = staticmethod(dict)
    array = staticmethod(list)


class ParentReferences(unittest.TestCase):
    def test_parent_routes_only_the_original_service_calls(self):
        realm = RecordingRealm()
        backend, enter = Mock(), Mock()
        argv = ['app','--credentials-reset']
        args = original_operations(realm, backend, enter, argv)
        self.assertEqual(realm.selection, (('harness._translated', 'bindings/window.ts',
                                             'originalWindowOperations'), {'role':'main'}))
        client, parent, transition, *_, process = args
        self.assertEqual(process, {'argv':argv})
        self.assertIs(client, parent['host'])
        backend.save.assert_not_called()
        for result in [False, True]:
            backend.save.return_value = result
            self.assertEqual(client['save']('sample'), {'ok':result})
            backend.save.assert_called_with('sample')
        enter.assert_not_called()
        transition()
        enter.assert_called_once_with()
        with self.assertRaises(TypeError):
            client['save'](None)

    def test_unavailable_host_is_left_undefined(self):
        enter = Mock()
        client, parent, *_ = original_operations(RecordingRealm(), None, enter, [])
        self.assertIsNone(client)
        self.assertIsNone(parent['host'])
        enter.assert_not_called()


if __name__=='__main__':
    unittest.main()
