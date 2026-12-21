import test from "node:test";
import assert from "node:assert/strict";
import worker, { toLead } from "../src/index.js";

const pilot = { form: "pilot", lang: "fi", name: "Testi", club: "Seura", team: "U18", role: "Päävalmentaja", email: "a@b.fi", phone: "", players: "22", message: "", consent: "on", website: "", page: "/pilotti" };
const contact = { form: "contact", lang: "en", name: "Test", email: "a@b.fi", message: "Hi", page: "/en/pilot" };

const env = (allowed = true) => ({
  SUPABASE_URL: "https://example.supabase.co",
  SUPABASE_SECRET_KEY: "test-key",
  LEAD_LIMIT: { limit: async () => ({ success: allowed }) },
});
const post = (body, e = env(), origin = "https://kiekkoloki.fi") =>
  worker.fetch(new Request("https://kiekkoloki.fi/api/lead", { method: "POST", headers: { Origin: origin }, body: typeof body === "string" ? body : JSON.stringify(body) }), e);

function mockSupabase(t, status = 201) {
  const calls = [];
  t.mock.method(globalThis, "fetch", async (url, init) => { calls.push({ url: String(url), init }); return new Response(null, { status }); });
  return calls;
}

test("valid submissions become rows", () => {
  assert.equal(toLead(pilot).phone, null);
  assert.equal(toLead(pilot).consent, true);
  assert.equal(toLead(contact).lang, "en");
});

test("invalid submissions are rejected", () => {
  assert.equal(toLead(null), null);
  assert.equal(toLead({ ...pilot, form: "constructor" }), null);
  assert.equal(toLead({ ...pilot, club: " " }), null);
  assert.equal(toLead({ ...pilot, consent: undefined }), null);
  assert.equal(toLead({ ...contact, email: "nope" }), null);
  assert.equal(toLead({ ...contact, message: "x".repeat(5001) }), null);
  assert.equal(toLead({ ...contact, name: { a: 1 } }), null);
});

test("a valid post is stored with the key in the apikey header", async (t) => {
  const calls = mockSupabase(t);
  assert.equal((await post(pilot)).status, 200);
  assert.equal(calls[0].url, "https://example.supabase.co/rest/v1/leads");
  assert.equal(calls[0].init.headers.apikey, "test-key");
  assert.equal(JSON.parse(calls[0].init.body).club, "Seura");
});

test("bots, other sites, floods and bad JSON store nothing", async (t) => {
  const calls = mockSupabase(t);
  assert.equal((await post({ ...pilot, website: "spam" })).status, 200);
  assert.equal((await post(pilot, env(), "https://evil.example")).status, 403);
  assert.equal((await post(pilot, env(false))).status, 429);
  assert.equal((await post("{")).status, 400);
  assert.equal(calls.length, 0);
});

test("storage problems are reported as errors", async (t) => {
  t.mock.method(console, "error", () => {});
  mockSupabase(t, 401);
  assert.equal((await post(contact)).status, 502);
  assert.equal((await post(contact, { ...env(), SUPABASE_SECRET_KEY: "" })).status, 503);
});
