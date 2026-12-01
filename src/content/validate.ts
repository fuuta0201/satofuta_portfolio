import { existsSync, readFileSync } from "node:fs";
import { resolve } from "node:path";
import type { Work } from "./schema";

interface WorkEntry {
  id: string;
  data: Work;
}

interface ProfileEntry {
  id: string;
  data: {
    id: string;
    socialLinks: Array<{ service: string; isPublic: boolean }>;
  };
}

const requiredWorkContracts = new Map<
  string,
  { order: number; mediaKind: Work["media"]["kind"] }
>([
  ["freestyle", { order: 1, mediaKind: "image" }],
  ["app-design-harness", { order: 2, mediaKind: "diagram" }],
  ["envsample", { order: 3, mediaKind: "terminal" }],
  ["my-ramen", { order: 4, mediaKind: "image" }],
]);

function assertImageSource(
  workId: string,
  variant: "desktop" | "mobile",
  source: { src: string; width: number; height: number },
): void {
  const assetPath = resolve(process.cwd(), "public", source.src.slice(1));
  if (!existsSync(assetPath)) {
    throw new Error(
      `Work image is missing: ${workId}.${variant} ${source.src}`,
    );
  }

  const image = readFileSync(assetPath);
  const isPng = image.subarray(1, 4).toString("ascii") === "PNG";
  if (!isPng || image.length < 24) {
    throw new Error(`Work image must be a valid PNG: ${source.src}`);
  }

  const width = image.readUInt32BE(16);
  const height = image.readUInt32BE(20);
  if (width !== source.width || height !== source.height) {
    throw new Error(
      `Work image dimensions do not match: ${source.src} ` +
        `${width}x${height} != ${source.width}x${source.height}`,
    );
  }
}

export function assertProfileCollection(entries: ProfileEntry[]): void {
  if (entries.length !== 1 || entries[0]?.id !== "profile") {
    throw new Error("Profile collection must contain exactly profile.json");
  }
  if (entries[0].data.id !== entries[0].id) {
    throw new Error("Profile ID must match its filename");
  }
  if (
    !entries[0].data.socialLinks.some(
      (link) => link.service === "github" && link.isPublic,
    )
  ) {
    throw new Error("Profile must contain a public GitHub link");
  }
}

export function assertWorkCollection(entries: WorkEntry[]): void {
  if (entries.length !== requiredWorkContracts.size) {
    throw new Error(
      `Works collection must contain ${requiredWorkContracts.size} entries`,
    );
  }

  const orders = new Set<number>();
  const ids = new Set<string>();

  for (const entry of entries) {
    if (entry.id !== entry.data.id) {
      throw new Error(
        `Work ID must match its filename: ${entry.id} != ${entry.data.id}`,
      );
    }
    const contract = requiredWorkContracts.get(entry.id);
    if (!contract) {
      throw new Error(`Unexpected Work ID: ${entry.id}`);
    }
    ids.add(entry.id);
    if (entry.data.order !== contract.order) {
      throw new Error(`Work order does not match its contract: ${entry.id}`);
    }
    if (entry.data.media.kind !== contract.mediaKind) {
      throw new Error(
        `Work media kind does not match its contract: ${entry.id}`,
      );
    }
    if (orders.has(entry.data.order)) {
      throw new Error(`Work order must be unique: ${entry.data.order}`);
    }
    orders.add(entry.data.order);

    if (entry.data.media.kind === "image") {
      assertImageSource(entry.id, "desktop", entry.data.media.desktop);
      assertImageSource(entry.id, "mobile", entry.data.media.mobile);
    }
  }

  for (const requiredId of requiredWorkContracts.keys()) {
    if (!ids.has(requiredId)) {
      throw new Error(`Required Work is missing: ${requiredId}`);
    }
  }

  const expectedOrders = Array.from(
    { length: entries.length },
    (_, index) => index + 1,
  );
  const actualOrders = [...orders].sort((a, b) => a - b);
  if (actualOrders.some((order, index) => order !== expectedOrders[index])) {
    throw new Error("Work order must be contiguous and start at 1");
  }
}
