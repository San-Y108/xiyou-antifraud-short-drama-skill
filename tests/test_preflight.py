"""Check the installable skill without using real footage, accounts, or FFmpeg."""
import hashlib
import importlib.util
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

SKILL = Path(__file__).resolve().parents[1] / 'skills/xiyou-antifraud-short-drama'
spec = importlib.util.spec_from_file_location('preflight', SKILL / 'scripts/check_preflight.py')
preflight = importlib.util.module_from_spec(spec)
spec.loader.exec_module(preflight)


class ApprovalTests(unittest.TestCase):
    def test_templates_start_unapproved(self):
        templates = SKILL / 'assets/templates'
        config = json.loads((templates / 'project.json').read_text(encoding='utf8'))
        for key in preflight.SECTIONS:
            self.assertEqual(config['开拍前确认'][key], '待确认')
        self.assertIsNone(config['费用范围']['即梦累计报价上限'])
        self.assertIsNone(config['时长硬上限秒'])
        self.assertTrue(config['人工阶段审核'])
        with self.assertRaises(ValueError):
            preflight.inspect(templates / '开拍前确认.md')

    def test_keep_original_performance_and_evidence(self):
        templates = SKILL / 'assets/templates'
        config = json.loads((templates / 'project.json').read_text(encoding='utf8'))
        self.assertEqual(config['逐秒分镜']['状态'], '待确认')
        self.assertEqual(config['正戏画面']['拍摄'], '即梦')
        self.assertFalse(config['正戏画面']['默认修改画内内容'])
        self.assertIn('即梦', config['文字方式'])
        self.assertNotIn('后期贴', config['文字方式'])
        clips = json.loads((templates / 'clips.json').read_text(encoding='utf8'))['片段']
        self.assertTrue(clips)
        for clip in clips:
            self.assertNotIn('待后期文字', clip)
            self.assertEqual(clip['原段验收'], '待验收')
            self.assertIn('screen-text.csv', clip['画内证据原文'])
            for name in ('即梦原段文件', '源入出点', '成片位置', '必要剪接'):
                self.assertIsNone(clip[name])
        header = (templates / 'screen-text.csv').read_text(encoding='utf8').strip().split(',')
        self.assertTrue({'原镜号', '即梦原段', '准确正文', '原段读回'} <= set(header))

    def test_neon_scope_and_limit(self):
        config = json.loads((SKILL / 'assets/templates/project.json').read_text(encoding='utf8'))
        self.assertEqual(config['创意决策执行者'], 'Codex')
        self.assertEqual(config['制作执行者'], 'Codex')
        jcode = config['Jcode']
        self.assertEqual(jcode['仅负责'], ['分镜', '视频内容语言'])
        self.assertEqual(jcode['思考上限'], 'high')
        self.assertTrue(jcode['重试遵守上限'])
        self.assertEqual(jcode['允许型号'], ['gemini-4-neon-low', 'gemini-4-neon-medium', 'gemini-4-neon-high'])
        self.assertEqual(list(config['思考档位']), ['快速推理', '深度推理', '高深度推理'])

    def test_replacements_and_batch_scope(self):
        def digest(path, sound):
            return hashlib.sha256(path.read_bytes()).hexdigest()

        with tempfile.TemporaryDirectory() as tmp, patch.object(preflight, 'media_sha', digest):
            folder = Path(tmp)
            sheet = folder / 'review.md'
            content = """# 测试
临时批次 v01
## 重要帧
![开场](frame.png)
## 人物与声音
### 八戒
**形象** 沿用
![八戒](role.png)
**声音** 演示编号
[试听八戒 · 第一次](<sample A.wav>)
"""
            sheet.write_text(content, encoding='utf8')
            for file in ('frame.png', 'role.png', 'sample A.wav'):
                (folder / file).write_bytes(file.encode())
            records = preflight.inspect(sheet)
            self.assertEqual(set(preflight.compare(records, records)), set(preflight.SECTIONS))
            records['声音'].update(状态='已确认', 确认依据='模拟测试')
            self.assertEqual(set(preflight.compare(preflight.inspect(sheet), records)), {'重要帧', '人物形象'})
            for item in records.values():
                item.update(状态='已确认', 确认依据='模拟测试')
            self.assertFalse(preflight.compare(preflight.inspect(sheet), records))
            (folder / 'sample A.wav').write_bytes(b'replaced')
            self.assertEqual(set(preflight.compare(preflight.inspect(sheet), records)), {'声音'})
            sheet.write_text(content.replace('v01', 'v02'), encoding='utf8')
            self.assertEqual(set(preflight.compare(preflight.inspect(sheet), records)), set(preflight.SECTIONS))
