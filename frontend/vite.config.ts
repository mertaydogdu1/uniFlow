import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";

export default defineConfig({
  plugins: [react()],
  server: {
    port: 5173,
    // Backend'e bağlanınca /api istekleri FastAPI'ye yönlendirilir (madde 4–5 sonrası).
    proxy: { "/api": "http://localhost:8000" },
  },
});
