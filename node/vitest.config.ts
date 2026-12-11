import { defineConfig } from "vitest/config";

// css.postcss is set so Vite doesn't pick up the Laravel app's postcss.config.js two folders up.
export default defineConfig({
  css: { postcss: {} },
  test: { include: ["test/**/*.test.ts"], testTimeout: 15000 },
});
