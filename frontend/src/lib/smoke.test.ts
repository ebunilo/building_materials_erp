import { describe, expect, it } from "vitest";

describe("frontend smoke", () => {
  it("boots the test runner", () => {
    expect(1 + 1).toBe(2);
  });
});
