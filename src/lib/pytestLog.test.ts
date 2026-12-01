import { describe, expect, it } from 'vitest';
import { parsePytestCaseLogs } from './pytestLog';

describe('parsePytestCaseLogs', () => {
  it('parses verbose pass/fail rows and associates a failure traceback', () => {
    const output = [
      'test_solution.py::test_add PASSED [ 50%]',
      'test_solution.py::test_negative FAILED [100%]',
      '=================================== FAILURES ===================================',
      '_____________________________ test_negative _____________________________',
      'E       ValueError: n cannot be negative',
      '=========================== short test summary info ============================',
      'FAILED test_solution.py::test_negative - ValueError',
      '1 failed, 1 passed in 0.02s',
    ].join('\n');

    expect(parsePytestCaseLogs(output)).toEqual([
      {
        nodeId: 'test_solution.py::test_add',
        outcome: 'PASSED',
        summaryLine: 'test_solution.py::test_add PASSED [ 50%]',
        log: 'test_solution.py::test_add PASSED [ 50%]',
      },
      {
        nodeId: 'test_solution.py::test_negative',
        outcome: 'FAILED',
        summaryLine: 'test_solution.py::test_negative FAILED [100%]',
        log: expect.stringContaining('ValueError: n cannot be negative'),
      },
    ]);
  });

  it('shows each parameterized benchmark case as an individual pytest item', () => {
    const output = [
      'test_solution.py::test_f[case-0000] PASSED [ 50%]',
      'test_solution.py::test_f[case-0001] PASSED [100%]',
      '2 passed in 0.01s',
    ].join(String.fromCharCode(10));

    expect(parsePytestCaseLogs(output).map(item => item.nodeId)).toEqual([
      'test_solution.py::test_f[case-0000]',
      'test_solution.py::test_f[case-0001]',
    ]);
  });

  it('returns an empty list when no test item output is available', () => {
    expect(parsePytestCaseLogs('1 test(s) passed')).toEqual([]);
    expect(parsePytestCaseLogs(undefined)).toEqual([]);
  });
});

it('keeps every passing item visible when pytest emits multiple verbose rows', () => {
  const output = [
    'collected 5 items',
    'test_math.py::test_zero PASSED [ 20%]',
    'test_math.py::test_one PASSED [ 40%]',
    'test_math.py::test_many PASSED [ 60%]',
    'test_math.py::test_negative PASSED [ 80%]',
    'test_math.py::test_large PASSED [100%]',
    '5 passed in 0.05s',
  ].join('\n');
  const cases = parsePytestCaseLogs(output);
  expect(cases).toHaveLength(5);
  expect(cases.every((testCase) => testCase.outcome === 'PASSED')).toBe(true);
  expect(cases.map((testCase) => testCase.nodeId)).toContain('test_math.py::test_large');
});
