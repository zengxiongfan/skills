"""Regression checks for optional environment dependencies; no browser or DB writes."""
import json
import os
from pathlib import Path
import subprocess
import sys
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import menu_scope
from source_catalog import get_ui_root


INVENTORY = [
    {'key': '0_1', 'parent': '0', 'sourceId': '1', 'title': '业务系统首页', 'url': ''},
    {'key': '1_2', 'parent': '1', 'sourceId': '2', 'title': '承保处理', 'url': ''},
    {'key': '2_3003', 'parent': '2', 'sourceId': '3003', 'title': '无扫描录入', 'url': '../app/NoScanContInput.jsp?type=1'},
    {'key': '1_3', 'parent': '1', 'sourceId': '3', 'title': '保全处理', 'url': ''},
    {'key': '3_4', 'parent': '3', 'sourceId': '4', 'title': '同名入口', 'url': '../app/NoScanContInput.jsp'},
    {'key': '2_5', 'parent': '2', 'sourceId': '5', 'title': '跨系统入口', 'url': '../claim/SomePage.jsp'},
    {'key': '1_6', 'parent': '1', 'sourceId': '6', 'title': '共享管理', 'url': '../sys/Shared.jsp'},
    {'key': '2_7', 'parent': '2', 'sourceId': '7', 'title': '外部入口', 'url': 'https://example.invalid/app/Page.jsp'},
]


class EnvironmentTests(unittest.TestCase):
    def setUp(self):
        self.env = patch.dict(os.environ, {}, clear=True)
        self.env.start()
        self.addCleanup(self.env.stop)

    def test_no_kb_does_not_run_subprocess(self):
        with patch.object(menu_scope.subprocess, 'run') as run:
            scope = menu_scope.classify(INVENTORY)
        run.assert_not_called()
        self.assertEqual(scope['classificationMode'], 'live_menu_rules')
        self.assertEqual({n['sourceId'] for n in scope['allowed']}, {'3003', '4', '5'})
        self.assertEqual({n['sourceId'] for n in scope['excluded']}, set())
        self.assertEqual({n['sourceId'] for n in scope['unclassified']}, {'6', '7'})

    def test_missing_kb_does_not_block_classification(self):
        os.environ['LIS_KB_ROOT'] = str(Path.cwd() / 'not-installed-kb')
        with patch.object(menu_scope.Path, 'is_file', return_value=False):
            scope = menu_scope.classify(INVENTORY)
        self.assertEqual(scope['classificationMode'], 'live_menu_rules')
        self.assertTrue(scope['warnings'])
        self.assertTrue(scope['allowed'])

    def test_failed_malformed_truncated_or_timed_out_kb_is_optional(self):
        os.environ['LIS_KB_ROOT'] = str(Path.cwd())
        for result in [subprocess.CompletedProcess([], 1, '', 'failure'),
                       subprocess.CompletedProcess([], 0, 'invalid output', ''),
                       subprocess.CompletedProcess([], 0, '3003 | NBS\n截断', '')]:
            with self.subTest(result=result), patch.object(menu_scope.Path, 'is_file', return_value=True), \
                    patch.object(menu_scope.subprocess, 'run', return_value=result):
                scope = menu_scope.classify(INVENTORY)
                self.assertEqual(scope['classificationMode'], 'live_menu_rules')
                self.assertTrue(scope['warnings'])
        with patch.object(menu_scope.Path, 'is_file', return_value=True), \
                patch.object(menu_scope.subprocess, 'run', side_effect=subprocess.TimeoutExpired('kb.py', 15)):
            self.assertEqual(menu_scope.classify(INVENTORY)['classificationMode'], 'live_menu_rules')

    def test_configured_nbs_metadata_does_not_limit_other_core_domains(self):
        os.environ['LIS_KB_ROOT'] = str(Path.cwd())
        result = subprocess.CompletedProcess([], 0, '3003 | NBS\n6 | NBS\n7 | NBS', '')
        with patch.object(menu_scope.Path, 'is_file', return_value=True), \
                patch.object(menu_scope.subprocess, 'run', return_value=result):
            scope = menu_scope.classify(INVENTORY)
        self.assertEqual(scope['classificationMode'], 'optional_kb')
        self.assertEqual({n['sourceId'] for n in scope['allowed']}, {'3003', '4', '5', '6'})

    def test_reviewed_shared_ids_cannot_admit_external_routes(self):
        os.environ['LIS_MENU_SCOPE_FILE'] = 'task-menu-scope.json'
        with patch.object(menu_scope.Path, 'read_text', return_value=json.dumps({'approvedMenuIds': ['4', '5', '6', '7']})):
            scope = menu_scope.classify(INVENTORY)
        self.assertEqual({n['sourceId'] for n in scope['allowed']}, {'3003', '4', '5', '6'})

    def test_source_scanning_requires_explicit_path_only_when_called(self):
        with self.assertRaisesRegex(ValueError, 'LIS_SOURCE_ROOT'):
            get_ui_root()
        os.environ['LIS_SOURCE_ROOT'] = str(Path.cwd())
        with patch.object(Path, 'is_dir', return_value=True):
            self.assertEqual(get_ui_root(), Path.cwd().resolve() / 'ui')

    def test_uat_gateway_preserves_all_core_domains_and_reviews_external_routes(self):
        nodes=[dict(n) for n in INVENTORY]
        for node in nodes:
            if node['url']:
                node['url']='../nbs/LoginTONBSLinkPageMain.jsp?Interface='+node['url']
        scope=menu_scope.classify(nodes)
        self.assertEqual({n['sourceId'] for n in scope['allowed']},{'3003', '4', '5'})
        self.assertEqual({n['sourceId'] for n in scope['excluded']},set())

    def test_policy_servicing_and_claims_branches_are_candidates_without_kb(self):
        nodes = [
            {'key': '0_1', 'parent': '0', 'sourceId': '1', 'title': '保全业务', 'url': ''},
            {'key': '1_2', 'parent': '1', 'sourceId': '2', 'title': '任务入口', 'url': '../NBSTOPOS.jsp'},
            {'key': '0_3', 'parent': '0', 'sourceId': '3', 'title': '理赔处理', 'url': ''},
            {'key': '3_4', 'parent': '3', 'sourceId': '4', 'title': '任务入口', 'url': '../NCM/Task.jsp'},
            {'key': '3_5', 'parent': '3', 'sourceId': '5', 'title': '待核实入口', 'url': 'https://outside.invalid/Task.jsp'},
        ]
        scope = menu_scope.classify(nodes)
        self.assertEqual({n['sourceId'] for n in scope['allowed']}, {'2', '4'})
        self.assertTrue(all(n['scopeStatus'] == 'core_candidate' for n in scope['allowed']))
        self.assertEqual({n['sourceId'] for n in scope['unclassified']}, {'5'})

    def test_gateway_rejects_external_ambiguous_missing_and_nested_targets(self):
        prefix='../nbs/LoginTONBSLinkPageMain.jsp'
        for suffix in ['', '?Interface=', '?Interface=https%3A%2F%2Foutside.test%2Fapp%2Fx.jsp',
                       '?Interface=../app/x.jsp&Interface=../uw/y.jsp',
                       '?Interface=../nbs/LoginTONBSLinkPageMain.jsp',
                       '?Interface=../../app/x.jsp']:
            with self.subTest(suffix=suffix):
                self.assertIsNotNone(menu_scope.route_info(prefix+suffix)[1])


if __name__ == '__main__':
    unittest.main()
