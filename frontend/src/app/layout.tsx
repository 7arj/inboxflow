import type { Metadata } from 'next';
import './globals.css';

export const metadata: Metadata = {
  title: 'InboxFlow - AI Agent',
  description: 'Full-stack AI agent with Next.js and FastAPI',
};

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  );
}
