import type { MetadataRoute } from "next";

export default function manifest(): MetadataRoute.Manifest {
  return {
    name: "3T Cooperativa de Trabajo",
    short_name: "3T",
    description: "Trabajo que transforma.",
    start_url: "/",
    display: "standalone",
    background_color: "#F2F1EB",
    theme_color: "#172B27",
    icons: [{ src: "/icon.svg", sizes: "any", type: "image/svg+xml" }],
  };
}
