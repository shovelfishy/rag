import type { Metadata } from "next";
import "@fontsource-variable/dm-sans";
import "katex/dist/katex.min.css";
import "./globals.css";

export const metadata: Metadata = {
  title: "RAG Explorer",
  description: "Compare GPT answers with and without passages from Theory of Computation and the Minerva HC Guide.",
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en">
      <body className="bg-paper font-sans text-base/body text-ink">{children}</body>
    </html>
  );
}
