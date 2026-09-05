"""Structural dispatch controls; never execute a real protected test suite."""

import importlib.util
from pathlib import Path
import sys
import unittest
from unittest.mock import call, patch


ROOT = Path(__file__).resolve().parents[3]
BASE_NAMES = ("test_scientific_result_publisher", "test_cue_v14_publisher_binding")
FULL_NAMES = tuple(f"experiments.lm_core.tests.{name}" for name in BASE_NAMES)
PROXY_MODULE = "test_scientific_result_publisher_runtime"


def load_dispatcher(filename):
    spec = importlib.util.spec_from_file_location(
        "publisher_dispatch_control_" + filename.removesuffix(".py"), ROOT / "ci" / filename
    )
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


ambient = load_dispatcher("run_living_mind_unittest.py")
exact = load_dispatcher("run_exact_publisher_unittest.py")


def synthetic_case(module, method="test_case", class_name="Synthetic"):
    cls = type(class_name, (unittest.TestCase,), {
        "__module__": module, method: lambda self: None,
    })
    return cls(method)


def proxy_case():
    return synthetic_case(
        PROXY_MODULE, "test_exact_publisher_suite", "ScientificResultPublisherRuntimeTests"
    )


class PublisherTestDispatchTests(unittest.TestCase):
    def ambient_suite(self, names, cases):
        paths = [Path(name + ".py") for name in names]
        with patch.object(Path, "glob", return_value=paths), \
                patch.object(sys, "path", list(sys.path)), \
                patch.object(unittest.defaultTestLoader, "loadTestsFromNames",
                             return_value=unittest.TestSuite(cases)) as loader:
            result = ambient._ordinary_suite()
            return result, loader.call_args_list

    def test_closed_inventories_agree_and_include_both_modules(self):
        self.assertEqual(ambient.EXACT_RUNTIME_MODULES, BASE_NAMES)
        self.assertEqual(exact.PUBLISHER_TEST_MODULES, FULL_NAMES)
        self.assertEqual(tuple(name.rsplit(".", 1)[-1] for name in FULL_NAMES), BASE_NAMES)

    def test_ambient_excludes_both_before_loading_and_keeps_other_modules(self):
        names = [*BASE_NAMES, PROXY_MODULE, "test_other"]
        result, calls = self.ambient_suite(names, [proxy_case(), synthetic_case("test_other")])
        self.assertEqual(calls, [call(sorted([PROXY_MODULE, "test_other"]))])
        self.assertEqual(result.countTestCases(), 2)

    def test_ambient_requires_each_protected_module_to_exist(self):
        for missing in BASE_NAMES:
            with self.subTest(missing=missing), self.assertRaisesRegex(RuntimeError, "missing or duplicated"):
                self.ambient_suite([name for name in BASE_NAMES if name != missing] + [PROXY_MODULE],
                                   [proxy_case()])

    def test_ambient_rejects_duplicate_discovered_protected_module(self):
        for duplicate in BASE_NAMES:
            with self.subTest(duplicate=duplicate), self.assertRaisesRegex(RuntimeError, "missing or duplicated"):
                self.ambient_suite([*BASE_NAMES, duplicate, PROXY_MODULE], [proxy_case()])

    def test_ambient_rejects_short_and_qualified_protected_leaks(self):
        for leaked in (*BASE_NAMES, *FULL_NAMES):
            with self.subTest(leaked=leaked), self.assertRaisesRegex(RuntimeError, "entered ambient"):
                self.ambient_suite([*BASE_NAMES, PROXY_MODULE],
                                   [proxy_case(), synthetic_case(leaked)])

    def test_ambient_requires_exactly_one_proxy(self):
        for proxies in ([], [proxy_case(), proxy_case()]):
            with self.subTest(count=len(proxies)), self.assertRaisesRegex(RuntimeError, "proxy is not unique"):
                self.ambient_suite([*BASE_NAMES, PROXY_MODULE], proxies)

    def test_ambient_rejects_empty_or_duplicate_configuration(self):
        for names in ((), (BASE_NAMES[0], BASE_NAMES[0])):
            with self.subTest(names=names), patch.object(ambient, "EXACT_RUNTIME_MODULES", names), \
                    self.assertRaisesRegex(RuntimeError, "configuration is empty or duplicated"):
                self.ambient_suite([*BASE_NAMES, PROXY_MODULE], [proxy_case()])

    def test_exact_collects_each_module_once_without_running_cases(self):
        with patch.object(unittest.defaultTestLoader, "loadTestsFromName",
                          side_effect=lambda name: unittest.TestSuite([synthetic_case(name)])) as loader:
            result = exact._publisher_suite()
        self.assertEqual(loader.call_args_list, [call(name) for name in FULL_NAMES])
        self.assertEqual(result.countTestCases(), 2)

    def test_exact_rejects_each_empty_module_even_when_other_is_nonempty(self):
        for empty in FULL_NAMES:
            def suite(name):
                return unittest.TestSuite([] if name == empty else [synthetic_case(name)])
            with self.subTest(empty=empty), \
                    patch.object(unittest.defaultTestLoader, "loadTestsFromName", side_effect=suite), \
                    self.assertRaisesRegex(RuntimeError, "no publisher tests discovered"):
                exact._publisher_suite()

    def test_exact_rejects_failed_loader_placeholder(self):
        failed = unittest.loader._FailedTest("missing_protected_module", ImportError("synthetic missing module"))
        with patch.object(unittest.defaultTestLoader, "loadTestsFromName",
                          return_value=unittest.TestSuite([failed])), \
                self.assertRaisesRegex(RuntimeError, "failed-loader"):
            exact._publisher_suite()

    def test_exact_rejects_unexpected_module_ownership(self):
        with patch.object(unittest.defaultTestLoader, "loadTestsFromName",
                          return_value=unittest.TestSuite([synthetic_case("unexpected_module")])), \
                self.assertRaisesRegex(RuntimeError, "unexpected"):
            exact._publisher_suite()

    def test_exact_rejects_duplicate_test_ids(self):
        duplicate = synthetic_case(FULL_NAMES[0])
        with patch.object(unittest.defaultTestLoader, "loadTestsFromName",
                          return_value=unittest.TestSuite([duplicate, duplicate])), \
                self.assertRaisesRegex(RuntimeError, "duplicate publisher test id"):
            exact._publisher_suite()

    def test_exact_rejects_test_id_with_wrong_owner_prefix(self):
        case = synthetic_case(FULL_NAMES[0])
        case.id = lambda: "unexpected_module.Synthetic.test_case"
        with patch.object(unittest.defaultTestLoader, "loadTestsFromName",
                          return_value=unittest.TestSuite([case])), \
                self.assertRaisesRegex(RuntimeError, "unexpected"):
            exact._publisher_suite()

    def test_exact_rejects_empty_or_duplicate_configuration(self):
        for names in ((), (FULL_NAMES[0], FULL_NAMES[0])):
            with self.subTest(names=names), patch.object(exact, "PUBLISHER_TEST_MODULES", names), \
                    self.assertRaisesRegex(RuntimeError, "configuration is empty or duplicated"):
                exact._publisher_suite()


if __name__ == "__main__":
    unittest.main()
