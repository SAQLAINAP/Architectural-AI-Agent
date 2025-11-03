import React, { useState } from "react"

const API_BASE = "http://localhost:8000/api"

export default function App() {
  const [imgUrl, setImgUrl] = useState(null)
  const [estimate, setEstimate] = useState(null)
  const [compliance, setCompliance] = useState(null)
  const [loading, setLoading] = useState(false)

  async function generate() {
    setLoading(true)
    setEstimate(null)
    setCompliance(null)
    try {
      const res = await fetch(`${API_BASE}/generate`)
      const blob = await res.blob()
      const url = URL.createObjectURL(blob)
      setImgUrl(url)
    } catch (e) {
      alert("Generate failed: " + e)
    } finally {
      setLoading(false)
    }
  }

  async function postFileTo(endpoint) {
    if (!imgUrl) return alert("Generate a plan first")
    setLoading(true)
    setEstimate(null)
    setCompliance(null)
    try {
      const blob = await fetch(imgUrl).then(r => r.blob())
      const fd = new FormData()
      fd.append("file", blob, "plan.png")
      const res = await fetch(`${API_BASE}/${endpoint}`, { method: "POST", body: fd })
      const json = await res.json()
      return json
    } catch (e) {
      alert("Request failed: " + e)
      return null
    } finally {
      setLoading(false)
    }
  }

  return (
    <div style={{ maxWidth: 900, margin: "24px auto", fontFamily: "Arial, sans-serif" }}>
      <h1>AI Floor-Plan Generator + Estimator + Compliance</h1>

      <section>
        <h2>1. Generate Floor Plan</h2>
        <button onClick={generate} disabled={loading}>Generate New Plan</button>
        <div style={{ marginTop: 12 }}>
          {imgUrl ? <img src={imgUrl} alt="plan" width={400} style={{ borderRadius: 8 }} /> : <div style={{ width: 400, height: 400, background: "#eee" }} />}
        </div>
      </section>

      <section style={{ marginTop: 24 }}>
        <h2>2. Material & Cost Estimate</h2>
        <button onClick={async () => { const r = await postFileTo('estimate'); setEstimate(r) }} disabled={loading}>Calculate Estimate</button>
        {estimate && (
          <pre style={{ background: "#f7f7f7", padding: 12 }}>{JSON.stringify(estimate, null, 2)}</pre>
        )}
      </section>

      <section style={{ marginTop: 24 }}>
        <h2>3. NBC Compliance Check</h2>
        <button onClick={async () => { const r = await postFileTo('compliance'); setCompliance(r) }} disabled={loading}>Run Compliance Check</button>
        {compliance && (
          <pre style={{ background: "#fff3cd", padding: 12 }}>{JSON.stringify(compliance, null, 2)}</pre>
        )}
      </section>
    </div>
  )
}
