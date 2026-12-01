import { existsSync, readFileSync, readdirSync, statSync } from "node:fs";
import { extname, join, resolve } from "node:path";

const root = resolve(import.meta.dirname, "..");
const dist = join(root, "dist");
const requiredFiles = [
  "index.html",
  "works/index.html",
  "404.html",
  "favicon.svg",
];

for (const relativePath of requiredFiles) {
  if (!existsSync(join(dist, relativePath))) {
    throw new Error(`Static artifact is missing ${relativePath}`);
  }
}

const walk = (directory) =>
  readdirSync(directory).flatMap((name) => {
    const path = join(directory, name);
    return statSync(path).isDirectory() ? walk(path) : [path];
  });

const artifactFiles = walk(dist);
const htmlFiles = artifactFiles.filter((path) => extname(path) === ".html");
for (const htmlPath of htmlFiles) {
  const html = readFileSync(htmlPath, "utf8");

  if (html.includes("<script")) {
    throw new Error(
      `Default static build must not ship client scripts: ${htmlPath}`,
    );
  }

  for (const match of html.matchAll(/(?:href|src|srcset)="([^"]+)"/g)) {
    const reference = match[1].split(/[?#]/)[0];
    if (!reference.startsWith("/")) continue;

    const candidate = reference.endsWith("/")
      ? join(dist, reference, "index.html")
      : extname(reference)
        ? join(dist, reference)
        : join(dist, reference, "index.html");

    if (!existsSync(candidate)) {
      throw new Error(`Broken static reference in ${htmlPath}: ${reference}`);
    }
  }
}

for (const artifactPath of artifactFiles) {
  if (extname(artifactPath) !== ".js") continue;
  const source = readFileSync(artifactPath, "utf8");
  if (
    artifactPath.includes("PerformanceProbe") ||
    source.includes("__WEB_VITALS__") ||
    source.includes("vitalsProbe")
  ) {
    throw new Error(
      `Performance probe leaked into static artifact: ${artifactPath}`,
    );
  }
}

for (const filename of ["_worker.js", "worker.js", "server.js"]) {
  if (existsSync(join(dist, filename))) {
    throw new Error(
      `Unexpected server runtime in static artifact: ${filename}`,
    );
  }
}

const wranglerSource = readFileSync(
  join(root, "wrangler.jsonc"),
  "utf8",
).replace(/,\s*([}\]])/g, "$1");
const wrangler = JSON.parse(wranglerSource);
if (
  wrangler.assets?.directory !== "./dist/" ||
  wrangler.assets?.html_handling !== "auto-trailing-slash" ||
  wrangler.assets?.not_found_handling !== "404-page"
) {
  throw new Error(
    "Wrangler must serve dist with trailing slashes and the custom 404 contract",
  );
}

console.log(
  `Static artifact verified: ${htmlFiles.length} HTML files and all local references resolve.`,
);
