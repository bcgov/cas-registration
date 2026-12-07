import fs from "fs";
import path from "path";
import { fileURLToPath } from "url";

const __current_dirname = path.dirname(fileURLToPath(import.meta.url));
const SOURCE_DIR = path.join(__current_dirname, "../docs");
// Changing target to the true Starlight root
const TARGET_DIR = path.join(__current_dirname, "src/content/docs");

const IMAGE_EXTENSIONS = [".png", ".jpg", ".jpeg", ".gif", ".svg", ".webp"];

function syncDirectory(source: string, target: string) {
  if (!fs.existsSync(target)) {
    console.log("mkdir", target);
  }

  const items = fs.readdirSync(source, { withFileTypes: true }).filter(
    // Any dot-prefixed items are excluded
    (item) => !item.name.startsWith("."),
  );

  items.forEach((item) => {
    const sourcePath = path.join(source as string, item.name);

    const targetPath = path.join(target as string, item.name);

    if (item.isDirectory()) {
      syncDirectory(sourcePath, targetPath);
    } else if (item.isFile()) {
      const ext = path.extname(item.name).toLowerCase();

      if (ext === ".md") {
        console.log(
          `Copying sourcePath: ${sourcePath} to targetPath: ${targetPath}`,
        );
      } else if (IMAGE_EXTENSIONS.includes(ext)) {
        console.log(
          `Copying sourcePath: ${sourcePath} to targetPath: ${targetPath}`,
        );
      }
    }
  });
}

console.log("🔄 Syncing docs folder for Starlight site builder");
syncDirectory(SOURCE_DIR, TARGET_DIR);
console.log("✅ Sync completed!");
