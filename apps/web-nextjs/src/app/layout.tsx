import type { Metadata } from "next";

export const metadata: Metadata = {
  title: "TenderSignal",
  description: "Human-governed AI qualification accelerator for Australian government suppliers."
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en-AU">
      <body>{children}</body>
    </html>
  );
}
