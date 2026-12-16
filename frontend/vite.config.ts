import { defineConfig } from "vite"
import react from "@vitejs/plugin-react"

// The dev server runs on port 5173 (matches CORS_ORIGINS and .env.example).
// The backend API is reached directly at VITE_API_BASE_URL (default
// http://localhost:8000); CORS is configured on the backend to allow the
// dev origin, so no HTTP proxy is required in development.
export default defineConfig({
  plugins: [react()],
  server: {
    port: 5173,
  },
})
