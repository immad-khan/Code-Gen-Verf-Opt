import importlib.util
from pathlib import Path
import unittest


SCRIPT_PATH = Path(__file__).with_name("independent_checks.py")
SPEC = importlib.util.spec_from_file_location("independent_checks", SCRIPT_PATH)
independent_checks = importlib.util.module_from_spec(SPEC)
assert SPEC and SPEC.loader
SPEC.loader.exec_module(independent_checks)


class ExpectedInputRejectionTests(unittest.TestCase):
    def test_classifies_clear_value_error_input_validation_as_expected(self):
        error = ValueError("Number of cars cannot be negative")
        self.assertTrue(independent_checks._is_expected_input_rejection(error))

    def test_does_not_classify_unrelated_value_error_as_expected(self):
        error = ValueError("invalid literal for int() with base 10")
        self.assertFalse(independent_checks._is_expected_input_rejection(error))

    def test_does_not_classify_other_exception_types_as_expected(self):
        error = TypeError("cannot be negative")
        self.assertFalse(independent_checks._is_expected_input_rejection(error))


if __name__ == "__main__":
    unittest.main()
