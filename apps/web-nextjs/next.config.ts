import type { NextConfig } from "next";

const nextConfig: NextConfig = {
  reactStrictMode: true,
  // Keep server-only config (env validation, DB URLs) out of the client
  // bundle by default — services talk to apps/web-nextjs only via the
  // control-plane HTTP API, never via direct DB access from this app.
};

export default nextConfig;
