# -*- coding: utf-8 -*-
"""
Author: Guo Fei
Email: me@guofei.site
GitHub: https://github.com/guofei9987/text_blind_watermark
"""

from crypt_tool import CryptConverter, system_random

# Zero-width characters that carry the bits.
# U+2060 WORD JOINER and U+2061 FUNCTION APPLICATION both survive a copy/paste
# round trip through Microsoft Word. The previous chr1 default, U+FEFF, is
# treated as a byte order mark and dropped by Word on copy, which wiped out
# every 1 bit of the watermark.
DEFAULT_CHR0 = 0x2060
DEFAULT_CHR1 = 0x2061
LEGACY_CHR1 = 0xFEFF


class TextBlindWatermark:
    def __init__(self, pwd: bytes, chr0=DEFAULT_CHR0, chr1=DEFAULT_CHR1):
        self.crypt_converter = CryptConverter(pwd)
        self.chr0 = chr(chr0)
        self.chr1 = chr(chr1)

    @property
    def _uses_default_chars(self):
        return self.chr0 == chr(DEFAULT_CHR0) and self.chr1 == chr(DEFAULT_CHR1)

    def generate_watermark(self, wm):
        wm_bin = self.crypt_converter.encode(wm)
        return ''.join(self.chr0 if bit == 0 else self.chr1 for bit in wm_bin)

    def add_wm_at_idx(self, text, wm: bytes, byte_idx):
        text = self.remove_watermark(text)
        wm_dark = self.generate_watermark(wm)
        if byte_idx >= len(text):
            byte_idx = len(text)

        return text[:byte_idx] + wm_dark + text[byte_idx:]

    def add_wm_at_last(self, text, wm: bytes):
        return self.add_wm_at_idx(text, wm, len(text))

    def add_wm_rnd(self, text, wm: bytes):
        idx = system_random() % len(text)
        return self.add_wm_at_idx(text, wm, idx)

    def remove_watermark(self, text):
        chars = (self.chr0, self.chr1)
        if self._uses_default_chars:
            chars += (chr(LEGACY_CHR1),)
        return ''.join(char for char in text if char not in chars)

    def extract(self, text_with_wm):
        chr0, chr1 = self.chr0, self.chr1
        # Watermarks created with the previous default (chr1=0xFEFF) are still
        # extracted with the default settings.
        if (
            self._uses_default_chars
            and chr1 not in text_with_wm
            and chr(LEGACY_CHR1) in text_with_wm
        ):
            chr1 = chr(LEGACY_CHR1)

        bits = []
        found_left = False
        for c in text_with_wm:
            if c == chr0 or c == chr1:
                if not found_left:
                    found_left = True
                bits.append(0 if c == chr0 else 1)

            elif found_left:
                break

        return self.crypt_converter.decode(bits)
