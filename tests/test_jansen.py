"""Automated smoke and unit tests for JansenAI CLI modules and brand assets."""

from pathlib import Path
import re
import unittest

import jansen
import jansen2

ROOT = Path(__file__).resolve().parent.parent


class TestCorpusAndAssets(unittest.TestCase):
    def test_corpus_loaded_with_sentences(self):
        self.assertTrue((ROOT / "chatbot.txt").is_file())
        self.assertGreater(len(jansen.sent_tokens), 10)
        self.assertGreater(len(jansen2.sent_tokens), 10)

    def test_brand_assets_exist_and_svgs_are_clean(self):
        for rel_path in (
            "assets/hero-banner.jpg",
            "assets/social-preview.png",
            "assets/logo.svg",
            "assets/logo-dark.svg",
            "assets/logo-mono.svg",
        ):
            self.assertTrue((ROOT / rel_path).is_file(), f"Missing asset: {rel_path}")

        for svg_name in ("logo.svg", "logo-dark.svg", "logo-mono.svg"):
            content = (ROOT / "assets" / svg_name).read_text(encoding="utf-8")
            self.assertIn("viewBox=", content)
            self.assertIsNone(re.search(r"<text[\s>]", content, re.IGNORECASE))
            self.assertIsNone(re.search(r"<image[\s>]", content, re.IGNORECASE))
            self.assertNotIn("data:image/", content)


class TestJansenV1(unittest.TestCase):
    def test_stop_words_are_all_strings(self):
        self.assertNotIn(Ellipsis, jansen.indonesian_stop_words)
        self.assertTrue(all(isinstance(w, str) for w in jansen.indonesian_stop_words))

    def test_lem_normalize_strips_punctuation(self):
        tokens = jansen.LemNormalize("Hello, Chatbot!!")
        self.assertEqual(tokens, ["hello", "chatbot"])

    def test_greetings_and_laughter(self):
        self.assertEqual(jansen.greeting("halo jansen"), "Halo!")
        self.assertIsNone(jansen.greeting("pertanyaan biasa"))
        self.assertEqual(jansen.handle_laughter("wkwk lucu banget"), "Haha, senang melihat Anda tertawa!")
        self.assertIsNone(jansen.handle_laughter("serius ini"))

    def test_info_and_riddles(self):
        self.assertIn("NLTK", jansen.handle_info_question("siapa jansen"))
        q, a = jansen.mulai_tebak_tebakan()
        self.assertIn(q, jansen.tebak_tebakan)
        self.assertEqual(jansen.handle_tebak_tebakan_answer(a, a), "Benar sekali! Anda menjawab dengan tepat.")
        self.assertTrue(jansen.handle_tebak_tebakan_answer("salah", a).startswith("Salah!"))

    def test_tfidf_cosine_response_and_fallback(self):
        before = len(jansen.sent_tokens)
        hit = jansen.response("eliza weizenbaum")
        self.assertIn("eliza", hit.lower())
        miss = jansen.response("zzzzqxjvnm")
        self.assertEqual(miss, "Maaf! Saya tidak mengerti yang anda katakan")
        self.assertEqual(len(jansen.sent_tokens), before)


class TestJansenV2(unittest.TestCase):
    def test_greetings_info_and_laughter(self):
        self.assertEqual(jansen2.greeting("assalamualaikum"), "Waalaikumsalam!")
        self.assertIn("UNISA", jansen2.handle_info_question("apakah kamu kenal bu esi"))
        self.assertIsNotNone(jansen2.handle_laughter("haha mantap"))

    def test_random_fact_and_tip(self):
        self.assertIn(jansen2.random_fact(), jansen2.RANDOM_FACTS)
        self.assertIn(jansen2.random_tip(), jansen2.TIPS)

    def test_riddle_answer_with_stopword_filtering_and_give_up(self):
        msg_ok, done_ok = jansen2.handle_tebak_tebakan_answer("adalah piano", "piano")
        self.assertTrue(done_ok)
        self.assertIn("Benar sekali", msg_ok)

        msg_give_up, done_give_up = jansen2.handle_tebak_tebakan_answer("nyerah", "piano")
        self.assertTrue(done_give_up)
        self.assertIn("piano", msg_give_up)

        msg_wrong, done_wrong = jansen2.handle_tebak_tebakan_answer("meja", "piano")
        self.assertFalse(done_wrong)
        self.assertIn("kurang tepat", msg_wrong)

    def test_tfidf_cosine_response_and_fallback(self):
        before = len(jansen2.sent_tokens)
        hit = jansen2.response("turing test conversation")
        self.assertTrue("turing" in hit.lower() or "conversation" in hit.lower())
        miss = jansen2.response("zzzzqxjvnm")
        self.assertEqual(miss, "Maaf! Saya tidak mengerti yang anda katakan")
        self.assertEqual(len(jansen2.sent_tokens), before)


if __name__ == "__main__":
    unittest.main()
