import { existsSync, readFileSync } from "node:fs";
import { resolve } from "node:path";
import type { Profile, Work } from "./schema";

interface WorkEntry {
  id: string;
  data: Work;
}

interface ProfileEntry {
  id: string;
  data: Profile;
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
  const dimensions = readWebpDimensions(image);
  if (!dimensions) {
    throw new Error(`Work image must be a valid WebP: ${source.src}`);
  }

  if (
    dimensions.width !== source.width ||
    dimensions.height !== source.height
  ) {
    throw new Error(
      `Work image dimensions do not match: ${source.src} ` +
        `${dimensions.width}x${dimensions.height} != ` +
        `${source.width}x${source.height}`,
    );
  }
}

function readWebpDimensions(
  image: Buffer,
): { width: number; height: number } | null {
  if (
    image.length < 30 ||
    image.subarray(0, 4).toString("ascii") !== "RIFF" ||
    image.subarray(8, 12).toString("ascii") !== "WEBP"
  ) {
    return null;
  }

  const chunk = image.subarray(12, 16).toString("ascii");
  if (chunk === "VP8 ") {
    if (image.subarray(23, 26).toString("hex") !== "9d012a") {
      return null;
    }
    return {
      width: image.readUInt16LE(26) & 0x3fff,
      height: image.readUInt16LE(28) & 0x3fff,
    };
  }
  if (chunk === "VP8L" && image[20] === 0x2f) {
    const bits = image.readUInt32LE(21);
    return {
      width: (bits & 0x3fff) + 1,
      height: ((bits >>> 14) & 0x3fff) + 1,
    };
  }
  if (chunk === "VP8X") {
    return {
      width: image.readUIntLE(24, 3) + 1,
      height: image.readUIntLE(27, 3) + 1,
    };
  }
  return null;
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
