const words = (value: string): string[] =>
  value
    .replace(/([a-z0-9])([A-Z])/g, "$1 $2")
    .replace(/([A-Z]+)([A-Z][a-z])/g, "$1 $2")
    .split(/[^A-Za-z0-9]+/)
    .filter(Boolean);

export const pascal = (value: string): string =>
  words(value)
    .map((w) => w[0].toUpperCase() + w.slice(1))
    .join("");

export const camel = (value: string): string => {
  const p = pascal(value);
  return p[0].toLowerCase() + p.slice(1);
};

export const snake = (value: string): string => words(value).map((w) => w.toLowerCase()).join("_");

/** Go initialisms, so generated identifiers read as `CustomerID` and `URL`. */
const GO_INITIALISMS = new Set(["id", "url", "uuid", "api", "http", "json", "llm", "mcp", "sql", "ip", "ui", "uri"]);

export const goName = (value: string): string =>
  words(value)
    .map((w) => (GO_INITIALISMS.has(w.toLowerCase()) ? w.toUpperCase() : w[0].toUpperCase() + w.slice(1)))
    .join("");
