// Kiekkoloki website Worker. Static pages come from public/; this handles only /api/lead,
// which stores pilot sign-ups and contact messages in the Supabase table "leads".

const MAX_BODY = 20000; // characters
const REQUIRED = {
  pilot: ["name", "club", "team", "role", "email", "consent"],
  contact: ["name", "email", "message"],
};
const MAX_LENGTH = { name: 200, club: 200, team: 50, role: 100, email: 254, phone: 50, players: 20, message: 5000, consent: 10, page: 200 };

const reply = (status, body) => Response.json(body, { status, headers: { "Cache-Control": "no-store" } });

// Returns the row to store, or null if the submission is not valid.
export function toLead(data) {
  if (!data || typeof data !== "object" || !Object.hasOwn(REQUIRED, data.form)) return null;
  const lead = { form: data.form, lang: data.lang === "en" ? "en" : "fi" };
  for (const [field, max] of Object.entries(MAX_LENGTH)) {
    const value = data[field] ?? "";
    if (typeof value !== "string" || value.length > max) return null;
    lead[field] = value.trim() || null;
  }
  if (REQUIRED[data.form].some((field) => !lead[field])) return null;
  if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(lead.email)) return null;
  lead.consent = Boolean(lead.consent);
  return lead;
}

async function handleLead(request, env) {
  if (request.method !== "POST") return reply(405, { error: "method" });
  if (request.headers.get("Origin") !== new URL(request.url).origin) return reply(403, { error: "origin" });

  const { success } = await env.LEAD_LIMIT.limit({ key: request.headers.get("CF-Connecting-IP") || "unknown" });
  if (!success) return reply(429, { error: "rate" });

  const text = await request.text();
  if (text.length > MAX_BODY) return reply(413, { error: "size" });
  let data;
  try { data = JSON.parse(text); } catch { return reply(400, { error: "json" }); }
  if (data?.website) return reply(200, { ok: true }); // honeypot filled: drop bots silently

  const lead = toLead(data);
  if (!lead) return reply(400, { error: "fields" });

  if (!env.SUPABASE_URL || !env.SUPABASE_SECRET_KEY) {
    console.error("SUPABASE_URL or SUPABASE_SECRET_KEY is not set");
    return reply(503, { error: "config" });
  }
  try {
    const res = await fetch(new URL("/rest/v1/leads", env.SUPABASE_URL), {
      method: "POST",
      headers: { apikey: env.SUPABASE_SECRET_KEY, "Content-Type": "application/json", Prefer: "return=minimal" },
      body: JSON.stringify(lead),
    });
    if (!res.ok) {
      // Log only the status: the error body can repeat the person's details.
      console.error("Supabase insert failed with status", res.status);
      return reply(502, { error: "store" });
    }
  } catch {
    console.error("Supabase could not be reached");
    return reply(502, { error: "store" });
  }
  return reply(200, { ok: true });
}

export default {
  async fetch(request, env) {
    if (new URL(request.url).pathname === "/api/lead") return handleLead(request, env);
    return env.ASSETS.fetch(request);
  },
};
