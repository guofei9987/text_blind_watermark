# -*- coding: utf-8 -*-
import unittest

from text_blind_watermark import TextBlindWatermark
from text_blind_watermark.text_blind_watermark2 import (
    DEFAULT_CHR0,
    DEFAULT_CHR1,
    LEGACY_CHR1,
)

TEXT = "这是一段用于测试文本盲水印的普通中文段落，包含足够多的字符以便嵌入水印信息。"
PASSWORD = b"p@ssw0rd"
WATERMARK = b"hello-word"


class DefaultCharsetTest(unittest.TestCase):
    def test_default_chars_are_word_safe(self):
        twm = TextBlindWatermark(pwd=PASSWORD)
        wm_dark = twm.generate_watermark(WATERMARK)
        used = set(wm_dark)

        self.assertEqual(used, {chr(DEFAULT_CHR0), chr(DEFAULT_CHR1)})
        # U+FEFF is dropped when Microsoft Word copies text.
        self.assertNotIn(chr(LEGACY_CHR1), used)

    def test_roundtrip_with_default_chars(self):
        twm = TextBlindWatermark(pwd=PASSWORD)
        text_with_wm = twm.add_wm_rnd(TEXT, WATERMARK)
        self.assertEqual(twm.extract(text_with_wm), WATERMARK)

    def test_remove_watermark_strips_default_and_legacy_chars(self):
        twm = TextBlindWatermark(pwd=PASSWORD)
        text = "a" + chr(DEFAULT_CHR0) + "b" + chr(DEFAULT_CHR1) + "c" + chr(LEGACY_CHR1) + "d"
        self.assertEqual(twm.remove_watermark(text), "abcd")


class LegacyCharsetTest(unittest.TestCase):
    def test_legacy_watermark_is_extracted_with_default_settings(self):
        legacy = TextBlindWatermark(pwd=PASSWORD, chr1=LEGACY_CHR1)
        text_with_wm = legacy.add_wm_at_last(TEXT, WATERMARK)

        self.assertIn(chr(LEGACY_CHR1), text_with_wm)
        self.assertEqual(TextBlindWatermark(pwd=PASSWORD).extract(text_with_wm), WATERMARK)

    def test_adding_over_legacy_watermark_replaces_it(self):
        legacy = TextBlindWatermark(pwd=PASSWORD, chr1=LEGACY_CHR1)
        text_with_wm = legacy.add_wm_at_last(TEXT, b"old-watermark")

        current = TextBlindWatermark(pwd=PASSWORD)
        text_with_new_wm = current.add_wm_at_last(text_with_wm, WATERMARK)

        self.assertNotIn(chr(LEGACY_CHR1), text_with_new_wm)
        self.assertEqual(current.extract(text_with_new_wm), WATERMARK)


class CustomCharsetTest(unittest.TestCase):
    def test_custom_chars_still_work(self):
        twm = TextBlindWatermark(pwd=PASSWORD, chr0=0x200B, chr1=0x200C)
        text_with_wm = twm.add_wm_rnd(TEXT, WATERMARK)

        self.assertEqual(twm.extract(text_with_wm), WATERMARK)

    def test_custom_chars_do_not_fall_back_to_legacy_chars(self):
        custom = TextBlindWatermark(pwd=PASSWORD, chr0=0x200B, chr1=0x200C)
        text_with_wm = custom.add_wm_at_last(TEXT, WATERMARK)
        # A stray U+FEFF must not switch a custom charset to the legacy pair.
        self.assertEqual(custom.extract("\ufeff" + text_with_wm), WATERMARK)


if __name__ == "__main__":
    unittest.main()
