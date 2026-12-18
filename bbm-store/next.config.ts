import type { NextConfig } from 'next';

const urlSupabase = process.env.SUPABASE_URL || process.env.NEXT_PUBLIC_SUPABASE_URL
  || Object.entries(process.env).find(([k, v]) => /_SUPABASE_URL$/.test(k) && v)?.[1];
const supabase = urlSupabase ? new URL(urlSupabase) : null;

const nextConfig: NextConfig = {
  poweredByHeader: false,
  images: {
    formats: ['image/avif', 'image/webp'],
    remotePatterns: supabase ? [{ protocol: 'https', hostname: supabase.hostname, pathname: '/storage/v1/object/public/**' }] : [],
  },
  experimental: { serverActions: { bodySizeLimit: '25mb' } },
  async headers() {
    return [{
      source: '/:path*',
      headers: [
        { key: 'X-Content-Type-Options', value: 'nosniff' },
        { key: 'Referrer-Policy', value: 'strict-origin-when-cross-origin' },
        { key: 'X-Frame-Options', value: 'SAMEORIGIN' },
        { key: 'Permissions-Policy', value: 'camera=(), microphone=(), geolocation=()' },
      ],
    }, {
      source: '/admin/:path*',
      headers: [{ key: 'X-Robots-Tag', value: 'noindex, nofollow' }, { key: 'Cache-Control', value: 'no-store' }],
    }];
  },
};

export default nextConfig;
