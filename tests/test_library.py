import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]


def tool(name, *args, success=True):
    result = subprocess.run([sys.executable, ROOT/'tools'/name, *args], capture_output=True, text=True)
    if success != (result.returncode == 0):
        raise AssertionError(result.stderr or result.stdout)
    return result.stdout


class LibraryTests(unittest.TestCase):
    def test_catalog(self):
        catalog = json.loads((ROOT/'manifest.json').read_text())
        prompts = catalog['prompts']
        self.assertEqual(set(prompts), {p.stem for p in (ROOT/'prompts').glob('*.md')})
        for ids in catalog['profiles'].values():
            self.assertTrue(set(ids) <= prompts.keys())
        for lang, index in [('en', 'README.md'), ('zh', 'README.zh-CN.md')]:
            pages = (ROOT/index).read_text()
            for item in prompts.values():
                self.assertIn(item['path'], pages)
            def build(level):
                return tool('build.py', '--lang', lang, '--level', level, *prompts).strip().split('\n\n')
            self.assertEqual(build('agent'), [item['rule'][lang] for item in prompts.values()])
            quick, pro = build('quick'), build('pro')
            self.assertEqual(len(quick), len(prompts))
            self.assertEqual(len(pro), len(prompts))
            self.assertTrue(all(b.startswith(a + ' ') for a, b in zip(quick, pro)))

    def test_project(self):
        with tempfile.TemporaryDirectory() as directory:
            target = Path(directory)/'AGENTS.md'
            original = '自定义规则\r\n'.encode()
            target.write_bytes(original)
            def run(*args, success=True):
                return tool('integrate.py', directory, *args, success=success)
            ids = ['--lang','zh','--ids','dead-paths','dead-paths']
            run(*ids)
            self.assertEqual(target.read_bytes(), original)
            run(*ids,'--apply')
            self.assertEqual(run(*ids,'--apply').strip(),'No changes.')
            run(*ids,'dead-code','--apply')
            self.assertEqual(target.read_text().count('- ' + '反查'), 1)
            good = target.read_bytes() + b'Local note\r\n'
            for damaged in [good.replace(b'\n- ', b'\n- edit ', 1),good+good,good.replace(b':end', b':missing')]:
                target.write_bytes(damaged)
                for action in [ids,['--remove']]:
                    run(*action,'--apply',success=False)
                    self.assertEqual(target.read_bytes(),damaged)
            target.write_bytes(good)
            run('--remove','--apply')
            self.assertEqual(target.read_bytes(),original+b'\r\nLocal note\r\n')
            target.unlink()
            run('--ids','review','--apply')
            self.assertTrue(target.is_file())
            other = Path(directory)/'other'
            target.rename(other)
            target.symlink_to(other)
            run('--remove','--apply',success=False)

    def test_engineering_modes(self):
        profiles = json.loads((ROOT/'manifest.json').read_text())['profiles']
        daily = 'engineering-lifecycle'
        audit = profiles['repository-audit']
        self.assertEqual(audit, ['technical-debt-audit', 'duplicate-audit'])
        for name in ('engineering','frontend','backend','mobile','fullstack','ai','data'):
            self.assertEqual(profiles[name].count(daily), 1)
            self.assertFalse(set(profiles[name]).intersection(audit))
        for lang, readonly in [('en','read-only'), ('zh','只读')]:
            report = tool('build.py', '--lang', lang, '--level', 'pro', *audit)
            self.assertTrue(all(readonly in p for p in report.strip().split('\n\n')))
            with tempfile.TemporaryDirectory() as project:
                doc = Path(project)/'AGENTS.md'
                doc.write_text('Local policy\n')
                args = ['integrate.py', project, '--lang', lang, '--apply', '--ids', 'dead-code']
                tool(*args)
                tool(*args, daily)
                self.assertEqual(tool(*args, daily).strip(), 'No changes.')
                self.assertTrue(doc.read_text().startswith('Local policy\n'))
                for key in ('dead-code', daily):
                    rule = tool('build.py', '--lang', lang, '--level', 'agent', key).strip()
                    self.assertIn(rule, doc.read_text())

    def test_task_rules(self):
        profiles = json.loads((ROOT/'manifest.json').read_text())['profiles']
        rules = ['missing-requirements', 'professional-completion', 'proactive-suggestions', 'workflow-to-skill']
        for name, ids in profiles.items():
            if name == 'repository-audit':
                self.assertTrue(set(ids).isdisjoint(rules))
            else:
                self.assertEqual(ids[:len(rules)], rules)
                self.assertEqual(len(ids), len(set(ids)))
        for lang in ('en', 'zh'):
            with tempfile.TemporaryDirectory() as directory:
                args = ['integrate.py', directory, '--lang', lang, '--apply', '--ids']
                tool(*args, *rules[:-1])
                tool(*args, *rules)
                self.assertEqual(tool(*args, *rules).strip(), 'No changes.')
                doc = (Path(directory)/'AGENTS.md').read_text()
                for key in rules:
                    rule = tool('build.py', '--lang', lang, '--level', 'agent', key).strip()
                    self.assertEqual(doc.count(rule), 1)

    def test_skill_maintenance_survives_upgrade(self):
        import hashlib
        key = 'workflow-to-skill'
        for lang, cues in [('en', ('first mention', 'withdrawn', 'Before each delivery', 'read-only')),
                           ('zh', ('首次提出', '取消', '每次交付前', '只读'))]:
            with self.subTest(lang=lang), tempfile.TemporaryDirectory() as directory:
                doc = Path(directory)/'AGENTS.md'
                payload = f'<!-- ZYX121212/HumanToAI v0.6.0 {lang} review,{key} -->\n- Previous review\n- Previous Skill rule\n'
                digest = hashlib.sha256(payload.encode()).hexdigest()
                original = f'Local policy\n<!-- HumanToAI:begin sha256={digest} -->\n{payload}<!-- HumanToAI:end -->\nLocal notes\n'
                doc.write_text(original)
                args = ['integrate.py', directory, '--lang', lang, '--ids', 'review', key]
                tool(*args)
                self.assertEqual(doc.read_text(), original)
                tool(*args, '--apply')
                updated = doc.read_text()
                self.assertTrue(updated.startswith('Local policy\n'))
                self.assertTrue(updated.endswith('Local notes\n'))
                self.assertNotIn('Previous Skill rule', updated)
                for prompt in ('review', key):
                    rule = tool('build.py', '--lang', lang, '--level', 'agent', prompt).strip()
                    self.assertEqual(updated.count(rule), 1)
                for cue in cues:
                    self.assertIn(cue, updated)
                self.assertEqual(tool(*args, '--apply').strip(), 'No changes.')

    def test_project_skill_directory(self):
        for lang, root, name in [('en', 'project root', '<skill-name>'), ('zh', '项目根目录', '<技能名>')]:
            for level in ('quick', 'pro', 'agent'):
                with self.subTest(lang=lang, level=level):
                    result = tool('build.py', '--lang', lang, '--level', level, 'workflow-to-skill')
                    self.assertIn(root, result)
                    self.assertEqual(result.count(f'.agents/skills/{name}/SKILL.md'), 1)

    def test_skill_reuse_and_regression_guidance(self):
        for lang, checks in [
            ('en', ('read and apply', 'unverified', 'regression tests', 'code, architecture or API')),
            ('zh', ('读取并应用', '未验证', '回归测试', '代码、架构或接口')),
        ]:
            for level in ('quick', 'pro', 'agent'):
                with self.subTest(lang=lang, level=level):
                    text = tool('build.py', '--lang', lang, '--level', level, 'workflow-to-skill')
                    for term in ('AGENTS.md', '.agents/skills/', 'docs/', 'tests/', *checks):
                        self.assertIn(term, text)
                    if level == 'agent':
                        self.assertIn('merge duplicates' if lang == 'en' else '合并重复', text)
