import unittest

from layout_fixer import detect_direction, fix
from layout_fixer.cli import main


class TestDirection(unittest.TestCase):
    def test_arabic_means_intent_was_latin(self):
        self.assertEqual(detect_direction("اثممخ"), "to_latin")

    def test_latin_means_intent_was_arabic(self):
        self.assertEqual(detect_direction("hgl"), "to_arabic")

    def test_mixed(self):
        self.assertEqual(detect_direction("hello مرحبا"), "mixed")

    def test_unknown(self):
        self.assertEqual(detect_direction("123 !!"), "unknown")


class TestConvert(unittest.TestCase):
    def test_english_typed_on_arabic_keyboard(self):
        # "hello" typed while the keyboard was Arabic
        self.assertEqual(fix("اثممخ"), "hello")

    def test_arabic_typed_on_english_keyboard(self):
        # "hgl" is ا ل م typed on the English layout
        self.assertEqual(fix("hgl"), "الم")

    def test_arabic_word_round_trip(self):
        original = "سلام"
        ascii_form = fix(original, "to_latin")
        self.assertEqual(fix(ascii_form, "to_arabic"), original)

    def test_keeps_spaces_and_punctuation(self):
        self.assertEqual(fix("hgl hgl", "to_arabic"), "الم الم")

    def test_rejects_non_str(self):
        with self.assertRaises(TypeError):
            fix(None)  # type: ignore[arg-type]

    def test_rejects_bad_direction(self):
        with self.assertRaises(ValueError):
            fix("نص", "sideways")


class TestCli(unittest.TestCase):
    def test_text_mode(self):
        self.assertEqual(main(["--text", "اثممخ"]), 0)

    def test_unknown_direction_exits_one(self):
        self.assertEqual(main(["--text", "123"]), 1)

    def test_missing_file(self):
        self.assertEqual(main(["--file", "/tmp/no-such-file.txt"]), 2)


if __name__ == "__main__":
    unittest.main()
