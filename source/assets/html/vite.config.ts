import { resolve } from "node:path";
import { defineConfig } from "vite";

export default defineConfig({
  build: {
    lib: {
      entry: resolve(import.meta.dirname, "index.ts"),
      name: "html",
      fileName: "html",
      formats: ["es"],
    },
    manifest: true,
  },
});
