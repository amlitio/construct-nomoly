import type { Metadata } from 'next';

export const metadata: Metadata = {
  title: 'FL Construction Anomaly Map',
  description: 'Florida construction contractor permit and entity anomaly signals',
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en">
      <head>
        <link href="https://api.mapbox.com/mapbox-gl-js/v3.5.2/mapbox-gl.css" rel="stylesheet" />
      </head>
      <body style={{ margin: 0, fontFamily: 'system-ui, sans-serif', background: '#f9f9f9' }}>
        {children}
      </body>
    </html>
  );
}
