// Dependency-free parity check for the Phase 4 human-readable questionnaire
// and its authoritative JSON instrument specification.
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const questionnairePath = path.join(root, "research", "instruments", "baseline_questionnaire.md");
const specPath = path.join(root, "research", "instruments", "instrument_spec.json");
const consentPath = path.join(root, "research", "instruments", "participant_information_and_consent.md");
const exposurePath = path.join(root, "research", "instruments", "exposure_protocol_and_stimuli.md");
const fail = (message) => {
  console.error(`INSTRUMENT CHECK FAILED: ${message}`);
  process.exit(1);
};

let spec;
try {
  spec = JSON.parse(fs.readFileSync(specPath, "utf8"));
} catch (error) {
  fail(`cannot parse instrument JSON: ${error.message}`);
}

const lines = fs.readFileSync(questionnairePath, "utf8").split(/\r?\n/u);
const markdownItems = [];
let current = null;
for (let index = 0; index < lines.length; index += 1) {
  const line = lines[index].trim();
  const header = line.match(/^\*\*([A-Z]+\d+)\. (.+?)\*\*$/u);
  if (header) {
    current = { id: header[1], prompt: header[2], line: index + 1 };
    markdownItems.push(current);
    continue;
  }
  if (!current) continue;
  if (/^Options(?: \(select all that apply\))?: /u.test(line)) {
    if (current.options) fail(`${current.id} has duplicate Markdown Options lines`);
    current.options = line.replace(/^Options(?: \(select all that apply\))?: /u, "").split(";").map((part) => part.trim().replace(/\.$/u, ""));
  } else if (line.startsWith("Response: ")) {
    if (current.responseDisplay) fail(`${current.id} has duplicate Markdown Response lines`);
    current.responseDisplay = line.slice("Response: ".length).replace(/[.\s]+$/u, "");
  } else if (line.startsWith("Required: ")) {
    current.required = line.slice("Required: ".length).toLowerCase().startsWith("yes");
  }
}

const items = spec.items;
if (!Array.isArray(items)) fail("JSON items must be an array");
const jsonIds = items.map((item) => item.id);
const markdownIds = markdownItems.map((item) => item.id);
if (new Set(jsonIds).size !== jsonIds.length) fail("duplicate item ID in JSON");
if (new Set(markdownIds).size !== markdownIds.length) fail("duplicate item ID in Markdown");
if (JSON.stringify(jsonIds) !== JSON.stringify(markdownIds)) {
  fail(`item IDs/order differ; JSON=${JSON.stringify(jsonIds)}; Markdown=${JSON.stringify(markdownIds)}`);
}

for (let index = 0; index < items.length; index += 1) {
  const item = items[index];
  const human = markdownItems[index];
  if (item.prompt !== human.prompt) fail(`${item.id} prompt differs at Markdown line ${human.line}`);
  if (item.required !== human.required) fail(`${item.id} required/optional status differs`);
  if (Array.isArray(item.options)) {
    if (JSON.stringify(item.options) !== JSON.stringify(human.options)) {
      fail(`${item.id} response options differ at Markdown line ${human.line}`);
    }
  } else if (item.response_display !== human.responseDisplay) {
    fail(`${item.id} response/scoring display differs at Markdown line ${human.line}`);
  }
}

const canonicalArms = ["neutral_control", "educational", "story_form", "promotional"];
if (JSON.stringify(spec.randomization?.arms) !== JSON.stringify(canonicalArms)) {
  fail("randomization arms are not the canonical four arms");
}
if (!spec.construct_terminology?.phase2_q0?.includes("never automatically")) {
  fail("q0 terminology must prohibit automatic mapping from BASE26");
}
if (!spec.qve_specification?.meaning?.includes("not cognitive attention")) {
  fail("QVE must remain explicitly distinct from cognitive attention");
}
const post10 = items.find((item) => item.id === "POST10");
if (!post10?.scoring?.primary_response_distribution_includes?.includes("Not enough information")) {
  fail("POST10 primary distribution must include the separate Not enough information state");
}
if (!post10?.scoring?.missingness?.includes("multiple imputation") || !post10.scoring.missingness.includes("pattern-mixture/tipping-point")) {
  fail("POST10 must retain the documented MAR and MNAR missing-outcome plan");
}
if (!spec.construct_terminology?.baseline_stated_purchase_likelihood || !spec.construct_terminology?.post_exposure_purchase_intention || !spec.construct_terminology?.phase2_q_delta || !spec.construct_terminology?.actual_purchase) {
  fail("baseline intention, post intention, q_delta, and actual purchase must be separately defined");
}

const consent = fs.readFileSync(consentPath, "utf8");
const exposure = fs.readFileSync(exposurePath, "utf8");
for (const phrase of [
  "one of four conditions",
  "assigned at random",
  "qualified visible exposure (QVE)",
  "sequence and timestamps",
  "withdrawal",
  "retained until",
  "optional follow-up",
]) {
  if (!consent.toLowerCase().includes(phrase.toLowerCase())) fail(`participant information omits ${phrase}`);
}
for (const armPhrase of ["neutral screen with no creator message", "educational text message", "first-person story-form text message", "promotional-form text message"]) {
  if (!consent.toLowerCase().includes(armPhrase.toLowerCase())) fail(`participant information omits arm description: ${armPhrase}`);
}
for (const eventName of spec.qve_specification.event_names) {
  if (!exposure.includes(`\`${eventName}\``)) fail(`exposure protocol omits QVE event ${eventName}`);
}
for (const field of spec.qve_specification.required_event_fields) {
  if (!exposure.includes(`\`${field}\``)) fail(`exposure protocol omits event field ${field}`);
}
for (const phrase of ["same research notice", "all four arms", "POST10 first", "assigned participant", "six-state", "multiple imputation", "pattern-mixture/tipping-point"]) {
  if (!exposure.toLowerCase().includes(phrase.toLowerCase())) fail(`exposure protocol omits ${phrase}`);
}

console.log(`OK: ${items.length} unique items; item parity, four arms, consent alignment, QVE event names/fields, q0 terminology and primary outcome order agree.`);
