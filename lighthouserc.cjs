module.exports = {
  ci: {
    collect: {
      startServerCommand:
        "node_modules/.bin/astro preview --ignore-lock --host 127.0.0.1",
      startServerReadyPattern: "Local",
      url: ["http://127.0.0.1:4321/", "http://127.0.0.1:4321/works/"],
      numberOfRuns: 3,
      settings: {
        chromeFlags: "--headless --no-sandbox",
      },
    },
    assert: {
      aggregationMethod: "median",
      assertions: {
        "categories:accessibility": ["error", { minScore: 1 }],
        "categories:best-practices": ["error", { minScore: 0.9 }],
        "categories:performance": ["error", { minScore: 0.9 }],
        "categories:seo": ["error", { minScore: 0.9 }],
        "cumulative-layout-shift": ["error", { maxNumericValue: 0.1 }],
        "largest-contentful-paint": ["error", { maxNumericValue: 2_500 }],
        "total-blocking-time": ["error", { maxNumericValue: 200 }],
      },
    },
    upload: {
      target: "filesystem",
      outputDir: ".lighthouseci",
    },
  },
};
