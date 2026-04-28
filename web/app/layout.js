export const metadata = {
  title: "Fortnite AI Map Pipeline",
  description: "Codex-first web UI for generating and ranking Fortnite / UEFN map concepts.",
};

import "./globals.css";

export default function RootLayout({ children }) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  );
}
