'use client';
/* Eventos para Google Analytics 4 y Meta Pixel. Si no están configurados no hace nada. */
type W = Window & { gtag?: (...a: unknown[]) => void; fbq?: (...a: unknown[]) => void };

export function evento(nombre: 'add_to_cart' | 'begin_checkout' | 'generate_lead' | 'view_item' | 'add_to_wishlist' | 'search', datos: Record<string, unknown> = {}) {
  if (typeof window === 'undefined') return;
  const w = window as W;
  w.gtag?.('event', nombre, { currency: 'ARS', ...datos });
  const meta: Record<string, string> = { add_to_cart: 'AddToCart', begin_checkout: 'InitiateCheckout', generate_lead: 'Lead', view_item: 'ViewContent', add_to_wishlist: 'AddToWishlist', search: 'Search' };
  w.fbq?.('track', meta[nombre], { currency: 'ARS', ...datos });
}
