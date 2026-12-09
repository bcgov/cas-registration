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
    "clear-target": {
      short: "f",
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

const pathFromRepo = (displayPath: string) =>
  path.relative(__repo_root, displayPath);

interface Values {
  "dry-run": boolean;
  quiet: boolean;
  "clear-target": boolean;
}

// Appends frontmatter, if missing. `Title` frontmatter meta is required for Starlight.
function appendMissingFrontmatter(
  mdContent: string,
  template: string | null,
): string {
  if (!mdContent.startsWith("---")) {
    const h1Match = mdContent.match(/^#\s+(.+)$/m);
    let title = "";
    let body = mdContent;
    const templateMeta = template ?? "";

    if (h1Match) {
      title = h1Match[1].trim().replace(/"/g, '\\"');
      body = mdContent.slice(h1Match[0].length);
    }

    return `---\ntitle: "${title}"\n${templateMeta}---\n\n${body}`;
  }

  return mdContent;
}

function copyDirectory(source: string, target: string, options: Values) {
  const isDryRun = options["dry-run"];
  const isQuiet = options["quiet"];

  if (!fs.existsSync(target)) {
    !isQuiet && console.log("mkdir", pathFromRepo(target));
    !isDryRun && fs.mkdirSync(target, { recursive: true });
  }

  const items = fs.readdirSync(source, { withFileTypes: true }).filter(
    // Any dot-prefixed items are excluded
    (item) => !item.name.startsWith("."),
  );

  items.forEach((item) => {
    const sourcePath = path.join(source as string, item.name);

    const targetName = item.name === "README.md" ? "index.md" : item.name;
    const targetPath = path.join(target, targetName);

    if (item.isDirectory()) {
      copyDirectory(sourcePath, targetPath, options);
    } else if (item.isFile()) {
      const ext = path.extname(item.name).toLowerCase();

      if (ext === ".md") {
        let content = fs.readFileSync(sourcePath, "utf-8");

        // Special configuration if this is the root home page
        const isRootIndex = item.name === "README.md" && source === SOURCE_DIR;
        const rootTemplate = "template: splash\neditUrl: false\n";

        content = appendMissingFrontmatter(
          content,
          isRootIndex ? rootTemplate : null,
        );

        !isQuiet &&
          console.log(
            `Copying sourcePath "${pathFromRepo(sourcePath)}" to targetPath "${pathFromRepo(targetPath)}" (adding frontmatter)`,
          );
        !isDryRun && fs.writeFileSync(targetPath, content);
      } else if (IMAGE_EXTENSIONS.includes(ext)) {
        !isQuiet &&
          console.log(
            `Copying sourcePath "${pathFromRepo(item.name)}" to targetPath: "${pathFromRepo(targetPath)}"`,
          );
        !isDryRun && fs.copyFileSync(sourcePath, targetPath);
      }
    }
  });
}

console.log("📃 Running with options: ", JSON.stringify(values));
// Wipe out the target directory to remove any cached files.
if (values["clear-target"] && fs.existsSync(TARGET_DIR)) {
  console.log("🗑️ Clearing target directory: ", pathFromRepo(TARGET_DIR));
  !values["dry-run"] && fs.rmSync(TARGET_DIR, { recursive: true, force: true });
}
console.log("🔄 Copying docs folder for Starlight site builder");
copyDirectory(SOURCE_DIR, TARGET_DIR, values);
console.log("✅ Copy completed!");
