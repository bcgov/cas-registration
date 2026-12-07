import fs from "fs";
import util from "util";
import path from "path";

const { values } = util.parseArgs({
  options: {
    "dry-run": {
      short: "n",
      type: "boolean",
      default: false,
    },
    quiet: {
      short: "q",
      type: "boolean",
      default: false,
    },
  },
});

// repo root is parent of docs-site/move-docs.ts, define source and target relative to repo root
const __repo_root = path.join(import.meta.dirname, "..");

const SOURCE_DIR = path.join(__repo_root, "docs");
// Changing target to the true Starlight root
const TARGET_DIR = path.join(__repo_root, "docs-site/src/content/docs");

const IMAGE_EXTENSIONS = [".png", ".jpg", ".jpeg", ".gif", ".svg", ".webp"];

interface options {
  dryrun: boolean;
  quiet: boolean;
}

const OPTIONS = {
  dryrun: values["dry-run"],
  quiet: values["quiet"],
};

function syncDirectory(source: string, target: string, options: options) {
  const isDryRun = options.dryrun;
  const isQuiet = options.quiet;

  if (!fs.existsSync(target)) {
    !isQuiet && console.log("mkdir", target);
    !isDryRun && fs.mkdirSync(target, { recursive: true });
  }

  const items = fs.readdirSync(source, { withFileTypes: true }).filter(
    // Any dot-prefixed items are excluded
    (item) => !item.name.startsWith("."),
  );

  items.forEach((item) => {
    const sourcePath = path.join(source as string, item.name);

    const targetPath = path.join(target as string, item.name);

    if (item.isDirectory()) {
      syncDirectory(sourcePath, targetPath, options);
    } else if (item.isFile()) {
      const ext = path.extname(item.name).toLowerCase();

      if (ext === ".md") {
        !isQuiet &&
          console.log(
            `Copying sourcePath: ${sourcePath} to targetPath: ${targetPath}`,
          );
        !isDryRun && fs.copyFileSync(sourcePath, targetPath);
      } else if (IMAGE_EXTENSIONS.includes(ext)) {
        !isQuiet &&
          console.log(
            `Copying sourcePath: ${sourcePath} to targetPath: ${targetPath}`,
          );
        !isDryRun && fs.copyFileSync(sourcePath, targetPath);
      }
    }
  });
}

console.log("📃 Running with options: ", OPTIONS);
console.log("🔄 Syncing docs folder for Starlight site builder");
syncDirectory(SOURCE_DIR, TARGET_DIR, OPTIONS);
console.log("✅ Sync completed!");
