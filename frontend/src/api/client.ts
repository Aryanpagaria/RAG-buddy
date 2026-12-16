export type ApiError = {
  error: string
  message: string
}

class HttpError extends Error {
  public readonly status: number
  public readonly code: string
  constructor(message: string, status: number, code: string) {
    super(message)
    this.status = status
    this.code = code
    this.name = "HttpError"
  }
}

const API_BASE_URL = (
  import.meta.env.VITE_API_BASE_URL as string | undefined
) ?? "http://localhost:8000"

async function request<T>(path: string, init?: RequestInit): Promise<T> {
  const response = await fetch(`${API_BASE_URL}${path}`, {
    headers: {
      "Content-Type": "application/json",
      ...(init?.headers ?? {}),
    },
    ...init,
  })

  if (!response.ok) {
    let body: ApiError = { error: "request_error", message: `HTTP ${response.status}` }
    try {
      body = (await response.json()) as ApiError
    } catch {
      // Non-JSON error responses fall back to the status-based message.
    }
    throw new HttpError(body.message, response.status, body.error)
  }

  if (response.status === 204) {
    return undefined as unknown as T
  }
  return (await response.json()) as T
}

export const api = {
  getHealth: () => request<{ status: string }>("/health"),
  getReadiness: () => request<{ status: string }>("/ready"),
  getRoot: () =>
    request<{ name: string; version: string; phase: string }>("/"),
}
