.pragma library

// The same rule as bin/hello-sound's in_quiet_hours (tests/test_quiet_hours.py
// keeps the two in step): whole local hours, start included, end excluded,
// a window may cross midnight, and equal hours mean "never quiet".
function active(hour, start, end) {
  var ok = function(v) { return typeof v === "number" && isFinite(v) && v >= 0 && v <= 23 && Math.floor(v) === v }
  if (!ok(hour) || !ok(start) || !ok(end) || start === end) return false
  return start < end ? hour >= start && hour < end : hour >= start || hour < end
}
