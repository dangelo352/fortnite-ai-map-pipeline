"use client";

import { useMemo, useState } from "react";

function PromptBlock({ title, text }) {
  return (
    <div className="card">
      <div className="kicker">{title}</div>
      <pre>{text}</pre>
    </div>
  );
}

export default function Dashboard({ initialStatus }) {
  const [genres, setGenres] = useState("survival, social, racing");
  const [count, setCount] = useState(8);
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const top = result?.concepts?.[0] || null;
  const summary = useMemo(() => {
    if (!result?.concepts?.length) return null;
    const totalRevenue = result.concepts.reduce((sum, item) => sum + item.estimated_monthly_revenue_usd, 0);
    return {
      conceptCount: result.concepts.length,
      totalRevenue,
      avgScore: result.concepts.reduce((sum, item) => sum + item.viability_score, 0) / result.concepts.length,
    };
  }, [result]);

  async function onSubmit(event) {
    event.preventDefault();
    setLoading(true);
    setError("");
    try {
      const response = await fetch("/api/generate", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ genres, count }),
      });
      const data = await response.json();
      if (!response.ok) throw new Error(data.error || "Generation failed");
      setResult(data);
    } catch (err) {
      setError(err.message || String(err));
    } finally {
      setLoading(false);
    }
  }

  return (
    <div className="page">
      <section className="hero">
        <div className="badge">Codex-first build lane</div>
        <h1>Fortnite AI Map Pipeline</h1>
        <p>
          Generate UEFN business concepts with the same thesis from the X article: ship fast, optimize
          retention, rank winners, and turn the best concepts into Verse, SEO, and analytics loops.
        </p>
      </section>

      <div className="grid">
        <section className="panel">
          <h2>Generator</h2>
          <p className="status">
            Provider: <strong>{initialStatus.provider}</strong> · Model: <strong>{initialStatus.model}</strong> · Codex auth: <strong>{initialStatus.codexAuth ? "ready" : "missing"}</strong>
          </p>
          <form onSubmit={onSubmit}>
            <div className="form-row">
              <label className="label">Genres</label>
              <textarea className="textarea" value={genres} onChange={(e) => setGenres(e.target.value)} />
            </div>
            <div className="form-row">
              <label className="label">Concept count</label>
              <input className="input" type="number" min="1" max="20" value={count} onChange={(e) => setCount(Number(e.target.value))} />
            </div>
            <button className="button" disabled={loading}>{loading ? "Generating with Codex..." : "Generate concepts"}</button>
          </form>
          {error ? <p className="error">{error}</p> : null}
          <div className="meta-grid">
            <div className="meta-card"><div className="kicker">Auth source</div><div className="value">Server-side Codex CLI</div></div>
            <div className="meta-card"><div className="kicker">Flow</div><div className="value">Prompt → rank → ship</div></div>
          </div>
        </section>

        <section className="results">
          <div className="panel">
            <h2>Results</h2>
            {summary ? (
              <div className="meta-grid">
                <div className="meta-card"><div className="kicker">Ranked concepts</div><div className="value">{summary.conceptCount}</div></div>
                <div className="meta-card"><div className="kicker">Avg viability</div><div className="value">{summary.avgScore.toFixed(1)} / 10</div></div>
                <div className="meta-card"><div className="kicker">Portfolio est. / month</div><div className="value">${Math.round(summary.totalRevenue).toLocaleString()}</div></div>
                <div className="meta-card"><div className="kicker">Top concept</div><div className="value">{top?.map_name || "—"}</div></div>
              </div>
            ) : (
              <p className="status">Run a generation to see ranked concepts, monthly revenue estimates, and prompt kits.</p>
            )}
          </div>

          {result?.concepts?.map((concept, index) => (
            <div className="panel" key={`${concept.map_name}-${index}`}>
              <div className="kicker">Rank #{index + 1}</div>
              <h2>{concept.map_name}</h2>
              <p>{concept.theme}</p>
              <div className="meta-grid">
                <div className="meta-card"><div className="kicker">Viability</div><div className="value">{concept.viability_score} / 10</div></div>
                <div className="meta-card"><div className="kicker">Monthly revenue est.</div><div className="value">${Math.round(concept.estimated_monthly_revenue_usd).toLocaleString()}</div></div>
                <div className="meta-card"><div className="kicker">Session target</div><div className="value">{concept.target_session_minutes} min</div></div>
                <div className="meta-card"><div className="kicker">Complexity</div><div className="value">{concept.verse_complexity}</div></div>
              </div>
              <ul className="list">
                <li><strong>Core loop:</strong> {concept.core_loop}</li>
                <li><strong>Retention hook:</strong> {concept.retention_hook}</li>
                <li><strong>Social mechanic:</strong> {concept.social_mechanic}</li>
                <li><strong>Progression:</strong> {concept.progression_system}</li>
                <li><strong>Risks:</strong> {concept.risk_factors.join(", ")}</li>
              </ul>
              <div className="prompt-grid" style={{ marginTop: 16 }}>
                <PromptBlock title="Verse scaffold prompt" text={concept.prompts.verse} />
                <PromptBlock title="Retention analysis prompt" text={concept.prompts.retention} />
                <PromptBlock title="Metadata / SEO prompt" text={concept.prompts.metadata} />
              </div>
            </div>
          ))}
        </section>
      </div>
    </div>
  );
}
