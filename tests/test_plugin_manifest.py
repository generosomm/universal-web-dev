import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def skill_name():
    text = (ROOT / 'SKILL.md').read_text(encoding='utf-8')
    return re.search(r'^name:\s*(\S+)\s*$', text, re.M).group(1)


class PluginManifestTests(unittest.TestCase):
    def setUp(self):
        self.plugin = json.loads((ROOT / '.claude-plugin' / 'plugin.json').read_text(encoding='utf-8'))
        self.market = json.loads((ROOT / '.claude-plugin' / 'marketplace.json').read_text(encoding='utf-8'))

    def test_plugin_name_matches_skill(self):
        self.assertEqual(self.plugin['name'], skill_name())

    def test_marketplace_required_fields(self):
        self.assertTrue(self.market['name'])
        self.assertTrue(self.market['owner']['name'])
        self.assertEqual(len(self.market['plugins']), 1)

    def test_entry_points_at_this_plugin(self):
        entry = self.market['plugins'][0]
        self.assertEqual(entry['name'], self.plugin['name'])
        self.assertTrue(entry['source'].startswith('./'))
        self.assertTrue((ROOT / entry['source'] / 'SKILL.md').is_file())
        self.assertTrue((ROOT / entry['source'] / '.claude-plugin' / 'plugin.json').is_file())

    def test_wrapper_ships_no_hooks_or_servers(self):
        # The plugin is standalone: companions, hooks and MCP servers stay out of it.
        for key in ('hooks', 'mcpServers', 'lspServers', 'dependencies', 'skills', 'agents', 'commands'):
            self.assertNotIn(key, self.plugin)
            self.assertNotIn(key, self.market['plugins'][0])
        for folder in ('hooks', 'skills', 'commands'):
            self.assertFalse((ROOT / folder).exists(), folder)
        self.assertFalse((ROOT / '.mcp.json').exists())

    def test_no_contact_details_beyond_handle(self):
        for owner in (self.plugin['author'], self.market['owner']):
            self.assertNotIn('email', owner)


if __name__ == '__main__':
    unittest.main()
