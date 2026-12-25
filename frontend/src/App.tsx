import { useEffect, useState } from 'react'

interface HealthResponse {
  status: string
  service: string
  version: string
  environment: string
  timestamp: string
}

const API_BASE_URL =
  import.meta.env.VITE_API_BASE_URL ?? 'http://127.0.0.1:8000'

async function fetchHealth(signal?: AbortSignal): Promise<HealthResponse> {
  const response = await fetch(`${API_BASE_URL}/health`, { signal })
  if (!response.ok) {
    throw new Error(`HTTP ${response.status} ${response.statusText}`)
  }
  return response.json() as Promise<HealthResponse>
}

function App() {
  const [health, setHealth] = useState<HealthResponse | null>(null)
  const [error, setError] = useState<string | null>(null)
  const [loading, setLoading] = useState(true)
  const [attempt, setAttempt] = useState(0)

  const handleRetry = () => {
    setLoading(true)
    setError(null)
    setAttempt((n) => n + 1)
  }

  useEffect(() => {
    const controller = new AbortController()
    let active = true

    fetchHealth(controller.signal)
      .then((data) => {
        if (!active) return
        setHealth(data)
        setError(null)
      })
      .catch((err: unknown) => {
        if (!active) return
        if (err instanceof DOMException && err.name === 'AbortError') return
        setHealth(null)
        setError(
          err instanceof Error
            ? err.message
            : 'Unable to reach backend health endpoint.',
        )
      })
      .finally(() => {
        if (active) setLoading(false)
      })

    return () => {
      active = false
      controller.abort()
    }
  }, [attempt])

  return (
    <main className="min-h-screen bg-slate-950 text-slate-100 flex items-center justify-center p-6">
      <section className="w-full max-w-2xl rounded-2xl border border-slate-800 bg-slate-900/80 p-8 shadow-xl">
        <div className="mb-6">
          <span className="inline-block rounded-full border border-emerald-500/30 bg-emerald-500/10 px-3 py-1 text-xs font-medium text-emerald-300">
            Foundation Phase
          </span>
          <h1 className="mt-4 text-3xl font-bold tracking-tight text-white">
            RoadPulse AI
          </h1>
          <p className="mt-2 text-sm text-slate-400">
            AI-Powered Road Inspection, Complaint Generation &amp; Predictive
            Maintenance System
          </p>
        </div>

        <div className="rounded-xl border border-slate-800 bg-slate-950/70 p-5">
          <div className="flex items-center justify-between gap-4">
            <div>
              <h2 className="text-sm font-semibold text-slate-200">
                Backend Health Check
              </h2>
              <p className="mt-1 font-mono text-xs text-slate-400">
                GET {API_BASE_URL}/health
              </p>
            </div>
            <button
              type="button"
              onClick={handleRetry}
              disabled={loading}
              className="rounded-lg bg-slate-800 px-3.5 py-2 text-xs font-medium text-slate-100 transition hover:bg-slate-700 disabled:cursor-not-allowed disabled:opacity-50"
            >
              {loading ? 'Checking...' : 'Retry'}
            </button>
          </div>

          <div className="mt-4 border-t border-slate-800 pt-4 text-sm">
            {loading ? (
              <p className="text-slate-400">Connecting to FastAPI backend...</p>
            ) : health ? (
              <dl className="grid grid-cols-1 gap-3 sm:grid-cols-2">
                <div>
                  <dt className="text-xs text-slate-500">Status</dt>
                  <dd className="font-medium text-emerald-400">
                    {health.status}
                  </dd>
                </div>
                <div>
                  <dt className="text-xs text-slate-500">Service</dt>
                  <dd className="text-slate-200">{health.service}</dd>
                </div>
                <div>
                  <dt className="text-xs text-slate-500">Version</dt>
                  <dd className="font-mono text-slate-200">{health.version}</dd>
                </div>
                <div>
                  <dt className="text-xs text-slate-500">Environment</dt>
                  <dd className="text-slate-200">{health.environment}</dd>
                </div>
              </dl>
            ) : (
              <p className="text-amber-400">
                Backend unreachable ({error}). Start FastAPI with Uvicorn on port
                8000 and click Retry.
              </p>
            )}
          </div>
        </div>
      </section>
    </main>
  )
}

export default App
