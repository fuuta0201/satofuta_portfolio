import { URL } from "node:url";
import { defineConfig } from "astro/config";

const siteUrl = process.env.SITE_URL;
const site = siteUrl ? URL.parse(siteUrl) : undefined;
const originPattern = /^https?:\/\/[^/?#\\\s@]+\/?$/i;

if (siteUrl && (!site || !originPattern.test(siteUrl))) {
  throw new Error("SITE_URLにはHTTPまたはHTTPSのオリジンを指定してください。");
}

export default defineConfig({
  output: "static",
  ...(site ? { site: site.origin } : {}),
});
