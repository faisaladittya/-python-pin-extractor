import unittest

from pin_extractor import pin_extractor


class TestPinExtractor(unittest.TestCase):
    def test_sample_poems_from_the_script(self):
        poem = "Stars and the moon\nshine in the sky\nwhite and\nuntil the end of the night"
        poem2 = "The grass is green\nhere and there\nhoping for rain\nbefore it turns yellow"
        poem3 = "There\nonce\nwas\na\ndragon"
        self.assertEqual(pin_extractor([poem, poem2, poem3]), ["5202", "3346", "50000"])

    def test_single_line_poem_uses_first_word(self):
        self.assertEqual(pin_extractor(["hello world"]), ["5"])

    def test_each_line_picks_the_word_at_its_own_index(self):
        # line 0 -> "a" (1), line 1 -> "ccc" (3), line 2 -> "ee" (2)
        self.assertEqual(pin_extractor(["a bb\ncc ccc\ndd ee ff"]), ["132"])

    def test_missing_word_becomes_zero(self):
        self.assertEqual(pin_extractor(["one\ntwo"]), ["30"])

    def test_empty_poem_list_returns_empty_list(self):
        self.assertEqual(pin_extractor([]), [])

    def test_empty_poem_gives_single_zero(self):
        self.assertEqual(pin_extractor([""]), ["0"])

    def test_result_has_one_code_per_poem_in_order(self):
        result = pin_extractor(["hi there", "a"])
        self.assertEqual(result, ["2", "1"])

    def test_code_length_matches_number_of_lines(self):
        poem = "a b c\nd e f\ng h i\nj k l"
        self.assertEqual(len(pin_extractor([poem])[0]), 4)


if __name__ == "__main__":
    unittest.main()
