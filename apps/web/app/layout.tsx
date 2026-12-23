import type { Metadata, Viewport } from "next";
import type { ReactNode } from "react";
import "./globals.css";

export const metadata: Metadata = {
  title: "A.R.C.H.I.E. | Your thinking space",
  description: "A local-first personal assistant for everyday thinking.",
};

export const viewport: Viewport = {
  themeColor: "#0c1118",
  colorScheme: "dark",
};

export default function RootLayout({
  children,
}: Readonly<{
  children: ReactNode;
}>) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  );
}
