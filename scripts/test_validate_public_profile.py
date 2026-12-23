"""Regression tests for visible profile links and local Markdown anchors."""

import unittest
from unittest.mock import patch

import validate_public_profile as profile


README = profile.ROOT / "README.md"


class MarkdownTests(unittest.TestCase):
    def check(self, text, **documents):
        findings = set()
        contents = {README: text, **{profile.ROOT / k: v for k, v in documents.items()}}
        count = profile.check_markdown_links(findings, contents)
        return count, sorted((f.line, f.category) for f in findings)

    def test_required_link_must_be_visible(self):
        link = "[Licence](LICENSING.md)"
        for hidden in [f"<!--\n{link}\n-->", f"<!-- {link}", f"```md\n{link}\n```", f"`{link}`"]:
            with self.subTest(hidden=hidden), patch.object(profile.Path, "read_text", return_value=hidden):
                findings = set()
                profile.check_profile_contract(findings)
                self.assertIn("missing profile link: licensing scope", {f.category for f in findings})

    def test_archive_link_requires_the_exact_case_anchor(self):
        text = README.read_text(encoding="utf-8").replace("#rigstage", "#rigstage-old")
        with patch.object(profile.Path, "read_text", return_value=text):
            findings = set()
            profile.check_profile_contract(findings)
            self.assertIn("missing profile link: rigstage case study", {f.category for f in findings})

    def test_unavailable_project_link_cannot_return_as_an_extra_link(self):
        for host in ("space", "rigstage", "aislestage", "studymix", "daas"):
            with self.subTest(host=host), patch.object(
                profile.Path, "read_text", return_value=f"[Website](https://{host}.k-y.cc/)"
            ):
                findings = set()
                profile.check_profile_contract(findings)
                self.assertIn("unavailable project destination", {f.category for f in findings})

    def test_demos_are_localised_and_limited_to_the_display_page(self):
        for locale, file in (("zh-Hant", "README.md"), ("zh-Hans", "zh-Hans.md"), ("en", "en.md")):
            text = (profile.ROOT / file).read_text(encoding="utf-8")
            links = {target for _, target, _ in profile.markdown_links(profile.visible_markdown(text))}
            for slug in ("personal-space", "rigstage", "aislestage", "studymix"):
                host = "space" if slug == "personal-space" else slug
                self.assertIn(f"https://{host}.k-y.cc/?lang={locale}", links)
                self.assertIn(f"https://github.com/kyeunga25/project-showcase/tree/main/sites/{slug}", links)
                self.assertEqual(sum(x.startswith(f"https://{host}.k-y.cc/") for x in links), 1)

    def test_link_with_code_label_remains_visible(self):
        with patch.object(profile.Path, "read_text", return_value="[`Licence`](LICENSING.md)"):
            findings = set()
            profile.check_profile_contract(findings)
            self.assertNotIn("missing profile link: licensing scope", {f.category for f in findings})

    def test_ignore_commented_links_but_preserve_line_numbers(self):
        self.assertEqual(self.check("<!--\n[a](missing.md)\n-->\n[x](#missing)"),
                         (1, [(4, "missing Markdown anchor")]))

    def test_blank_destinations_report_without_crashing(self):
        count, errors = self.check("[x](   )\n[x]()\n[x](<>)\n[ok](LICENSE)")
        self.assertEqual(count, 4)
        self.assertEqual(errors, [(i, "empty Markdown destination") for i in (1, 2, 3)])

    def test_heading_slugs(self):
        body = ("# 項目 / Projects\n## **Hello**, World!\n### Hello World ###\n"
                "## Hello World-1\n## `My_Config`\n"
                "[a](#%E9%A0%85%E7%9B%AE--projects) [b](#hello-world) "
                "[c](#hello-world-1) [d](#hello-world-1-1) [e](#my_config)")
        self.assertEqual(self.check(body), (5, []))

    def test_no_phantom_headings(self):
        text = "<!--\n# Missing\n-->\n~~~\n# Missing\n~~~\n[x](#missing)"
        self.assertEqual(self.check(text), (1, [(7, "missing Markdown anchor")]))

    def test_cross_document_anchors(self):
        text = "# Home\n[x](./guide.md#home)\n[y](guide.md?v=2#intro)\n[z](guide.md#custom)"
        self.assertEqual(self.check(text, **{"guide.md": 'Intro\n=====\n<a name="custom"></a>'}),
                         (3, [(2, "missing Markdown anchor")]))

    def test_path_checks_still_apply(self):
        self.assertEqual(self.check("[x](../escape.md#section)\n[x](absent.md#section)"),
                         (2, [(1, "link escapes repository"), (2, "missing local link")]))


if __name__ == "__main__":
    unittest.main()
