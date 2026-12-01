import { describe, expect, it } from "vitest";
import { profileSchema, workSchema, type Work } from "./schema";
import { assertProfileCollection, assertWorkCollection } from "./validate";

const publicLink = {
  service: "github" as const,
  label: "GitHub",
  href: "https://github.com/example/example",
  accessibleLabel: "GitHub（新しいタブで開く）",
  isPublic: true,
};

const diagramMedia = {
  kind: "diagram" as const,
  purpose: "work-explanation" as const,
  decorative: false as const,
  label: "Development flow",
  aspectRatio: "8 / 5",
};

const imageMedia = (name: "freestyle" | "my-ramen") => ({
  kind: "image" as const,
  purpose: "work-preview" as const,
  decorative: false as const,
  alt: `${name} preview`,
  desktop: {
    src: `/images/works/${name}-desktop.png`,
    width: 2400,
    height: 1500,
  },
  mobile: {
    src: `/images/works/${name}-mobile.png`,
    width: 700,
    height: 1428,
  },
});

const work = (id: string, order: number, media: Work["media"]): Work =>
  workSchema.parse({
    id,
    order,
    title: id,
    type: "Web application",
    summary: "A valid work fixture.",
    role: ["Engineering"],
    technologies: ["Astro"],
    links: [publicLink],
    media,
  });

type WorkEntry = { id: string; data: Work };
type WorkFixtures = [WorkEntry, WorkEntry, WorkEntry, WorkEntry];

const validWorks = (): WorkFixtures => [
  { id: "freestyle", data: work("freestyle", 1, imageMedia("freestyle")) },
  {
    id: "app-design-harness",
    data: work("app-design-harness", 2, diagramMedia),
  },
  {
    id: "envsample",
    data: work("envsample", 3, { ...diagramMedia, kind: "terminal" }),
  },
  { id: "my-ramen", data: work("my-ramen", 4, imageMedia("my-ramen")) },
];

describe("portfolio content contract", () => {
  it("accepts optional work links but rejects unsafe external protocols", () => {
    const withoutLinks = workSchema.parse({
      ...validWorks()[1].data,
      links: undefined,
    });
    expect(withoutLinks.links).toEqual([]);
    expect(() =>
      workSchema.parse({
        ...validWorks()[1].data,
        links: [{ ...publicLink, href: "javascript:alert(1)" }],
      }),
    ).toThrow(/HTTPS/);
  });

  it("requires the approved four Works, order, IDs, and media kinds", () => {
    expect(() => assertWorkCollection(validWorks().slice(0, 3))).toThrow(
      /must contain 4 entries/,
    );
    const swappedOrder = validWorks();
    swappedOrder[0] = {
      ...swappedOrder[0],
      data: { ...swappedOrder[0].data, order: 2 },
    };
    swappedOrder[1] = {
      ...swappedOrder[1],
      data: { ...swappedOrder[1].data, order: 1 },
    };
    expect(() => assertWorkCollection(swappedOrder)).toThrow(
      /order does not match/,
    );
    const wrongMedia = validWorks();
    wrongMedia[0] = {
      ...wrongMedia[0],
      data: { ...wrongMedia[0].data, media: diagramMedia },
    };
    expect(() => assertWorkCollection(wrongMedia)).toThrow(/media kind/);
  });

  it("verifies required image existence and dimensions", () => {
    expect(() => assertWorkCollection(validWorks())).not.toThrow();
    const missingImage = validWorks();
    const media = missingImage[0].data.media;
    if (media.kind !== "image") throw new Error("invalid test fixture");
    missingImage[0] = {
      ...missingImage[0],
      data: {
        ...missingImage[0].data,
        media: {
          ...media,
          desktop: { ...media.desktop, src: "/images/works/missing.png" },
        },
      },
    };
    expect(() => assertWorkCollection(missingImage)).toThrow(
      /image is missing/,
    );
  });

  it("requires exactly one profile with a public GitHub link", () => {
    const profile = profileSchema.parse({
      id: "profile",
      name: "Futa Sato",
      role: "Engineer",
      headline: "Headline",
      introduction: "Introduction",
      interests: ["Web"],
      socialLinks: [publicLink],
    });
    expect(() =>
      assertProfileCollection([{ id: "profile", data: profile }]),
    ).not.toThrow();
    expect(() =>
      assertProfileCollection([
        { id: "profile", data: profile },
        { id: "profile-copy", data: profile },
      ]),
    ).toThrow(/exactly profile.json/);
    expect(() =>
      assertProfileCollection([
        {
          id: "profile",
          data: {
            ...profile,
            socialLinks: [{ ...publicLink, isPublic: false }],
          },
        },
      ]),
    ).toThrow(/public GitHub/);
  });
});
