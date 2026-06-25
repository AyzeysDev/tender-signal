import { z } from "zod";

/**
 * Server-side environment contract for this app. Validated once at import
 * time so a missing/misconfigured variable fails fast at boot, not on the
 * first request that happens to touch it.
 */
const serverEnvSchema = z.object({
  NEXT_PUBLIC_CONTROL_PLANE_URL: z.string().url().default("http://localhost:5080")
});

export const env = serverEnvSchema.parse({
  NEXT_PUBLIC_CONTROL_PLANE_URL: process.env.NEXT_PUBLIC_CONTROL_PLANE_URL
});
