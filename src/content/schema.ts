import { z } from "astro/zod";

const httpsUrlSchema = z.url().refine(
  (value) => {
    try {
      return new URL(value).protocol === "https:";
    } catch {
      return false;
    }
  },
  { message: "External links must use HTTPS" },
);

export const externalLinkSchema = z.object({
  service: z.enum(["github", "live-site", "live-app", "zenn", "qiita"]),
  label: z.string().min(1),
  href: httpsUrlSchema,
  accessibleLabel: z.string().min(1),
  isPublic: z.boolean(),
});

const imageSourceSchema = z.object({
  src: z.string().regex(/^\/images\/works\/[a-z0-9-]+\.webp$/),
  width: z.number().int().positive(),
  height: z.number().int().positive(),
});

export const workSchema = z.object({
  id: z.string().regex(/^[a-z0-9-]+$/),
  order: z.number().int().min(1),
  title: z.string().min(1),
  displayTitle: z.tuple([z.string().min(1), z.string().min(1)]).optional(),
  type: z.string().min(1),
  year: z.number().int().min(2000).optional(),
  summary: z.string().min(1),
  role: z.array(z.string().min(1)).min(1),
  technologies: z.array(z.string().min(1)).min(1),
  links: z.array(externalLinkSchema).default([]),
  media: z.discriminatedUnion("kind", [
    z.object({
      kind: z.literal("image"),
      purpose: z.literal("work-preview"),
      decorative: z.literal(false),
      alt: z.string().min(1),
      desktop: imageSourceSchema,
      mobile: imageSourceSchema,
    }),
    z.object({
      kind: z.enum(["diagram", "terminal"]),
      purpose: z.literal("work-explanation"),
      decorative: z.literal(false),
      label: z.string().min(1),
      aspectRatio: z.string().regex(/^\d+\s*\/\s*\d+$/),
    }),
  ]),
});

export const profileSchema = z.object({
  id: z.literal("profile"),
  name: z.string().min(1),
  displayName: z.tuple([z.string().min(1), z.string().min(1)]),
  role: z.string().min(1),
  heroStatement: z.tuple([z.string().min(1), z.string().min(1)]),
  headline: z.tuple([z.string().min(1), z.string().min(1)]),
  introduction: z.string().min(1),
  background: z.string().min(1),
  interests: z.array(z.string().min(1)).min(1),
  socialLinks: z.array(externalLinkSchema),
});

export type Work = z.infer<typeof workSchema>;
export type Profile = z.infer<typeof profileSchema>;
