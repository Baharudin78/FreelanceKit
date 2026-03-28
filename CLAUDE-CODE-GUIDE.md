# CLAUDE-CODE-GUIDE.md
# Panduan Lengkap: Develop FreelanceKit dengan Claude Code

---

## 1. SETUP AWAL

### Pertama kali buka project:
```bash
cd ~/freelance-kit
claude
```

### Prompt pertama ke Claude Code:
```
Ini project FreelanceKit — AI sales toolkit untuk freelancer yang jalan
sebagai Claude Code custom skills. Baca semua file di project ini dulu:
- sales/SKILL.md (orchestrator)
- skills/ (semua sub-skills)
- agents/ (parallel agents)
- scripts/ (Python utilities)
- templates/ (output templates)
- config/profile.yaml (user config)
- examples/ (contoh output)

Setelah baca, kasih summary singkat apa yang sudah ada dan apa yang
masih perlu dikerjain.
```

> **Kenapa:** Claude Code perlu context dari semua file supaya paham
> keseluruhan project sebelum lu minta dia ngerjain sesuatu.

---

## 2. CARA ITERATE PER SKILL

### Prinsip: BUILD → TEST → FIX → POLISH

Jangan bikin semua 12 skill sekaligus. Kerjain satu-satu dengan cycle ini:

```
┌──────────┐     ┌──────────┐     ┌──────────┐     ┌──────────┐
│  BUILD   │ ──► │   TEST   │ ──► │   FIX    │ ──► │  POLISH  │
│          │     │          │     │          │     │          │
│ Prompt   │     │ Jalanin  │     │ Perbaikin│     │ Tambahin │
│ Claude   │     │ command  │     │ output   │     │ edge     │
│ Code     │     │ /fk xxx  │     │ yang     │     │ cases &  │
│ bikin    │     │ liat     │     │ kurang   │     │ error    │
│ skill    │     │ hasilnya │     │ bagus    │     │ handling │
└──────────┘     └──────────┘     └──────────┘     └──────────┘
      │                                                  │
      │              REPEAT untuk skill berikutnya       │
      └──────────────────────────────────────────────────┘
```

### Urutan skill yang direkomendasiin:

```
Priority 1 (Core — bikin ini dulu):
  1. fk-prospect     → ini flagship, paling complex
  2. fk-outreach     → langsung actionable
  3. fk-pricing      → sering dipakai

Priority 2 (Sales Flow):
  4. fk-proposal     → butuh pricing engine
  5. fk-prep         → meeting preparation
  6. fk-followup     → nurture leads

Priority 3 (Documents):
  7. fk-scope        → scope of work
  8. fk-contract     → agreement generator
  9. fk-objections   → objection playbook

Priority 4 (Intelligence):
  10. fk-competitors → competitive analysis
  11. fk-report      → pipeline report
```

---

## 3. CONTOH PROMPT PER SKILL (Copy-Paste Ready)

### ── SKILL 1: fk-prospect ──

**Step A — Build:**
```
Baca skills/fk-prospect/SKILL.md dan agents/*.md.

Sekarang implementasikan supaya command /fk prospect <url> bisa jalan.
Yang perlu dilakukan:
1. Pastiin scripts/analyze_client.py bisa jalan standalone:
   python3 scripts/analyze_client.py https://tokopedia.com
2. Test setiap agent bisa produce output sesuai format di agent file
3. Orchestrate: prospect skill harus call analyze_client.py dulu,
   lalu jalanin 4 agents parallel, lalu aggregate scoring

Test dengan: /fk prospect https://tokopedia.com
Expected output: PROSPECT-ANALYSIS.md dengan score dan grade

Liat contoh output di examples/EXAMPLE-PROSPECT-ANALYSIS.md
```

**Step B — Test:**
```
Jalanin /fk prospect https://tokopedia.com

Evaluasi hasilnya:
1. Apakah score breakdown masuk akal?
2. Apakah company info akurat?
3. Apakah skill matching benar (cocok sama profile.yaml)?
4. Apakah draft message terasa personal dan bukan template?
5. Apakah terminal summary box muncul?

Kalau ada yang kurang, kasih tau apa yang perlu diperbaiki.
```

**Step C — Fix (contoh prompt kalau hasilnya kurang):**
```
Output fk-prospect ada beberapa masalah:
1. Score Company Fit terlalu tinggi — kasih 88 untuk startup kecil
   yang harusnya 50-60. Perbaiki scoring logic di agent client-research.md
2. Draft message terlalu generic, gak reference specific job posting
   yang mereka punya. Perbaiki outreach-draft agent supaya HARUS
   include minimal 1 specific reference dari website mereka
3. Terminal summary box formatnya rusak — fix alignment

Perbaiki ketiga masalah ini.
```

**Step D — Polish:**
```
fk-prospect udah bagus. Sekarang polish:
1. Handle edge cases: URL invalid, website down, website tanpa team page
2. Kalau analyze_client.py gagal scrape, fallback ke basic analysis
   dari homepage aja tanpa crash
3. Tambahin estimated_budget_range di output berdasarkan company size
4. Kalau profile.yaml belum di-setup, prompt user untuk /fk setup dulu
```

---

### ── SKILL 2: fk-outreach ──

**Step A — Build:**
```
Baca skills/fk-outreach/SKILL.md dan templates/outreach-linkedin.md
dan templates/outreach-email.md.

Implementasikan /fk outreach <client> --channel linkedin

Harus bisa:
1. Kalau PROSPECT-ANALYSIS.md ada, pakai data dari situ
   (contact name, hook, company info)
2. Kalau gak ada, tanya user: siapa yang mau di-reach, company apa,
   kenapa mau reach out
3. Generate 3-message LinkedIn sequence ATAU 5-email sequence
   tergantung --channel flag
4. Output ke OUTREACH-[name]-[channel].md

Liat contoh di examples/EXAMPLE-OUTREACH-LINKEDIN.md

PENTING: Message harus terasa PERSONAL, bukan template.
Setiap message harus reference sesuatu yang SPECIFIC tentang client.
```

**Step B — Test:**
```
Test 2 skenario:

Skenario 1 (dengan data):
- Pastiin PROSPECT-ANALYSIS.md dari test sebelumnya masih ada
- Jalanin: /fk outreach "Tokopedia" --channel linkedin
- Cek: apakah dia pakai data dari prospect analysis?

Skenario 2 (tanpa data):
- Hapus/rename PROSPECT-ANALYSIS.md
- Jalanin: /fk outreach "Random Startup" --channel email
- Cek: apakah dia tanya info ke user sebelum generate?

Evaluasi:
- Message terasa personal atau template?
- Panjang message sesuai channel? (LinkedIn max 300 char untuk msg 1)
- Ada tracking checklist di bawah?
```

**Step C — Fix:**
```
Outreach messages masih terlalu panjang untuk LinkedIn.
Message 1 harus MAX 300 karakter (ini limit connection request note).
Sekarang hasilnya 500+ karakter.

Juga, message 3 langsung hard sell "hire me" — harusnya soft ask
"would a 15-min chat make sense?" bukan "I'd love to work on your project."

Fix kedua masalah ini.
```

---

### ── SKILL 3: fk-pricing ──

**Step A — Build:**
```
Baca skills/fk-pricing/SKILL.md dan scripts/pricing_engine.py.

Test pricing engine standalone dulu:
python3 scripts/pricing_engine.py \
  --scope "mobile app 15 screens" \
  --timeline "2 months" \
  --config config/profile.yaml

Pastiin output JSON-nya bener:
- Phase breakdown (hours + cost per phase)
- 3 tiers (Basic/Standard/Premium)
- Payment schedule
- Hours per week calculation

Lalu implementasikan /fk pricing supaya:
1. Parse --scope dan --timeline dari command
2. Call pricing_engine.py
3. Format output sebagai terminal table + save MD file

Liat contoh di examples/EXAMPLE-PRICING.md
```

**Step B — Test:**
```
Test beberapa skenario pricing:

1. /fk pricing --scope "mobile app 15 screens" --timeline "2 months"
2. /fk pricing --scope "landing page 5 sections" --timeline "2 weeks"
3. /fk pricing --scope "web dashboard with analytics" --timeline "3 months"
4. /fk pricing --hourly

Cek:
- Apakah hours estimate masuk akal?
- Apakah tier multiplier benar (1x, 1.25x, 1.5x)?
- Apakah payment schedule jumlahnya match total?
- Apakah terminal table formatnya rapi?
```

---

## 4. TIPS PROMPTING YANG BIKIN OUTPUT LEBIH BAGUS

### ✅ DO — Yang bikin prompt efektif:

**Kasih contoh output yang lu mau:**
```
Generate outreach message. Contoh output yang bagus:

"Hi [Name], noticed your team just launched the new checkout flow —
the animation on the payment confirmation is really smooth.
I work on similar payment UIs for fintech apps. Would love to
connect and swap notes. — [Your Name]"

Generate yang SEPERTI contoh ini tapi untuk [client name].
```

**Sebutin specific problem:**
```
JANGAN: "Perbaiki outreach message"
LAKUKAN: "Outreach message 1 terlalu panjang (500 char, harusnya max 300).
          Juga terlalu formal, harusnya casual. Fix kedua masalah ini."
```

**Reference file yang udah ada:**
```
JANGAN: "Bikin proposal"
LAKUKAN: "Bikin proposal berdasarkan data di PROSPECT-ANALYSIS.md
          dan pricing di PRICING-mobile-app.md.
          Follow format di templates/proposal-template.md"
```

**Kasih context persona:**
```
"Outreach ini untuk founder startup kecil (5 orang team).
Tone harus casual, gak corporate. Dia aktif di Twitter
dan sering nge-tweet soal tech debt. Pakai itu sebagai hook."
```

### ❌ DON'T — Yang bikin output jelek:

```
❌ "Bikin skill sales" → terlalu vague
❌ "Perbaiki semua skill" → terlalu broad
❌ "Bikin yang bagus" → gak specific
❌ "Copy dari repo X" → gak ethical + gak belajar
```

---

## 5. DEBUGGING SKILLS

### Kalau command gak ke-detect:
```
Cek apakah skill file udah di-copy ke ~/.claude/commands/
ls -la ~/.claude/commands/fk*.md
```

### Kalau agent gak jalan parallel:
```
Cek apakah SKILL.md instruksinya jelas untuk parallel execution.
Tambahin explicit instruction:
"Launch these 4 agents IN PARALLEL using Claude Code's subagent system.
Do NOT run them sequentially."
```

### Kalau Python script error:
```
Test manual dulu di terminal (di luar Claude Code):
python3 scripts/analyze_client.py https://test.com

Kalau error, fix Python script dulu sebelum integrate ke skill.
```

### Kalau output format berantakan:
```
Kasih Claude Code contoh output EXACT yang lu mau,
sampe formatting-nya. Copy-paste dari examples/ folder.
```

---

## 6. CHECKLIST SEBELUM PUBLISH

```
Pre-launch checklist:

[ ] Semua 11 skills tested dan working
[ ] install.sh berjalan clean di fresh environment
[ ] uninstall.sh cleanup semua files
[ ] profile.yaml punya semua fields yang dibutuhkan
[ ] README.md lengkap dengan:
    [ ] What it does (clear value prop)
    [ ] Quick start (install command)
    [ ] All commands with descriptions
    [ ] Example outputs (screenshots / terminal output)
    [ ] Requirements
    [ ] License
[ ] .gitignore proper (gak commit output files atau personal config)
[ ] requirements.txt accurate
[ ] Semua example outputs di examples/ folder
[ ] Tested di macOS DAN Linux
[ ] No hardcoded paths (semua relative atau configurable)
[ ] Error messages helpful (bukan just stack trace)
```

---

## 7. CARA EXTEND / TAMBAH SKILL BARU

Kalau mau nambah skill baru, ikutin pattern ini:

### 1. Bikin SKILL.md
```bash
mkdir -p skills/fk-newskill
```

### 2. Prompt Claude Code
```
Bikin skill baru: /fk newskill <args>

Skill ini harus:
- [apa yang dilakukan]
- [input apa yang dibutuhkan]
- [output format gimana]
- [dimana disimpan]

Follow pattern yang sama kayak skill lain di project ini.
Baca skills/fk-prospect/SKILL.md sebagai reference untuk structure.
```

### 3. Register di Orchestrator
Tambahin entry baru di `sales/SKILL.md` routing table.

### 4. Update install.sh
Skill baru otomatis ke-copy kalau ada di `skills/` folder.

### 5. Test
```
/fk newskill [test args]
```

---

## 8. WORKFLOW HARIAN DEVELOPMENT

```
Pagi:
  1. cd ~/freelance-kit && claude
  2. "Mau lanjut develop skill [X]. Baca SKILL.md nya dulu."

Develop:
  3. Prompt Claude Code bikin/improve skill
  4. Test command
  5. Fix issues
  6. Commit: git add -A && git commit -m "feat: [skill-name] - [what changed]"

Review:
  7. "Review semua output dari hari ini. Ada yang bisa di-improve?"
  8. Polish based on feedback
  9. Final commit + push

Repeat next skill.
```
