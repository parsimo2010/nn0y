import assert from "node:assert/strict";
import { test } from "node:test";

import { fromPower, fromSwr } from "../assets/js/swr.js";

const closeTo = (actual, expected) => assert.ok(Math.abs(actual - expected) < 1e-10, `${actual} ≠ ${expected}`);

test("a perfect match reflects no power and incurs no mismatch loss", () => {
  const match = { swr: 1, reflectedFraction: 0, mismatchDb: 0 };
  assert.deepEqual(fromSwr(1), match);
  assert.deepEqual(fromPower(100, 0), match);
});

test("2:1 SWR reflects one ninth of forward power", () => {
  const result = fromSwr(2);
  closeTo(result.reflectedFraction, 1 / 9);
  closeTo(result.mismatchDb, 0.511525224473813);
});

test("100 W forward and 25 W reflected give 3:1 SWR", () => {
  const result = fromPower(100, 25);
  closeTo(result.swr, 3);
  closeTo(result.reflectedFraction, 0.25);
  closeTo(result.mismatchDb, 1.2493873660829993);
  assert.deepEqual(result, fromSwr(3));
});

test("fully reflected power gives infinite SWR and loss", () => {
  assert.deepEqual(fromPower(50, 50), { swr: Infinity, reflectedFraction: 1, mismatchDb: Infinity });
});

test("finite near-total mismatches do not round up to infinite loss", () => {
  assert.ok(Number.isFinite(fromSwr(1e16).mismatchDb));
  assert.ok(Number.isFinite(fromPower(1, 1 - Number.EPSILON / 2).swr));
});

test("invalid ratios and power readings are rejected", () => {
  for (const value of [0.9, NaN, Infinity, "2"]) {
    assert.throws(() => fromSwr(value), RangeError);
  }
  for (const [forward, reflected] of [[0, 0], [-1, 0], [50, -1], [50, 51], [Infinity, 0], [50, NaN]]) {
    assert.throws(() => fromPower(forward, reflected), RangeError);
  }
});
