import nextCoreWebVitals from "eslint-config-next/core-web-vitals";
import nextTypescript from "eslint-config-next/typescript";

const config = [
  ...nextCoreWebVitals,
  ...nextTypescript,
  {
    rules: {
      // Business rules (eligibility, scoring) must never be re-implemented
      // in a component — this app calls the control-plane API. Reviewers
      // should treat any non-trivial conditional in src/app as a smell.
    }
  },
  {
    ignores: [".next/", "node_modules/", "coverage/"]
  }
];

export default config;
