"""选题按「同类页带来的注册」加权(0.43.0)。

夹具为虚构测试站点 acme-api.example 的合成外部数据包(非真实业务数):
- 旧排法把高展示零点击的 /es/partners/power-bi 排第一,但合作伙伴页类在合成样本中带来 0 个注册;
- 文档页(docs)与能力页(*-api、*-api/*)在合成样本中持续带来注册,启用转化加权后应自然前置。
"""
import copy
import json
import os
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "scripts"))
import ops  # noqa: E402

FX = os.path.join(HERE, "fixtures", "ops_conversions_everyinfra_20261107.json")


def load():
    with open(FX, encoding="utf-8") as f:
        return json.load(f)


class SignupPriority(unittest.TestCase):
    def test_without_conversions_keeps_old_pick(self):
        ext = load()
        del ext["sources"]["conversions"]
        self.assertIsNone(ops.conversion_model(ext))
        top = ops.ctr_opportunity(ext, None)
        self.assertEqual(top[0]["page"], "https://acme-api.example/es/partners/power-bi")

    def test_zero_signup_class_sinks(self):
        ext = load()
        model = ops.conversion_model(ext)
        top = ops.ctr_opportunity(ext, model)
        self.assertNotIn("https://acme-api.example/es/partners/power-bi", [p["page"] for p in top[:3]])
        self.assertIn(top[0]["page_class"], ("docs", "*-api", "*-api/*"))
        rec = ops.recommend([], [], None, top, None, {}, None)
        self.assertIn("同类页", rec["why"])

    def test_page_class_groups_platform_pages(self):
        cls = ops.page_classer(["https://x.com/en/alpha-api", "https://x.com/beta-api/search",
                                "https://x.com/gamma-api", "https://x.com/partners/a", "https://x.com/en"])
        self.assertEqual(cls("https://x.com/ja/alpha-api"), "*-api")
        self.assertEqual(cls("https://x.com/beta-api/search"), "*-api/*")
        self.assertEqual(cls("https://x.com/es/partners/power-bi"), "partners/*")
        self.assertEqual(cls("https://x.com/en"), "/")

    def test_prune_skips_roots_and_sections(self):
        ext = load()
        ext2 = copy.deepcopy(ext)
        del ext2["sources"]["conversions"]
        for e in (ext, ext2):
            got = [p["page"] for p in ops.monthly_extras(e, ops.conversion_model(e))["prune_candidates"]]
            for u in ("https://acme-api.example/en/about", "https://acme-api.example/en/build",
                      "https://acme-api.example/en/guides"):
                self.assertNotIn(u, got)


if __name__ == "__main__":
    unittest.main()
