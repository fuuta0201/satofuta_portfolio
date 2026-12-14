import { defineCollection } from "astro:content";
import { glob } from "astro/loaders";
import { profileSchema, workSchema } from "./content/schema";

const works = defineCollection({
  loader: glob({ base: "./src/content/works", pattern: "**/*.json" }),
  schema: workSchema,
});

const site = defineCollection({
  loader: glob({ base: "./src/content/site", pattern: "**/*.json" }),
  schema: profileSchema,
});

export const collections = { site, works };
