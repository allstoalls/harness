from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'tools'))
from check_welcome_flow import compare_frame, first_difference


class WelcomeComparison(unittest.TestCase):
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
