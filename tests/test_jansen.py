"""Automated smoke and unit tests for the unified JansenAI CLI module."""

from pathlib import Path
import unittest

import jansen

ROOT = Path(__file__).resolve().parent.parent


class TestCorpusAndAssets(unittest.TestCase):
    def test_corpus_loaded_with_sentences(self):
        self.assertTrue((ROOT / "chatbot.txt").is_file())
        self.assertGreater(len(jansen.sent_tokens), 10)

    def test_hero_and_social_assets_exist(self):
        self.assertTrue((ROOT / "assets" / "hero-banner.jpg").is_file())
        self.assertTrue((ROOT / "assets" / "social-preview.png").is_file())

    def test_no_legacy_jansen2_file(self):
        self.assertFalse((ROOT / "jansen2.py").exists())


class TestJansen(unittest.TestCase):
    def test_stop_words_are_all_strings(self):
        self.assertEqual(len(jansen.indonesian_stop_words), 129)
        self.assertNotIn(Ellipsis, jansen.indonesian_stop_words)
        self.assertTrue(all(isinstance(w, str) for w in jansen.indonesian_stop_words))

    def test_lem_normalize_strips_punctuation(self):
        tokens = jansen.LemNormalize("Hello, Chatbot!!")
        self.assertEqual(tokens, ["hello", "chatbot"])

    def test_greetings_and_laughter(self):
        self.assertEqual(jansen.greeting("halo jansen"), "Halo!")
        self.assertEqual(jansen.greeting("assalamualaikum"), "Waalaikumsalam!")
        self.assertIsNone(jansen.greeting("pertanyaan biasa"))
        self.assertEqual(jansen.handle_laughter("wkwk lucu banget"), "Haha, senang melihat Anda tertawa!")
        self.assertEqual(jansen.handle_laughter("lucu sekali"), "Haha, senang melihat Anda tertawa!")
        self.assertIsNone(jansen.handle_laughter("serius ini"))

    def test_info_questions_only_general_entries(self):
        expected_keys = {
            "siapa jansen",
            "apa itu chatbot",
            "bagaimana jansen bekerja",
            "bagaimana jansen bisa berbahasa indonesia",
        }
        self.assertEqual(set(jansen.info_responses.keys()), expected_keys)
        self.assertIn("NLTK", jansen.handle_info_question("siapa jansen"))
        self.assertIsNone(jansen.handle_info_question("pertanyaan tidak dikenal"))

    def test_random_fact_and_unique_tips(self):
        self.assertIn(jansen.random_fact(), jansen.RANDOM_FACTS)
        self.assertIn(jansen.random_tip(), jansen.TIPS)
        self.assertEqual(len(jansen.TIPS), len(set(jansen.TIPS)))

    def test_riddle_answer_with_stopword_filtering_and_give_up(self):
        msg_ok, done_ok = jansen.handle_tebak_tebakan_answer("adalah piano", "piano")
        self.assertTrue(done_ok)
        self.assertIn("Benar sekali", msg_ok)

        msg_give_up, done_give_up = jansen.handle_tebak_tebakan_answer("nyerah", "piano")
        self.assertTrue(done_give_up)
        self.assertIn("piano", msg_give_up)

        msg_wrong, done_wrong = jansen.handle_tebak_tebakan_answer("meja", "piano")
        self.assertFalse(done_wrong)
        self.assertIn("kurang tepat", msg_wrong)

    def test_tfidf_cosine_response_and_fallback(self):
        before = len(jansen.sent_tokens)
        hit_eliza = jansen.response("eliza weizenbaum")
        self.assertIn("eliza", hit_eliza.lower())
        hit_turing = jansen.response("turing test conversation")
        self.assertTrue("turing" in hit_turing.lower() or "conversation" in hit_turing.lower())
        miss = jansen.response("zzzzqxjvnm")
        self.assertEqual(miss, "Maaf! Saya tidak mengerti yang anda katakan")
        self.assertEqual(len(jansen.sent_tokens), before)


if __name__ == "__main__":
    unittest.main()
