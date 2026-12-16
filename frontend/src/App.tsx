import { useEffect, useState } from "react"
import { api } from "./api/client"

type RequestStatus = "idle" | "loading" | "success" | "error"

export default function App() {
  const [health, setHealth] = useState<{ status: string } | null>(null)
  const [healthStatus, setHealthStatus] = useState<RequestStatus>("idle")
  const [healthError, setHealthError] = useState<string | null>(null)

  useEffect(() => {
    let cancelled = false
    setHealthStatus("loading")
    setHealthError(null)

    api.getHealth()
      .then((data) => {
        if (!cancelled) {
          setHealth(data)
          setHealthStatus("success")
        }
      })
      .catch((error) => {
        if (!cancelled) {
          setHealthError(error.message ?? "Unknown error")
          setHealthStatus("error")
        }
      })

    return () => {
      cancelled = true
    }
  }, [])

  return (
    <div style={{ fontFamily: "system-ui, sans-serif", padding: 24 }}>
      <header>
        <h1>Technical Intelligence RAG</h1>
        <p>Phase 1 — repository foundation and runnable skeleton</p>
      </header>
      <section style={{ marginTop: 32 }}>
        <h2>Backend health</h2>
        {healthStatus === "loading" && (
          <p>Loading backend health&hellip;</p>
        )}
        {healthStatus === "success" && health && (
          <p>Backend status: <strong>{health.status}</strong></p>
        )}
        {healthStatus === "error" && (
          <p style={{ color: "#b00020" }}>Backend error: {healthError}</p>
        )}
        {healthStatus === "idle" && <p>Idle.</p>}
      </section>
      <section style={{ marginTop: 32, borderTop: "1px solid #ccc", paddingTop: 16 }}>
        <h3>API boundary</h3>
        <p>
          Configured via <code>VITE_API_BASE_URL</code> (default{" "}
          <code>http://localhost:8000</code>). The backend allows this dev
          origin through CORS.
        </p>
      </section>
    </div>
  )
}
