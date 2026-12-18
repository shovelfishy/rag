import type { NextConfig } from "next";

const config: NextConfig = {
  devIndicators: false,
  turbopack: {
    rules: {
      "*.css": { loaders: ["@tailwindcss/turbopack"] },
    },
  },
  // Generation on both branches can take longer than the default 30 seconds.
  experimental: { proxyTimeout: 180_000 },
  async rewrites() {
    return [
      { source: "/api/ask", destination: "http://127.0.0.1:8000/ask" },
      { source: "/api/examples", destination: "http://127.0.0.1:8000/examples" },
    ];
  },
};

export default config;
