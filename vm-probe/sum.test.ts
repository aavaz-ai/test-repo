import { expect, test } from "bun:test";
import { sum } from "./sum";

test("sum(2, 3) === 5", () => {
  expect(sum(2, 3)).toBe(5);
});
