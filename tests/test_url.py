import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from app import normalize_url

BV = 'BV1xx411c7mD'
VIDEO = 'https://www.bilibili.com/video/' + BV


class NormalizeUrlTests(unittest.TestCase):
    def check(self, cases):
        for value, expected in cases.items():
            with self.subTest(value=value):
                self.assertEqual(normalize_url(value), expected)

    def test_links_and_bv_number(self):
        self.check({
            BV: VIDEO,
            f'  {VIDEO}  ': VIDEO,
            f'https://m.bilibili.com/video/{BV}': VIDEO,
            f'{VIDEO}/?p=2&vd_source=abc': f'{VIDEO}/?p=2',
            f'{VIDEO}?p=1': VIDEO,
            'https://b23.tv/AbC123': 'https://b23.tv/AbC123',
        })

    def test_text_directly_after_link(self):
        self.check({
            'https://b23.tv/AbC123超好听': 'https://b23.tv/AbC123',
            '【标题】https://b23.tv/AbC123】': 'https://b23.tv/AbC123',
            'https://b23.tv/AbC123, nice': 'https://b23.tv/AbC123',
            f'{VIDEO}超好听': VIDEO,
            f'{VIDEO}！': VIDEO,
            f'{VIDEO}?p=3这一集': f'{VIDEO}?p=3',
            f'（{VIDEO}）': VIDEO,
        })

    def test_unsupported_input_is_rejected(self):
        for value in ['', '没有链接', 'https://example.com/video/' + BV,
                      'https://www.bilibili.com/bangumi/play/ep1', f'{VIDEO}?p=0']:
            with self.subTest(value=value):
                with self.assertRaises(ValueError):
                    normalize_url(value)


if __name__ == '__main__':
    unittest.main()
