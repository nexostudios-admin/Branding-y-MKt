import type { MetadataRoute } from "next";
import { BASE } from "@/lib/base";

export default function manifest(): MetadataRoute.Manifest {
  return {
    name: "3T Cooperativa de Trabajo",
    short_name: "3T",
    description: "Trabajo que transforma.",
    start_url: `${BASE}/`,
    display: "standalone",
    background_color: "#F2F1EB",
    theme_color: "#172B27",
    icons: [{ src: `${BASE}/icon.svg`, sizes: "any", type: "image/svg+xml" }],
  };
}

export const dynamic = "force-static";
