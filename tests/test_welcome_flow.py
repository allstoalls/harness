from io import BytesIO
import json
from pathlib import Path
import struct
import sys
from types import SimpleNamespace
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'tools'))
from check_welcome_flow import compare_frame, exercise_activation, first_difference, read_frame


class WelcomeComparison(unittest.TestCase):
    def test_window_focus_does_not_move_the_secure_selection(self):
        def emit(active, field=1, paint=True):
            styles = [dict(name='border-color',value='red')] if active and paint else []
            node = dict(attributes=dict(id='key-input'),styles=styles)
            frame = dict(focus=dict(node=field,active=active),nodes=[{},node])
            return b'T2_BROWSER_FRAME ' + json.dumps(frame).encode() + b'\n'
        def transport(payload):
            return SimpleNamespace(stdin=BytesIO(),stdout=BytesIO(payload))
        child = transport(emit(True)+emit(False))
        self.assertEqual(exercise_activation(child,2,1),4)
        self.assertEqual(struct.unpack('<6I',child.stdin.getvalue()),
                         (1,0x7ffffffe,2,0x7fffffff,3,0x7ffffffe))
        with self.assertRaisesRegex(ValueError,'Logical input focus'):
            exercise_activation(transport(emit(True,-1)),2,1)
        with self.assertRaisesRegex(ValueError,'active border'):
            exercise_activation(transport(emit(True,paint=False)+emit(False)),2,1)

    def test_intermediate_frames_guard_transitions_and_password_values(self):
        route = b'PCC_DOCUMENT_NEXT\n'
        frame = b'T2_BROWSER_FRAME {}\n'
        self.assertEqual(read_frame(BytesIO(route+frame),4,True),({},1))
        for data, allowed in ((route+frame,False),(route+route+frame, True)):
            with self.assertRaisesRegex(ValueError,'transition'):
                read_frame(BytesIO(data),4,allowed)
        with self.assertRaisesRegex(ValueError,'Unmasked'):
            read_frame(BytesIO(b'T2_BROWSER_FRAME "fixture-value-only"\n'),3)

    @staticmethod
    def frame(delay, width=16):
        style = f'width: {width}px; --dsh-state-dot-phase: {delay}ms;'
        props = {'class':'spinner welcome-loading', 'style':style, 'data-state':'ongoing'}
        return dict(tag='span', attributes=props, children=[])

    def test_record_both_clocks_and_compare_every_other_byte(self):
        reference = self.frame('-1432.2')
        self.assertTrue(compare_frame(reference, reference, 1)['exact_dom'])
        self.assertEqual(compare_frame(self.frame(0), reference, 2),
                         dict(exact_dom=False, phase_ms=0, reference_phase_ms=-1432.2))
        with self.assertRaisesRegex(ValueError, 'root.attributes.style'):
            compare_frame(self.frame(-1, 14), reference, 3)
        for delay in [-1500, 1, 'NaN', '0ms; --dsh-state-dot-phase: -1']:
            with self.assertRaisesRegex(ValueError, 'loader'):
                compare_frame(self.frame(delay), reference, 1)
        extra = self.frame(0)
        extra['children'].append(self.frame(0))
        with self.assertRaisesRegex(ValueError, 'one running'):
            compare_frame(extra,reference,1)

    def test_observe_structure_without_printing_values(self):
        def tree(*children, tag='input', **attributes):
            return dict(tag=tag, children=list(children), attributes=attributes)

        self.assertIsNone(first_difference(tree('hello'), tree('hello')))
        for left, right, path in [
            (tree('private'), tree(''), 'children[0].text'),
            (tree('private'), tree(tree()), 'children[0].kind'),
            (tree(tree(value='private')), tree(tree(value='')), 'children[0].attributes.value'),
            (tree(hidden=''), tree(), 'attributes.hidden'),
            (tree(), tree('private'), 'children.length'),
            (tree(tag='div'), tree(), 'tag'),
        ]:
            with self.subTest(path=path):
                self.assertEqual(first_difference(left, right), 'root.' + path)


if __name__ == '__main__':
    unittest.main()
