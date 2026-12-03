import { createRequire } from "node:module";
import { describe, expect, it } from "vitest";

type LighthouseConfig = {
  ci: {
    collect: { numberOfRuns: number };
    assert: { aggregationMethod: string };
  };
};

const require = createRequire(import.meta.url);
const config = require("../../lighthouserc.cjs") as LighthouseConfig;

describe("Lighthouse performance contract", () => {
  it("evaluates three runs by their median", () => {
    expect(config.ci.collect.numberOfRuns).toBe(3);
    expect(config.ci.assert.aggregationMethod).toBe("median");
  });
});
