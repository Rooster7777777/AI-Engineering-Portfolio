import unittest
from dataclasses import replace
from scene_cache import Scene, cache_key, render_plan


class SceneCacheTests(unittest.TestCase):
    def setUp(self):
        self.a = Scene("intro", "audio-a", "style-1", "renderer-1")
        self.b = Scene("outro", "audio-b", "style-1", "renderer-1")
        self.cache = {cache_key(self.a), cache_key(self.b)}

    def test_unchanged_scene_reuses(self):
        self.assertEqual(render_plan([self.a, self.b], self.cache), ["reuse", "reuse"])

    def test_local_edit_only_invalidates_changed_scene(self):
        self.assertEqual(render_plan([self.a, replace(self.b, content="new")], self.cache),
                         ["reuse", "render"])

    def test_dependency_changes_invalidate(self):
        for field in ("narration_digest", "style_version", "renderer_version"):
            with self.subTest(field=field):
                self.assertNotEqual(cache_key(self.a), cache_key(replace(self.a, **{field: "new"})))
