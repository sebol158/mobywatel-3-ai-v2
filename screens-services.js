import {
  EDORECZENIA_CITIZEN_ITEMS,
  EDUCATION_STAGES,
  KRK_PURPOSES
} from "./data.js";
import { state } from "./core.js";

function renderKrk() {
  const activePurpose = KRK_PURPOSES.find(p => p.id === state.krkPurpose) || KRK_PURPOSES[0];
  return `
    <div class="sub-nav-row">
      <button type="button" class="back-chip" data-back="zero_hub">← Usługi</button>
      <span class="status-chip ${state.krkIssued ? "status-chip--ok" : "status-chip--info"}">
        ${state.krkIssued ? "Wydano · PDF + XML ✓" : "e-KRK · Sąd / MS"}
      </span>
    </div>
    <h1 id="phone-main-heading" tabindex="-1" class="screen-h1">Niekaralność z sądu (KRK)</h1>

    <div class="card card--elevated">
      <span class="kicker">Dane pobrane automatycznie z Rejestru PESEL</span>
      <div class="card-title">Sebastian M. · PESEL 92041804912</div>
      <div class="card-desc">Ur. 18.04.1992 w Gdańsku · Bez stania w kolejce w Sądzie Rejonowym i bez ręcznych formularzy.</div>
    </div>

    <div class="card">
      <span class="kicker">1. Wybierz cel zaświadczenia</span>
      <div style="display:flex;flex-direction:column;gap:8px">
        ${KRK_PURPOSES.map(p => {
          const isSel = p.id === activePurpose.id;
          return `
            <button
              type="button"
              class="row-item row-btn ${isSel ? "card--soft-emerald" : ""}"
              data-krk-purpose="${p.id}"
              aria-pressed="${isSel}">
              <div>
                <div class="card-title" style="font-size:13px">${isSel ? "✓ " : ""}${p.label}</div>
                <div class="card-desc" style="font-size:11px">${p.scope}</div>
              </div>
              <strong>${p.fee}</strong>
            </button>
          `;
        }).join("")}
      </div>
      <div class="card-desc" style="margin-block-start:4px">${activePurpose.note}</div>
    </div>

    ${state.krkIssued ? `
      <div class="card card--soft-emerald">
        <span class="kicker" style="color:var(--status-success)">Krajowy Rejestr Karny · Ministerstwo Sprawiedliwości</span>
        <div class="card-title">NIE FIGURUJE w Kartotece Karnej KRK ✓</div>
        <div class="card-desc">
          Nr zaświadczenia: <strong>${state.krkCertNo}</strong><br>
          Cel: ${activePurpose.label} · Kwalifikowana pieczęć MS (PDF + XML)
        </div>
        <div style="display:flex;flex-direction:column;gap:8px;margin-block-start:4px">
          <button type="button" class="btn btn--primary" id="btn-krk-pdf">📥 Pobierz zaświadczenie (prawdziwy PDF)</button>
          <button type="button" class="btn btn--secondary" id="btn-krk-share">🔗 Udostępnij pracodawcy (QR / kod na 7 dni)</button>
          <button type="button" class="back-chip" data-go="edoreczenia" style="justify-content:center">📬 Zobacz w skrzynce e-Doręczeń</button>
        </div>
      </div>
    ` : `
      <div class="card">
        <span class="kicker">2. Podpis i opłata sądowa online</span>
        <div class="card-desc">
          Zakres: <strong>${activePurpose.scope}</strong><br>
          Opłata: <strong>${activePurpose.fee}</strong> ${activePurpose.feeValue > 0 ? "(BLIK / ePłatności BGK)" : "(zwolnienie ustawowe)"}
        </div>
        <button type="button" class="btn btn--primary" id="btn-krk-submit">
          ${activePurpose.feeValue > 0
            ? `🔐 Podpisz PZ i opłać ${activePurpose.fee} BLIK →`
            : "🔐 Podpisz PZ i odbierz zaświadczenie (0 zł) →"}
        </button>
      </div>
    `}
  `;
}

function renderEDoreczenia() {
  const unreadCount = EDORECZENIA_CITIZEN_ITEMS.odebrane.filter(m => !state.edoreczeniaReadIds.includes(m.id)).length;
  const activeMail = EDORECZENIA_CITIZEN_ITEMS.odebrane.find(m => m.id === state.edoreczeniaSelectedId)
    || EDORECZENIA_CITIZEN_ITEMS.odebrane[0];

  const isIn = state.edoreczeniaTab === "odebrane";
  const isSent = state.edoreczeniaTab === "wyslane";
  const isCompose = state.edoreczeniaTab === "wyslij";

  return `
    <div class="sub-nav-row">
      <button type="button" class="back-chip" data-back="zero_hub">← Usługi</button>
      <span class="status-chip ${unreadCount > 0 ? "status-chip--warn" : "status-chip--ok"}">
        ${unreadCount > 0 ? `${unreadCount} nieprzeczytane` : "Skrzynka ADE ✓"}
      </span>
    </div>
    <h1 id="phone-main-heading" tabindex="-1" class="screen-h1">e-Doręczenia (Skrzynka ADE)</h1>

    <div class="card card--elevated">
      <div class="sub-nav-row">
        <div>
          <span class="kicker">Twój osobisty adres e-Doręczeń</span>
          <div class="card-title" style="font-size:13.5px">${EDORECZENIA_CITIZEN_ITEMS.adeAddress}</div>
        </div>
        <button type="button" class="back-chip" id="btn-copy-ade">Kopiuj ADE</button>
      </div>
      <div class="card-desc">Pisma z US, sądów i ZUS bez papierowego awizo. Odpowiedzi wysyłasz z podpisem PZ za 0 zł.</div>
    </div>

    <div class="badge-row" role="group" aria-label="Zakładki skrzynki e-Doręczeń">
      <button type="button" class="back-chip" data-ed-tab="odebrane" aria-pressed="${isIn}" style="${isIn ? "background:#0052cc;color:#fff;border-color:#0052cc" : ""}">
        Odebrane (${EDORECZENIA_CITIZEN_ITEMS.odebrane.length})
      </button>
      <button type="button" class="back-chip" data-ed-tab="wyslane" aria-pressed="${isSent}" style="${isSent ? "background:#0052cc;color:#fff;border-color:#0052cc" : ""}">
        Wysłane (${state.edoreczeniaSentList.length})
      </button>
      <button type="button" class="back-chip" data-ed-tab="wyslij" aria-pressed="${isCompose}" style="${isCompose ? "background:#059669;color:#fff;border-color:#059669" : ""}">
        ✉️ Wyślij pismo
      </button>
    </div>

    ${isIn ? `
      <div style="display:flex;flex-direction:column;gap:8px">
        ${EDORECZENIA_CITIZEN_ITEMS.odebrane.map(item => {
          const isSel = item.id === activeMail.id;
          const isRead = state.edoreczeniaReadIds.includes(item.id);
          return `
            <button
              type="button"
              class="row-item row-btn ${item.urgent ? "card--critical" : (isSel ? "card--elevated" : "")}"
              data-ed-select="${item.id}"
              aria-pressed="${isSel}">
              <div>
                <div class="card-title" style="font-size:13px">${!isRead ? "● " : ""}${item.sender}</div>
                <div class="card-desc" style="font-size:11.5px">${item.title} · ${item.daysElapsed}/${item.daysLimit} dni</div>
              </div>
              <span class="status-chip ${item.urgent ? "status-chip--danger" : "status-chip--ok"}">
                ${item.urgent ? "Pilne" : "EPO ✓"}
              </span>
            </button>
          `;
        }).join("")}
      </div>

      <div class="card ${activeMail.urgent ? "card--soft-amber" : "card--soft-emerald"}">
        <span class="kicker">${activeMail.sender} · ${activeMail.receivedAt}</span>
        <div class="card-title">${activeMail.title}</div>
        <div class="card-desc">
          Tarcza 14-dniowa: <strong>Dzień ${activeMail.daysElapsed} z ${activeMail.daysLimit}</strong> · Nr EPO: <code>${activeMail.epoNo}</code>
        </div>
        ${state.edoreczeniaTranslated ? `
          <div style="display:flex;flex-direction:column;gap:5px;padding:8px 10px;border-radius:10px;background:rgba(255,255,255,0.65)">
            <span class="kicker" style="color:var(--brand-cobalt)">Wyjaśnienie AI (PLLuM Opt-In · 3 proste punkty)</span>
            ${activeMail.summaryPoints.map(pt => `<div class="card-desc" style="font-size:12px">${pt}</div>`).join("")}
          </div>
        ` : `<div class="card-desc">${activeMail.rawExcerpt}</div>`}
        <div style="display:flex;flex-direction:column;gap:8px;margin-block-start:4px">
          <button type="button" class="btn btn--secondary" id="btn-ed-translate" aria-pressed="${state.edoreczeniaTranslated}">
            ${state.edoreczeniaTranslated ? "Pokaż oryginalny tekst pisma" : "✨ Wyjaśnij w 3 prostych punktach (PLLuM Opt-In)"}
          </button>
          <button type="button" class="btn btn--secondary" id="btn-ed-epo-pdf">📥 Pobierz Dowód Doręczenia (EPO PDF)</button>
          <button type="button" class="btn btn--primary" data-go="doc_scan_sign">✍️ Odpowiedz / dołącz skan PDF →</button>
        </div>
      </div>
    ` : ""}

    ${isSent ? `
      <div style="display:flex;flex-direction:column;gap:9px">
        ${state.edoreczeniaSentList.map(s => `
          <div class="card card--soft-emerald">
            <div class="sub-nav-row">
              <span class="status-chip status-chip--ok">${s.status}</span>
              <span class="field-hint">${s.sentAt}</span>
            </div>
            <div class="card-title">${s.recipient}</div>
            <div class="card-desc">${s.title}<br>Dowód nadania: <code>${s.epoNo}</code></div>
            <button type="button" class="btn btn--secondary" data-ed-sent-epo="${s.id}">📥 Pobierz potwierdzenie EPO PDF</button>
          </div>
        `).join("")}
      </div>
    ` : ""}

    ${isCompose ? `
      <form class="card" id="ed-compose-form">
        <span class="kicker">Nowa przesyłka rejestrowana (0 zł do podmiotu publicznego)</span>
        <label for="ed-rec-select" class="field-label">Adresat (z Bazy Adresów Elektronicznych)</label>
        <select id="ed-rec-select" class="field-input">
          ${EDORECZENIA_CITIZEN_ITEMS.recipients.map(r => `<option value="${r}">${r}</option>`).join("")}
        </select>

        <label for="ed-subj-input" class="field-label">Temat pisma</label>
        <input id="ed-subj-input" class="field-input" type="text" value="Wniosek o zaświadczenie / wyjaśnienie w sprawie" required>

        <label for="ed-body-input" class="field-label">Treść wiadomości</label>
        <textarea id="ed-body-input" class="field-input" rows="3" required>W załączeniu przesyłam wyjaśnienie wraz z danymi potwierdzonymi Profilem Zaufanym.</textarea>

        <button type="submit" class="btn btn--success">🔐 Podpisz PZ i wyślij e-Doręczenie (0 zł) →</button>
      </form>
    ` : ""}
  `;
}

function renderNabory() {
  const stages = Object.values(EDUCATION_STAGES);
  const st = EDUCATION_STAGES[state.naboryStage] || EDUCATION_STAGES.zlobek;
  const selectedIds = state.naboryChoices[st.id] || [];
  const submittedInfo = state.naborySubmitted[st.id] || null;

  return `
    <div class="sub-nav-row">
      <button type="button" class="back-chip" data-back="zero_hub">← Usługi</button>
      <span class="status-chip status-chip--ok">${st.sourceBadge}</span>
    </div>
    <h1 id="phone-main-heading" tabindex="-1" class="screen-h1">Nabory: Żłobek → Studia</h1>

    <div class="badge-row" role="group" aria-label="Wybierz etap edukacji">
      ${stages.map(item => {
        const isSel = item.id === st.id;
        return `
          <button
            type="button"
            class="back-chip"
            data-nabory-stage="${item.id}"
            aria-pressed="${isSel}"
            style="${isSel ? "background:#0052cc;color:#fff;border-color:#0052cc" : ""}">
            ${item.shortLabel}
          </button>
        `;
      }).join("")}
    </div>

    <div class="card card--elevated">
      <div class="sub-nav-row">
        <div>
          <span class="kicker">${st.title}</span>
          <div class="card-title">${st.candidate}</div>
        </div>
        <span class="status-chip status-chip--info">${st.score}</span>
      </div>
      <div style="display:flex;flex-direction:column;gap:4px">
        ${st.criteria.map(c => `<div class="card-desc" style="font-size:12px">${c}</div>`).join("")}
      </div>
      <div class="field-hint">${st.feeNote}</div>
    </div>

    <div class="card">
      <span class="kicker">Lista preferencji (kliknij, aby ustawić wybór)</span>
      <div style="display:flex;flex-direction:column;gap:8px">
        ${st.options.map(opt => {
          const priorityIdx = selectedIds.indexOf(opt.id);
          const isChosen = priorityIdx >= 0;
          return `
            <button
              type="button"
              class="row-item row-btn ${isChosen ? "card--soft-emerald" : ""}"
              data-nabory-toggle="${opt.id}"
              aria-pressed="${isChosen}">
              <div>
                <div class="card-title" style="font-size:12.5px">
                  ${isChosen ? `${priorityIdx + 1}. ` : ""}${opt.name}
                </div>
                <div class="card-desc" style="font-size:11px">${opt.meta}</div>
              </div>
              <span class="status-chip ${isChosen ? "status-chip--ok" : "status-chip--info"}">
                ${isChosen ? `Priorytet #${priorityIdx + 1}` : "Dodaj"}
              </span>
            </button>
          `;
        }).join("")}
      </div>
    </div>

    ${submittedInfo ? `
      <div class="card card--soft-emerald">
        <span class="kicker" style="color:var(--status-success)">Wniosek złożony elektronicznie ✓</span>
        <div class="card-title">Nr wniosku: ${submittedInfo.refNo}</div>
        <div class="card-desc">
          Wybrane placówki (${submittedInfo.selectedNames.length}): <strong>${submittedInfo.selectedNames.join(" → ")}</strong><br>
          ${st.needSecondParent
            ? "Podpis drugiego rodzica (Barbara M.): wysłano push potwierdzający w mObywatelu ✓"
            : (st.id === "studia"
              ? "Opłata IRK (85,00 zł BLIK) zaksięgowana · Wynik matury pobrany z KReM ✓"
              : "e-Świadectwo SIO i wynik egzaminu OKE dołączone automatycznie ✓")}
        </div>
        <button type="button" class="btn btn--primary" id="btn-nabory-pdf">📥 Pobierz potwierdzenie naboru (PDF)</button>
      </div>
    ` : `
      <button type="button" class="btn btn--success" id="btn-nabory-submit" ${selectedIds.length === 0 ? "disabled" : ""}>
        ${st.id === "studia"
          ? `🔐 Złóż wniosek IRK (wybrano: ${selectedIds.length}) i opłać 85 zł BLIK →`
          : `🔐 Złóż wniosek rekrutacyjny (wybrano: ${selectedIds.length}, 0 zł) →`}
      </button>
    `}
  `;
}

export {
  renderKrk,
  renderEDoreczenia,
  renderNabory
};