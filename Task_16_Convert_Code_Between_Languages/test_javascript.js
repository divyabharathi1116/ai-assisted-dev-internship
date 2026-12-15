/**
 * Run shared test_cases.json against javascript_version.js using Node.js assert.
 */

const assert = require("assert");
const fs = require("fs");
const path = require("path");
const { calculateGradeReport } = require("./javascript_version");

const testCasesPath = path.join(__dirname, "test_cases.json");
const cases = JSON.parse(fs.readFileSync(testCasesPath, "utf8"));

let passed = 0;

for (const testCase of cases) {
  if (testCase.expectError) {
    assert.throws(
      () => calculateGradeReport(testCase.marks),
      Error,
      `Expected error for case: ${testCase.name}`
    );
    console.log(`[PASS] ${testCase.name}: Error thrown as expected`);
  } else {
    const result = calculateGradeReport(testCase.marks);
    assert.strictEqual(result.total, testCase.expected.total, `${testCase.name} total mismatch`);
    assert.strictEqual(result.average, testCase.expected.average, `${testCase.name} average mismatch`);
    assert.strictEqual(result.grade, testCase.expected.grade, `${testCase.name} grade mismatch`);
    console.log(`[PASS] ${testCase.name}:`, JSON.stringify(result));
  }
  passed += 1;
}

console.log(`\nRan ${passed} JavaScript test cases: ALL PASSED`);
