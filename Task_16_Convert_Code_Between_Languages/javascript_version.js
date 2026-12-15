/**
 * Student Grade Calculator - Converted JavaScript Implementation (Node.js)
 * Equivalent logic to python_version.py.
 */

function validateMark(value) {
  if (typeof value === "boolean" || value === null || value === undefined) {
    throw new Error("Mark must be a number between 0 and 100.");
  }

  if (typeof value === "string" && value.trim() === "") {
    throw new Error("Mark cannot be empty.");
  }

  const mark = Number(value);
  if (!Number.isFinite(mark)) {
    throw new Error("Invalid input: mark must be numeric.");
  }

  if (mark < 0 || mark > 100) {
    throw new Error("Mark must be between 0 and 100.");
  }

  return mark;
}

function determineGrade(average) {
  if (average >= 90) return "A";
  if (average >= 75) return "B";
  if (average >= 60) return "C";
  if (average >= 50) return "D";
  return "Fail";
}

function roundToTwo(num) {
  return Number(num.toFixed(2));
}

function calculateGradeReport(marks) {
  if (!Array.isArray(marks) || marks.length === 0) {
    throw new Error("Marks list cannot be empty.");
  }

  const validated = marks.map((item) => validateMark(item));
  const rawTotal = validated.reduce((acc, cur) => acc + cur, 0);
  const total = roundToTwo(rawTotal);
  const average = roundToTwo(total / validated.length);
  const grade = determineGrade(average);

  return {
    total,
    average,
    grade,
  };
}

function main() {
  const sampleMarks = [85, 90, 95];
  const report = calculateGradeReport(sampleMarks);
  console.log("Student Grade Calculator (JavaScript)");
  console.log("Marks:", sampleMarks);
  console.log("Total:", report.total);
  console.log("Average:", report.average);
  console.log("Grade:", report.grade);
}

if (require.main === module) {
  main();
}

module.exports = {
  validateMark,
  determineGrade,
  calculateGradeReport,
};
