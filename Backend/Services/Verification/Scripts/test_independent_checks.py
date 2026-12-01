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

class FuzzEvidenceTests(unittest.TestCase):
    def test_interface_annotations_are_used_without_guessing_integer_parameters(self):
        def solution(value):
            return len(value)

        params, result = independent_checks.extract_signature_info(
            solution, "def solution(value: str) -> int:"
        )
        self.assertEqual(params, {"value": "str"})
        self.assertEqual(result, "int")

    def test_missing_declared_parameter_types_does_not_claim_fuzzing_was_clean(self):
        def solution(value):
            return value

        result = independent_checks.run_fuzz_check(solution, "", "")
        self.assertFalse(result["executed"])
        self.assertEqual(result["inputsTried"], 0)
        self.assertFalse(result["returnTypeChecked"])
        self.assertIn("no supported declared parameter types", result["failureDetails"])

    def test_return_type_status_is_only_valid_when_annotation_was_checked(self):
        def solution(value: str) -> int:
            return str(len(value))

        result = independent_checks.run_fuzz_check(
            solution, "", "", "def solution(value: str) -> int:"
        )
        self.assertTrue(result["executed"])
        self.assertTrue(result["returnTypeChecked"])
        self.assertTrue(result["hasWrongReturnType"])
        self.assertGreater(result["wrongReturnTypeCount"], 0)
        self.assertEqual(result["expectedReturnType"], "int")
        self.assertEqual(result["observedReturnTypes"], ["str"])

    def test_exception_outcomes_are_reported_from_observed_calls(self):
        def solution(value: int) -> int:
            return 1 // value

        result = independent_checks.run_fuzz_check(
            solution, "", "", "def solution(value: int) -> int:"
        )
        self.assertTrue(result["executed"])
        self.assertTrue(result["hasUnexpectedException"])
        self.assertTrue(any("ZeroDivisionError" in item for item in result["unexpectedExceptions"]))
        self.assertEqual(result["successfulCalls"] + len(result["unexpectedExceptions"]), result["inputsTried"])
