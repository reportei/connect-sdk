import { readFileSync, writeFileSync, mkdirSync, existsSync, readdirSync, rmSync } from "node:fs";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath } from "node:url";
import { buildApi } from "./ir.ts";
import { emitTypeScript } from "./emit/typescript.ts";
import { emitPython } from "./emit/python.ts";
import { emitPhp } from "./emit/php.ts";
import { emitGo } from "./emit/go.ts";

export type Files = Record<string, string>;

const root = resolve(dirname(fileURLToPath(import.meta.url)), "../..");
const specPath = join(root, "spec/openapi.json");
/** The Connect API serves its own specification; production is what the SDKs describe. */
const SPEC_URL = "https://connect.reportei.com/openapi.json";

const emitters: Record<string, { dir: string; emit: (api: ReturnType<typeof buildApi>) => Files }> = {
  node: { dir: "node/src/generated", emit: emitTypeScript },
  python: { dir: "python/src/reportei_connect/_generated", emit: emitPython },
  php: { dir: "php/src/Generated", emit: emitPhp },
  go: { dir: "go", emit: emitGo },
};

const mode = process.argv[2] ?? "generate";
const only = process.argv.slice(3);

if (mode === "pull") {
  const source = only[0] ?? SPEC_URL;
  let text: string;
  if (/^https?:\/\//.test(source)) {
    const response = await fetch(source);
    if (!response.ok) {
      console.error(`${source} answered ${response.status}`);
      process.exit(1);
    }
    text = await response.text();
  } else {
    text = readFileSync(source, "utf8");
  }
  JSON.parse(text);
  writeFileSync(specPath, text);
  console.log(`spec/openapi.json updated from ${source}`);
  process.exit(0);
}
const api = buildApi(JSON.parse(readFileSync(specPath, "utf8")));
let drift = 0;

for (const [lang, { dir, emit }] of Object.entries(emitters)) {
  if (only.length && !only.includes(lang)) continue;
  const target = join(root, dir);
  const files = emit(api);

  if (mode === "check") {
    for (const [name, content] of Object.entries(files)) {
      const path = join(target, name);
      if (!existsSync(path) || readFileSync(path, "utf8") !== content) {
        console.error(`out of date: ${dir}/${name}`);
        drift++;
      }
    }
    for (const name of generatedFilesIn(target, lang)) {
      if (!(name in files)) {
        console.error(`stale: ${dir}/${name}`);
        drift++;
      }
    }
    continue;
  }

  for (const name of generatedFilesIn(target, lang)) {
    if (!(name in files)) rmSync(join(target, name));
  }
  for (const [name, content] of Object.entries(files)) {
    const path = join(target, name);
    mkdirSync(dirname(path), { recursive: true });
    writeFileSync(path, content);
  }
  console.log(`${lang}: ${Object.keys(files).length} files in ${dir}`);
}

/** Packagist reads composer.json from the repository root, so the PHP package is described there too. */
if (!only.length || only.includes("php")) {
  const dev = JSON.parse(readFileSync(join(root, "php/composer.json"), "utf8"));
  const { "require-dev": _, "autoload-dev": __, scripts: ___, ...published } = dev;
  published.autoload = { "psr-4": { "Reportei\\Connect\\": "php/src/" } };
  const content = JSON.stringify(published, null, 4) + "\n";
  const path = join(root, "composer.json");
  if (mode === "check") {
    if (!existsSync(path) || readFileSync(path, "utf8") !== content) {
      console.error("out of date: composer.json (derived from php/composer.json)");
      drift++;
    }
  } else {
    writeFileSync(path, content);
  }
}

if (mode === "check") {
  if (drift) {
    console.error(`\n${drift} generated file(s) differ from spec/openapi.json. Run: npm run generate (in codegen)`);
    process.exit(1);
  }
  console.log("generated code matches spec/openapi.json");
}

/** Go keeps its generated files beside the hand-written ones, marked by the zz_generated_ prefix. */
function generatedFilesIn(dir: string, lang: string): string[] {
  if (!existsSync(dir)) return [];
  if (lang === "go") return readdirSync(dir).filter((f) => f.startsWith("zz_generated_"));
  return readdirSync(dir, { recursive: true, withFileTypes: true })
    .filter((e) => e.isFile())
    .map((e) => join(e.parentPath ?? (e as any).path, e.name).slice(dir.length + 1))
    .filter((name) => !name.split("/").includes("__pycache__"));
}
