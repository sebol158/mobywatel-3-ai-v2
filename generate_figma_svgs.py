import os
import html
import xml.etree.ElementTree as ET

OUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "figma-svg")
os.makedirs(OUT_DIR, exist_ok=True)

FONT = "Plus Jakarta Sans, Inter, sans-serif"


def esc(text: str) -> str:
    return html.escape(str(text), quote=True)


def wrap_lines(text: str, max_chars: int = 44) -> list[str]:
    words = str(text).split()
    lines, cur = [], ""
    for w in words:
        if not cur:
            cur = w
        elif len(cur) + 1 + len(w) <= max_chars:
            cur += " " + w
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def render_bottom_tabbar_svg(active_idx: int) -> str:
    tabs = [
        ("Start", 49),
        ("Dokumenty", 147),
        ("Usługi", 245),
        ("Asystent", 344),
    ]
    lines = [
        '    <g id="Bottom_TabBar">',
        '      <rect x="0" y="782" width="393" height="70" fill="#FFFFFF"/>',
        '      <line x1="0" y1="782" x2="393" y2="782" stroke="#E2E8F0"/>',
    ]
    for idx, (label, cx) in enumerate(tabs):
        if idx == active_idx:
            lines.append(f'      <rect x="{cx - 39}" y="790" width="78" height="48" rx="12" fill="#EEF4FF"/>')
            lines.append(f'      <text x="{cx}" y="822" text-anchor="middle" font-family="{FONT}" font-size="11" font-weight="800" fill="#0052CC">{label}</text>')
        else:
            lines.append(f'      <text x="{cx}" y="822" text-anchor="middle" font-family="{FONT}" font-size="11" font-weight="700" fill="#64748B">{label}</text>')
    lines.append("    </g>")
    return "\n".join(lines)


def render_screen_svg(
    screen_id: str,
    context_mode: str,
    heading: str,
    cards: list[dict],
    cta_label: str,
    cta_color: str = "#0052CC",
    active_tab: int = 0,
) -> str:
    parts = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="393" height="852" viewBox="0 0 393 852" fill="none">',
        f'  <g id="{esc(screen_id)}">',
        '    <rect id="Screen_BG" x="0" y="0" width="393" height="852" rx="40" fill="#F2F4F8" stroke="#CBD5E1" stroke-width="1.5"/>',
        '    <g id="StatusBar_iOS">',
        '      <rect x="0" y="0" width="393" height="44" fill="#FFFFFF"/>',
        f'      <text x="24" y="27" font-family="{FONT}" font-size="14" font-weight="700" fill="#0F172A">9:41</text>',
        '      <rect x="304" y="13" width="65" height="18" rx="9" fill="#F0FDF4"/>',
        f'      <text x="336" y="25" text-anchor="middle" font-family="{FONT}" font-size="10" font-weight="700" fill="#059669">5G · Online</text>',
        '    </g>',
        '    <g id="TopBar_Clean">',
        '      <rect x="0" y="44" width="393" height="54" fill="#FFFFFF"/>',
        '      <line x1="0" y1="98" x2="393" y2="98" stroke="#E2E8F0" stroke-width="1"/>',
        '      <rect x="18" y="56" width="30" height="30" rx="9" fill="#DC143C"/>',
        '      <path d="M33 62L39 65V70.5C39 74.2 36.5 77 33 78C29.5 77 27 74.2 27 70.5V65L33 62Z" stroke="#FFFFFF" stroke-width="1.5"/>',
        f'      <text x="56" y="76" font-family="{FONT}" font-size="16" font-weight="800" fill="#0F172A">mObywatel</text>',
        '      <rect x="248" y="55" width="127" height="32" rx="16" fill="#EEF1F6"/>',
        f'      <rect x="{251 if context_mode == "obywatel" else 313}" y="58" width="60" height="26" rx="13" fill="#0052CC"/>',
        f'      <text x="281" y="75" text-anchor="middle" font-family="{FONT}" font-size="11" font-weight="700" fill="{"#FFFFFF" if context_mode == "obywatel" else "#475569"}">Obywatel</text>',
        f'      <text x="343" y="75" text-anchor="middle" font-family="{FONT}" font-size="11" font-weight="700" fill="{"#FFFFFF" if context_mode == "mfirma" else "#475569"}">mFirma</text>',
        '    </g>',
        f'    <text x="20" y="128" font-family="{FONT}" font-size="20" font-weight="800" fill="#0F172A">{esc(heading)}</text>',
    ]

    y = 144
    for idx, c in enumerate(cards):
        bg = c.get("bg", "#FFFFFF")
        stroke = c.get("stroke", "#E5E7EB")
        kicker = c.get("kicker", "")
        kicker_fg = c.get("kicker_fg", "#64748B")
        title = c.get("title", "")
        title_fg = c.get("title_fg", "#0F172A")
        body_fg = c.get("body_fg", "#475569")
        lines = wrap_lines(c.get("desc", ""), 45)
        card_h = 30 + (18 if kicker else 0) + (22 if title else 0) + len(lines) * 17

        parts.append(f'    <g id="Card_{idx+1}">')
        parts.append(f'      <rect x="20" y="{y}" width="353" height="{card_h}" rx="20" fill="{bg}" stroke="{stroke}" stroke-width="1"/>')
        if c.get("critical"):
            parts.append(f'      <rect x="20" y="{y+12}" width="4" height="{card_h-24}" rx="2" fill="#DC143C"/>')
        cy = y + 22
        if kicker:
            parts.append(f'      <text x="36" y="{cy}" font-family="{FONT}" font-size="10.5" font-weight="700" fill="{kicker_fg}">{esc(kicker)}</text>')
            cy += 19
        if title:
            parts.append(f'      <text x="36" y="{cy}" font-family="{FONT}" font-size="14.5" font-weight="800" fill="{title_fg}">{esc(title)}</text>')
            cy += 20
        for ln in lines:
            parts.append(f'      <text x="36" y="{cy}" font-family="{FONT}" font-size="12" font-weight="500" fill="{body_fg}">{esc(ln)}</text>')
            cy += 17
        parts.append('    </g>')
        y += card_h + 12

    parts.extend([
        f'    <g id="Primary_CTA">',
        f'      <rect x="20" y="714" width="353" height="50" rx="14" fill="{cta_color}"/>',
        f'      <text x="196.5" y="744" text-anchor="middle" font-family="{FONT}" font-size="13.5" font-weight="800" fill="#FFFFFF">{esc(cta_label)}</text>',
        '    </g>',
        render_bottom_tabbar_svg(active_tab),
        '  </g>',
        '</svg>',
    ])
    return "\n".join(parts)


SCREENS = [
    (
        "01_Hub_DualContext_OfflineFirst.svg",
        "01_Hub_CalmUI_2026",
        "obywatel",
        "Dzień dobry, Sebastian",
        [
            {
                "kicker": "12 dni na podatek PCC-3 · -93,50 zł na tablicach",
                "kicker_fg": "#B45309",
                "title": "Kupno lub sprzedaż auta",
                "desc": "Cyfrowa umowa w 60 sekund z drugą osobą lub skan ze zdjęcia — bez wizyty w urzędzie."
            },
            {
                "kicker": "Załatw bez formularzy",
                "title": "Szpital i SOR · mStłuczka 2.0 · Pismo z urzędu",
                "desc": "Jedno dotknięcie przekazuje IKP i alergie na SOR, spisuje stłuczkę offline lub wyjaśnia pismo z ZUS."
            },
            {
                "bg": "#F0FDF4", "stroke": "#BBF7D0",
                "kicker": "Tryb niezawodny",
                "kicker_fg": "#059669",
                "title": "Działa także przy słabym zasięgu",
                "desc": "Brak internetu automatycznie otwiera lokalną kopię dokumentów i zbliżeniowe NFC."
            }
        ],
        "Co chcesz załatwić? (Asystent ↑)",
        "#DC143C",
        0
    ),
    (
        "19_mFirma_KSeF_Alert_mDoreczenia.svg",
        "19_mFirma_KSeF_Alert_Calm",
        "mfirma",
        "mFirma · Faktury i e-Doręczenia",
        [
            {
                "kicker": "Nowa w KSeF · CloudPol Sp. z o.o.",
                "kicker_fg": "#0052CC",
                "title": "Faktura FA(3) · 4 920,00 zł brutto",
                "desc": "Natychmiastowe powiadomienie z załącznikiem PDF i płatnością BLIK jednym kliknięciem."
            },
            {
                "bg": "#FFF1F2", "stroke": "#FECDD3", "critical": True,
                "kicker": "Podejrzana faktura",
                "kicker_fg": "#DC143C",
                "title": "FHU Widmo Consulting · 12 300,00 zł",
                "desc": "Nieznany wystawca spoza Twojej bazy. Zgłoś jednym kliknięciem do KAS."
            },
            {
                "bg": "#FFFBEB", "stroke": "#FDE68A",
                "kicker": "e-Doręczenia · Dzień 12 z 14",
                "kicker_fg": "#B45309",
                "title": "Pierwszy Urząd Skarbowy w Gdańsku",
                "desc": "Zostało 47 godzin do automatycznego uznania pisma za doręczone."
            }
        ],
        "Opłać zaakceptowane faktury BLIK →",
        "#0052CC",
        0
    ),
    (
        "20_mFirma_Corppass_QES_B2B.svg",
        "20_mFirma_Uprawnienia_Calm",
        "mfirma",
        "mFirma · Uprawnienia biura",
        [
            {
                "kicker": "Biuro rachunkowe",
                "kicker_fg": "#0052CC",
                "title": "SALDO Sp. z o.o. (NIP 584-210-99-12)",
                "desc": "Uprawnienia nadane na biuro jako firmę — choroba jednego księgowego nie blokuje rozliczeń."
            },
            {
                "title": "Podatki UPL-1 · KSeF 2.0 · ZUS Płatnik · BAE",
                "desc": "Włączasz i wyłączasz wybrane uprawnienia jednym przełącznikiem z alertem bezpieczeństwa."
            },
            {
                "bg": "#F0FDF4", "stroke": "#BBF7D0",
                "kicker": "Podpis kwalifikowany B2B",
                "kicker_fg": "#059669",
                "title": "Umowy firmowe i weryfikacja konta bankowego",
                "desc": "Podpisuj pliki PDF i XML bez osobnych czytników z ochroną przed podmianą rachunku."
            }
        ],
        "Podpisz paczkę umów B2B →",
        "#059669",
        0
    ),
    (
        "21_Auto_Kupno_Sprzedaz_2Opcje.svg",
        "21_Auto_2Opcje_Calm",
        "obywatel",
        "Kupno lub sprzedaż auta",
        [
            {
                "kicker": "Wybierz rolę w transakcji",
                "title": "Kupuję pojazd / Sprzedaję pojazd",
                "desc": "Automatyczne sprawdzenie auta w CEPiK i UFG oraz zgłoszenie zbycia lub PCC-3 bez wizyty w urzędzie."
            },
            {
                "kicker": "Opcja 1 · Mam papierową umowę",
                "title": "Zeskanuj podpisaną umowę",
                "desc": "Telefon odczyta VIN, cenę i datę lokalnie bez wysyłania zdjęcia na serwery zewnętrzne."
            },
            {
                "kicker": "Opcja 2 · Polecane · 0 papieru",
                "kicker_fg": "#0052CC",
                "title": "Utwórz umowę cyfrową w 60 sekund",
                "desc": "Zeskanuj mObywatel drugiej osoby oraz wskaż auto z mPojazdu lub po wpisaniu rejestracji."
            }
        ],
        "Utwórz umowę w 60 s →",
        "#0052CC",
        2
    ),
    (
        "22_Auto_Generator_Umowy_P2P.svg",
        "22_Auto_Generator_P2P_Calm",
        "obywatel",
        "Cyfrowa umowa (P2P)",
        [
            {
                "bg": "#F0FDF4", "stroke": "#BBF7D0",
                "kicker": "1. Druga osoba (mObywatel)",
                "kicker_fg": "#059669",
                "title": "Tomasz Nowak (PESEL 890412••••• ✓)",
                "desc": "Zweryfikowano tożsamość i brak zastrzeżenia PESEL w chwili zawarcia umowy."
            },
            {
                "kicker": "2. Pojazd (wpisana tablica lub skan mPojazd)",
                "kicker_fg": "#0052CC",
                "title": "GD 4829X · Opel Astra V 1.4T (2019)",
                "desc": "VIN W0VBF6EH9JG128490 · OC PZU ważne do 14.05.2027 · Brak zastawów."
            },
            {
                "kicker": "3. Podsumowanie kosztów",
                "title": "Cena: 34 500 zł · PCC-3: 690 zł · Tablice UE: 66,50 zł",
                "desc": "Oszczędzasz 93,50 zł na tablicach, a dokładna godzina wydania auta chroni przed mandatami."
            }
        ],
        "Utwórz i podpisz umowę →",
        "#059669",
        2
    ),
    (
        "16_mStluczka_2_0_Offline_EU.svg",
        "16_mStluczka_Calm",
        "obywatel",
        "mStłuczka 2.0 (Offline i UE)",
        [
            {
                "bg": "#0F172A", "stroke": "#1E293B",
                "kicker": "Działa także bez internetu",
                "kicker_fg": "#93C5FD",
                "title": "Parowanie NFC / Bluetooth w garażu i trasie",
                "title_fg": "#FFFFFF", "body_fg": "#CBD5E1",
                "desc": "Spisujesz kolizję bez zasięgu — zgłoszenie wyśle się automatycznie po powrocie sieci."
            },
            {
                "bg": "#FFFBEB", "stroke": "#FDE68A",
                "kicker": "Auta z Polski i z zagranicy",
                "kicker_fg": "#B45309",
                "title": "GD 4829X ⇄ BMW (DE · B-MW 4021)",
                "desc": "Obsługa zagranicznych pojazdów z UE oraz skan Zielonej Karty."
            }
        ],
        "Zatwierdź oświadczenie →",
        "#0052CC",
        2
    ),
    (
        "09_mWiek_DoubleBlind_ZKP_mKartaPobytu.svg",
        "09_mWiek_ZKP_Calm",
        "obywatel",
        "Wiek 18+ i mKarta Pobytu",
        [
            {
                "bg": "#0F172A", "stroke": "#1E293B",
                "kicker": "Podwójnie ślepa weryfikacja",
                "kicker_fg": "#6EE7B7",
                "title": "18+ TAK ✓ (bez imienia i numeru PESEL)",
                "title_fg": "#FFFFFF", "body_fg": "#CBD5E1",
                "desc": "Sklep widzi wyłącznie potwierdzenie wieku, a państwo nie zapisuje, gdzie użyto weryfikacji."
            },
            {
                "bg": "#F0FDF4", "stroke": "#BBF7D0",
                "kicker": "Dla legalnych rezydentów w Polsce",
                "kicker_fg": "#059669",
                "title": "Cyfrowa mKarta Pobytu i 3-letnia karta CUKR",
                "desc": "Pełna obsługa cudzoziemców z UE i spoza UE w portfelu mObywatel."
            }
        ],
        "Okaż potwierdzenie wieku NFC →",
        "#0052CC",
        1
    ),
    (
        "10_Slad_Danych_DataTracker_PLLuM_OptIn.svg",
        "10_Slad_Danych_Calm",
        "obywatel",
        "Ślad Danych i AI",
        [
            {
                "kicker": "Tryb prywatności asystenta",
                "kicker_fg": "#0052CC",
                "title": "Tylko pytania (Zero-Log) ⇄ Pomoc z rejestrami",
                "desc": "Decydujesz jednym przełącznikiem, czy asystent ma mieć dostęp wyłącznie do pytań, czy pomagać w sprawach."
            },
            {
                "title": "UCK Gdańsk (SOR) · CEPiK · Sąd Rejonowy",
                "desc": "Chronologiczna lista instytucji, które sprawdzały Twoje dane w rejestrach."
            },
            {
                "bg": "#FFF1F2", "stroke": "#FECDD3", "critical": True,
                "kicker": "22.11 · 11:05 · Rejestr PESEL",
                "kicker_fg": "#DC143C",
                "title": "Nieznany Pośrednik Sp. z o.o.",
                "desc": "Sprawdzenie PESEL poza godzinami Twojej aktywności. Możesz je od razu zgłosić."
            }
        ],
        "Zgłoś podejrzane sprawdzenie",
        "#DC143C",
        0
    ),
    (
        "23_Tarcza_Kto_Dzwoni_AntySpoofing.svg",
        "23_Tarcza_Kto_Dzwoni_CalmUI",
        "obywatel",
        "Tarcza „Kto dzwoni?”",
        [
            {
                "bg": "#FFF1F2", "stroke": "#FECDD3", "critical": True,
                "kicker": "Przychodzące: +48 800 302 302",
                "kicker_fg": "#DC143C",
                "title": "TO PRAWDOPODOBNIE OSZUSTWO!",
                "desc": "Żaden bank ani policjant nie wysłał weryfikacji do Twojego mObywatela. Rozłącz się i nie podawaj BLIK."
            },
            {
                "bg": "#F0FDF4", "stroke": "#BBF7D0",
                "kicker": "Wariant bezpieczny · Potwierdzono kryptograficznie",
                "kicker_fg": "#059669",
                "title": "PKO BP · Doradca Anna Zielińska",
                "desc": "Gdy dzwoni prawdziwy bank lub Policja, widzisz w aplikacji imię konsultanta i numer sprawy."
            }
        ],
        "Zablokuj i zgłoś numer do CERT Polska",
        "#DC143C",
        2
    ),
    (
        "24_Ksiegi_Wieczyste_2_0_Hipoteka_AlertKW.svg",
        "24_Ksiegi_Wieczyste_2_0_CalmUI",
        "obywatel",
        "Księgi Wieczyste 2.0",
        [
            {
                "kicker": "GD1G/00148291/4 · Gdańsk, ul. Grunwaldzka 118/4",
                "kicker_fg": "#0052CC",
                "title": "Mieszkanie 58,4 m² · Bezpłatny podgląd (0 zł)",
                "desc": "Pełny podgląd wszystkich 4 działów w aplikacji bez konieczności przechodzenia na zewnętrzny portal."
            },
            {
                "bg": "#F0FDF4", "stroke": "#BBF7D0",
                "kicker": "Ochrona nieruchomości",
                "kicker_fg": "#059669",
                "title": "Alert KW: Aktywny ✓",
                "desc": "Natychmiastowy push przy próbie wpisu lub wzmianki u notariusza na Twojej księdze."
            },
            {
                "bg": "#FFFBEB", "stroke": "#FDE68A",
                "kicker": "Dział IV · Zgoda banku odebrana cyfrowo",
                "kicker_fg": "#B45309",
                "title": "Wykreślenie spłaconej hipoteki (1 klik)",
                "desc": "Złóż wniosek do sądu prosto z telefonu za 100 zł BLIK bez papierowego kwitu mazalnego."
            }
        ],
        "Wyślij wniosek do sądu (100 zł BLIK) →",
        "#0052CC",
        2
    ),
    (
        "25_Moja_Emerytura_360_ZUS_PPK_IKE.svg",
        "25_Moja_Emerytura_360_CalmUI",
        "obywatel",
        "Moja Emerytura 360°",
        [
            {
                "kicker": "Łączny kapitał emerytalny (ZUS + PPK + OFE + IKE)",
                "kicker_fg": "#0052CC",
                "title": "418 640 zł · Prognoza: 5 420 zł / mies.",
                "desc": "Skonsolidowany widok wszystkich 4 filarów oszczędności w jednym miejscu bez 4 logowań."
            },
            {
                "bg": "#F0FDF4", "stroke": "#BBF7D0",
                "kicker": "Symulacja +2 lata pracy",
                "kicker_fg": "#059669",
                "title": "6 310 zł / mies. „na rękę” (+16%)",
                "desc": "ZUS: 312 400 zł · PPK: 48 900 zł · IKE/IKZE: 31 200 zł · OFE: 26 140 zł."
            }
        ],
        "Przelicz wariant +2 lata pracy",
        "#059669",
        2
    ),
    (
        "26_Skaner_Dokumentow_PDF_Profil_Zaufany_WyslijDo.svg",
        "26_Skaner_PDF_Profil_Zaufany",
        "obywatel",
        "Skanuj, podpisz i wyślij PDF",
        [
            {
                "kicker": "Krok 1 · Zeskanowano dokument A4 → PDF/A-2b",
                "kicker_fg": "#0052CC",
                "title": "Oświadczenie_mieszkańca_26_11.pdf",
                "desc": "Automatyczna korekta perspektywy, OCR oraz podgląd A4 w aplikacji."
            },
            {
                "bg": "#F0FDF4", "stroke": "#BBF7D0",
                "kicker": "Krok 2 · Podpis odręczny + Profil Zaufany ePUAP",
                "kicker_fg": "#059669",
                "title": "Pieczęć PZ ✓ Sebastian M. (przeciągnięto na A4)",
                "desc": "Znak czasu 2026-11-26 · Skrót SHA-256 osadzony w pliku PDF."
            }
        ],
        "Wyślij do… (e-Doręczenia / E-mail / SALDO)",
        "#0052CC",
        2
    ),
]

for fname, sid, ctx, heading, cards, cta, cta_col, atab in SCREENS:
    svg_code = render_screen_svg(sid, ctx, heading, cards, cta, cta_col, atab)
    fpath = os.path.join(OUT_DIR, fname)
    with open(fpath, "w", encoding="utf-8") as f:
        f.write(svg_code)
    ET.parse(fpath)
    print(f"OK: {fname} ({len(svg_code)} bytes)")


def render_wallet_stack_svg() -> str:
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="393" height="852" viewBox="0 0 393 852" fill="none">
  <defs>
    <linearGradient id="gradAmber" x1="0" y1="0" x2="353" y2="90" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#D9721E"/>
      <stop offset="55%" stop-color="#E59A3C"/>
      <stop offset="100%" stop-color="#ECC168"/>
    </linearGradient>
    <linearGradient id="gradPlum" x1="0" y1="0" x2="353" y2="90" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#5B2E76"/>
      <stop offset="55%" stop-color="#8E3B68"/>
      <stop offset="100%" stop-color="#C14C56"/>
    </linearGradient>
    <linearGradient id="gradViolet" x1="0" y1="0" x2="353" y2="90" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#363F9F"/>
      <stop offset="55%" stop-color="#5338A8"/>
      <stop offset="100%" stop-color="#7131AE"/>
    </linearGradient>
    <linearGradient id="gradSapphire" x1="0" y1="0" x2="353" y2="230" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#073892"/>
      <stop offset="55%" stop-color="#0369CA"/>
      <stop offset="100%" stop-color="#054EB1"/>
    </linearGradient>
  </defs>
  <g id="09A_Dokumenty_Stack_CalmUI">
    <rect id="Screen_BG" x="0" y="0" width="393" height="852" rx="40" fill="#F2F4F8" stroke="#CBD5E1" stroke-width="1.5"/>
    <g id="StatusBar_iOS">
      <rect x="0" y="0" width="393" height="44" fill="#FFFFFF"/>
      <text x="24" y="27" font-family="{FONT}" font-size="14" font-weight="700" fill="#0F172A">9:41</text>
      <rect x="304" y="13" width="65" height="18" rx="9" fill="#F0FDF4"/>
      <text x="336" y="25" text-anchor="middle" font-family="{FONT}" font-size="10" font-weight="700" fill="#059669">5G · Online</text>
    </g>
    <g id="TopBar_Clean">
      <rect x="0" y="44" width="393" height="54" fill="#FFFFFF"/>
      <line x1="0" y1="98" x2="393" y2="98" stroke="#E2E8F0"/>
      <rect x="18" y="56" width="30" height="30" rx="9" fill="#DC143C"/>
      <path d="M33 62L39 65V70.5C39 74.2 36.5 77 33 78C29.5 77 27 74.2 27 70.5V65L33 62Z" stroke="#FFFFFF" stroke-width="1.5"/>
      <text x="56" y="76" font-family="{FONT}" font-size="16" font-weight="800" fill="#0F172A">mObywatel</text>
      <rect x="248" y="55" width="127" height="32" rx="16" fill="#EEF1F6"/>
      <rect x="251" y="58" width="60" height="26" rx="13" fill="#0052CC"/>
      <text x="281" y="75" text-anchor="middle" font-family="{FONT}" font-size="11" font-weight="700" fill="#FFFFFF">Obywatel</text>
      <text x="343" y="75" text-anchor="middle" font-family="{FONT}" font-size="11" font-weight="700" fill="#475569">mFirma</text>
    </g>
    <g id="Wallet_Header_SingleBadge">
      <text x="22" y="132" font-family="{FONT}" font-size="21" font-weight="800" fill="#0F172A">Dokumenty ⌄</text>
      <rect x="294" y="108" width="36" height="36" rx="11" fill="#FFFFFF" stroke="#E5E7EB"/>
      <text x="312" y="131" text-anchor="middle" font-family="{FONT}" font-size="14" font-weight="700" fill="#0F172A">⇄</text>
      <rect x="337" y="108" width="36" height="36" rx="11" fill="#FFFFFF" stroke="#E5E7EB"/>
      <text x="355" y="131" text-anchor="middle" font-family="{FONT}" font-size="15" font-weight="700" fill="#0F172A">✉</text>
      <circle cx="366" cy="116" r="3.5" fill="#DC143C"/>
    </g>
    <g id="Card_Moje_Pojazdy">
      <rect x="20" y="156" width="353" height="90" rx="20" fill="url(#gradAmber)"/>
      <text x="38" y="188" font-family="{FONT}" font-size="16" font-weight="800" fill="#FFFFFF">Moje pojazdy (Auto i rowery)</text>
      <rect x="322" y="168" width="34" height="34" rx="10" fill="#FFFFFF" fill-opacity="0.24"/>
      <path d="M225 228C231 213 244 204 264 203H292C307 203 318 211 323 228H225Z" fill="#FFFFFF" fill-opacity="0.58"/>
    </g>
    <g id="Card_mPrawo_Jazdy">
      <rect x="20" y="214" width="353" height="90" rx="20" fill="url(#gradPlum)"/>
      <text x="38" y="246" font-family="{FONT}" font-size="16" font-weight="800" fill="#FFFFFF">mPrawo jazdy</text>
      <rect x="322" y="226" width="34" height="34" rx="10" fill="#FFFFFF" fill-opacity="0.22"/>
      <text x="339" y="247" text-anchor="middle" font-family="{FONT}" font-size="10.5" font-weight="800" fill="#FFFFFF">PL</text>
    </g>
    <g id="Card_Karta_Duzej_Rodziny">
      <rect x="20" y="272" width="353" height="90" rx="20" fill="url(#gradViolet)"/>
      <text x="38" y="304" font-family="{FONT}" font-size="16" font-weight="800" fill="#FFFFFF">Karta Dużej Rodziny</text>
      <rect x="322" y="284" width="34" height="34" rx="10" fill="#FFFFFF" fill-opacity="0.24"/>
      <text x="339" y="305" text-anchor="middle" font-family="{FONT}" font-size="10" font-weight="800" fill="#FFFFFF">KDR</text>
    </g>
    <g id="Card_mDowod_Front">
      <rect x="20" y="330" width="353" height="224" rx="22" fill="url(#gradSapphire)"/>
      <text x="38" y="368" font-family="{FONT}" font-size="18" font-weight="800" fill="#FFFFFF">mDowód</text>
      <circle cx="337" cy="368" r="23" fill="#FFFFFF"/>
      <circle cx="337" cy="368" r="19" fill="none" stroke="#DC143C" stroke-width="2" stroke-dasharray="3 2.5"/>
      <rect x="329" y="359" width="16" height="18" rx="4" fill="#DC143C"/>
      <circle cx="42" cy="392" r="3.5" fill="#4ADE80"/>
      <text x="52" y="396" font-family="{FONT}" font-size="11" font-weight="700" fill="#FFFFFF">12:34:05 · 26.11.2026</text>
      <rect x="260" y="383" width="94" height="18" rx="9" fill="#FFFFFF" fill-opacity="0.22"/>
      <text x="307" y="395" text-anchor="middle" font-family="{FONT}" font-size="9.5" font-weight="800" fill="#FFFFFF">HOLOGRAM RP ✓</text>
      <rect x="38" y="434" width="74" height="92" rx="12" fill="#DCE3EC" stroke="#FFFFFF" stroke-width="2"/>
      <circle cx="75" cy="468" r="15" fill="#7C8798"/>
      <path d="M51 526C53 504 62 492 75 492C88 492 97 504 99 526H51Z" fill="#475569"/>
      <text x="128" y="484" font-family="{FONT}" font-size="20" font-weight="800" fill="#FFFFFF">SEBASTIAN</text>
      <rect x="128" y="496" width="114" height="32" rx="16" fill="#FFFFFF" fill-opacity="0.18" stroke="#FFFFFF" stroke-opacity="0.65"/>
      <text x="185" y="516" text-anchor="middle" font-family="{FONT}" font-size="11.5" font-weight="700" fill="#FFFFFF">Pokaż dane</text>
      <rect x="248" y="496" width="90" height="32" rx="16" fill="#FFFFFF" fill-opacity="0.18" stroke="#FFFFFF" stroke-opacity="0.65"/>
      <text x="293" y="516" text-anchor="middle" font-family="{FONT}" font-size="11.5" font-weight="700" fill="#FFFFFF">Znak 18+</text>
    </g>
    <g id="Wallet_Urgent_Alert">
      <rect x="20" y="646" width="353" height="58" rx="18" fill="#FFFFFF" stroke="#E5E7EB"/>
      <circle cx="46" cy="675" r="14" fill="#DC143C"/>
      <text x="46" y="680" text-anchor="middle" font-family="{FONT}" font-size="12.5" font-weight="800" fill="#FFFFFF">3</text>
      <text x="72" y="670" font-family="{FONT}" font-size="13" font-weight="800" fill="#0F172A">Pismo z Urzędu Skarbowego / ZUS</text>
      <text x="72" y="688" font-family="{FONT}" font-size="11.5" font-weight="700" fill="#DC143C">Odpowiedź do 01.12 <tspan fill="#64748B" font-weight="500">· i 2 inne sprawy</tspan></text>
      <text x="352" y="680" font-family="{FONT}" font-size="18" fill="#64748B">›</text>
    </g>
    <g id="Wallet_Prompt_Pill">
      <rect x="20" y="716" width="353" height="48" rx="24" fill="#FFFFFF" stroke="#E5E7EB"/>
      <text x="40" y="745" font-family="{FONT}" font-size="13" font-weight="600" fill="#64748B">Co chcesz załatwić?</text>
      <circle cx="347" cy="740" r="18" fill="#DC143C"/>
      <text x="347" y="745" text-anchor="middle" font-family="{FONT}" font-size="15" font-weight="800" fill="#FFFFFF">↑</text>
    </g>
{render_bottom_tabbar_svg(1)}
  </g>
</svg>'''


wallet_fname = "09_Portfel_Dokumenty_Stack_mDowod.svg"
wallet_svg = render_wallet_stack_svg()
wallet_fpath = os.path.join(OUT_DIR, wallet_fname)
with open(wallet_fpath, "w", encoding="utf-8") as wf:
    wf.write(wallet_svg)
ET.parse(wallet_fpath)
print(f"OK: {wallet_fname} ({len(wallet_svg)} bytes)")


def render_contrast_by_svg() -> str:
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="393" height="852" viewBox="0 0 393 852" fill="none">
  <g id="27_ContrastMode_BlackYellow_WCAG_AAA">
    <rect id="Screen_BG" x="0" y="0" width="393" height="852" rx="40" fill="#000000" stroke="#FFD600" stroke-width="3"/>
    <g id="StatusBar_iOS">
      <rect x="0" y="0" width="393" height="44" fill="#000000"/>
      <text x="24" y="27" font-family="{FONT}" font-size="14" font-weight="800" fill="#FFD600">9:41</text>
      <rect x="292" y="13" width="77" height="18" rx="9" fill="#000000" stroke="#FFD600" stroke-width="1.2"/>
      <text x="330" y="25" text-anchor="middle" font-family="{FONT}" font-size="10" font-weight="800" fill="#FFD600">5G · Online</text>
    </g>
    <g id="TopBar_ContrastBY">
      <rect x="0" y="44" width="393" height="54" fill="#000000"/>
      <line x1="0" y1="98" x2="393" y2="98" stroke="#FFD600" stroke-width="1.5"/>
      <rect x="18" y="56" width="30" height="30" rx="9" fill="#FFD600"/>
      <path d="M33 62L39 65V70.5C39 74.2 36.5 77 33 78C29.5 77 27 74.2 27 70.5V65L33 62Z" stroke="#000000" stroke-width="1.8"/>
      <text x="56" y="76" font-family="{FONT}" font-size="16" font-weight="800" fill="#FFD600">mObywatel</text>
      <rect x="248" y="55" width="127" height="32" rx="16" fill="#000000" stroke="#FFD600" stroke-width="1.5"/>
      <rect x="251" y="58" width="60" height="26" rx="13" fill="#FFD600"/>
      <text x="281" y="75" text-anchor="middle" font-family="{FONT}" font-size="11" font-weight="800" fill="#000000">Obywatel</text>
      <text x="343" y="75" text-anchor="middle" font-family="{FONT}" font-size="11" font-weight="800" fill="#FFD600">mFirma</text>
    </g>
    <g id="Header_Greeting_BY">
      <text x="22" y="132" font-family="{FONT}" font-size="19" font-weight="800" fill="#FFD600">Dzień dobry, Sebastian</text>
      <text x="22" y="150" font-family="{FONT}" font-size="12" font-weight="600" fill="#FEF08A">Kontrast Czarno-Żółty · WCAG AAA &gt;16:1</text>
      <rect x="296" y="114" width="77" height="26" rx="13" fill="#FFD600"/>
      <text x="334" y="131" text-anchor="middle" font-family="{FONT}" font-size="11" font-weight="800" fill="#000000">◐ Kontrast</text>
    </g>
    <g id="Hero_Card_BY">
      <rect x="20" y="168" width="353" height="164" rx="20" fill="#000000" stroke="#FFD600" stroke-width="2"/>
      <rect x="34" y="182" width="144" height="22" rx="11" fill="#000000" stroke="#FFD600" stroke-width="1.2"/>
      <text x="106" y="197" text-anchor="middle" font-family="{FONT}" font-size="10.5" font-weight="800" fill="#FFD600">12 dni na podatek PCC-3</text>
      <text x="34" y="228" font-family="{FONT}" font-size="16" font-weight="800" fill="#FFD600">Kupno lub sprzedaż auta</text>
      <text x="34" y="250" font-family="{FONT}" font-size="12" font-weight="600" fill="#FEF08A">Cyfrowa umowa w 60 sekund bez urzędu.</text>
      <rect x="34" y="274" width="325" height="44" rx="22" fill="#FFD600"/>
      <text x="196" y="301" text-anchor="middle" font-family="{FONT}" font-size="14" font-weight="800" fill="#000000">Załatw sprawę auta →</text>
    </g>
    <g id="Grid_Yellow_Tiles_BY">
      <rect x="20" y="354" width="171" height="104" rx="18" fill="#FFD600"/>
      <text x="36" y="394" font-family="{FONT}" font-size="18" font-weight="800" fill="#000000">＋ Szpital</text>
      <text x="36" y="420" font-family="{FONT}" font-size="13.5" font-weight="800" fill="#000000">Szpital i SOR</text>
      <text x="36" y="438" font-family="{FONT}" font-size="11" font-weight="700" fill="#000000">IKP i alergie w 5 s</text>

      <rect x="202" y="354" width="171" height="104" rx="18" fill="#FFD600"/>
      <text x="218" y="394" font-family="{FONT}" font-size="18" font-weight="800" fill="#000000">✆ Tarcza</text>
      <text x="218" y="420" font-family="{FONT}" font-size="13.5" font-weight="800" fill="#000000">Kto dzwoni?</text>
      <text x="218" y="438" font-family="{FONT}" font-size="11" font-weight="700" fill="#000000">Bank i Policja</text>

      <rect x="20" y="470" width="171" height="104" rx="18" fill="#FFD600"/>
      <text x="36" y="510" font-family="{FONT}" font-size="18" font-weight="800" fill="#000000">✍ PDF</text>
      <text x="36" y="536" font-family="{FONT}" font-size="13.5" font-weight="800" fill="#000000">Skanuj i podpisz</text>
      <text x="36" y="554" font-family="{FONT}" font-size="11" font-weight="700" fill="#000000">Profil Zaufany</text>

      <rect x="202" y="470" width="171" height="104" rx="18" fill="#FFD600"/>
      <text x="218" y="510" font-family="{FONT}" font-size="18" font-weight="800" fill="#000000">☰ Usługi</text>
      <text x="218" y="536" font-family="{FONT}" font-size="13.5" font-weight="800" fill="#000000">Więcej usług</text>
      <text x="218" y="554" font-family="{FONT}" font-size="11" font-weight="700" fill="#000000">Emerytura · KW 2.0</text>
    </g>
    <g id="Prompt_Pill_BY">
      <rect x="20" y="704" width="353" height="48" rx="24" fill="#000000" stroke="#FFD600" stroke-width="1.8"/>
      <text x="40" y="733" font-family="{FONT}" font-size="13" font-weight="700" fill="#FEF08A">Co chcesz załatwić?</text>
      <circle cx="347" cy="728" r="18" fill="#FFD600"/>
      <text x="347" y="733" text-anchor="middle" font-family="{FONT}" font-size="15" font-weight="800" fill="#000000">↑</text>
    </g>
    <g id="BottomBar_BY">
      <rect x="0" y="768" width="393" height="84" fill="#000000"/>
      <line x1="0" y1="768" x2="393" y2="768" stroke="#FFD600" stroke-width="1.5"/>
      <rect x="14" y="778" width="84" height="52" rx="14" fill="#FFD600"/>
      <text x="56" y="810" text-anchor="middle" font-family="{FONT}" font-size="12" font-weight="800" fill="#000000">Start</text>
      <text x="150" y="810" text-anchor="middle" font-family="{FONT}" font-size="11.5" font-weight="700" fill="#FEF08A">Dokumenty</text>
      <text x="244" y="810" text-anchor="middle" font-family="{FONT}" font-size="11.5" font-weight="700" fill="#FEF08A">Usługi</text>
      <text x="338" y="810" text-anchor="middle" font-family="{FONT}" font-size="11.5" font-weight="700" fill="#FEF08A">Asystent</text>
    </g>
  </g>
</svg>'''


contrast_fname = "27_Tryb_Wysokiego_Kontrastu_Czarno_Zolty_WCAG_AAA.svg"
contrast_svg = render_contrast_by_svg()
contrast_fpath = os.path.join(OUT_DIR, contrast_fname)
with open(contrast_fpath, "w", encoding="utf-8") as cf:
    cf.write(contrast_svg)
ET.parse(contrast_fpath)
print(f"OK: {contrast_fname} ({len(contrast_svg)} bytes)")


def render_children_ids_svg() -> str:
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="393" height="852" viewBox="0 0 393 852" fill="none">
  <defs>
    <linearGradient id="gradTealChild" x1="0" y1="0" x2="353" y2="320" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#0F766E"/>
      <stop offset="55%" stop-color="#0D9488"/>
      <stop offset="100%" stop-color="#0369A1"/>
    </linearGradient>
  </defs>
  <g id="28_Dowody_Dzieci_mDowod_IKP">
    <rect id="Screen_BG" x="0" y="0" width="393" height="852" rx="40" fill="#F2F4F8" stroke="#CBD5E1" stroke-width="1.5"/>
    <g id="StatusBar_iOS">
      <rect x="0" y="0" width="393" height="44" fill="#FFFFFF"/>
      <text x="24" y="27" font-family="{FONT}" font-size="14" font-weight="700" fill="#0F172A">9:41</text>
      <rect x="304" y="13" width="65" height="18" rx="9" fill="#F0FDF4"/>
      <text x="336" y="25" text-anchor="middle" font-family="{FONT}" font-size="10" font-weight="700" fill="#059669">5G · Online</text>
    </g>
    <g id="TopBar_Clean">
      <rect x="0" y="44" width="393" height="54" fill="#FFFFFF"/>
      <line x1="0" y1="98" x2="393" y2="98" stroke="#E2E8F0"/>
      <rect x="18" y="56" width="30" height="30" rx="9" fill="#DC143C"/>
      <path d="M33 62L39 65V70.5C39 74.2 36.5 77 33 78C29.5 77 27 74.2 27 70.5V65L33 62Z" stroke="#FFFFFF" stroke-width="1.5"/>
      <text x="56" y="76" font-family="{FONT}" font-size="16" font-weight="800" fill="#0F172A">mObywatel</text>
      <rect x="248" y="55" width="127" height="32" rx="16" fill="#EEF1F6"/>
      <rect x="251" y="58" width="60" height="26" rx="13" fill="#0052CC"/>
      <text x="281" y="75" text-anchor="middle" font-family="{FONT}" font-size="11" font-weight="700" fill="#FFFFFF">Obywatel</text>
      <text x="343" y="75" text-anchor="middle" font-family="{FONT}" font-size="11" font-weight="700" fill="#475569">mFirma</text>
    </g>
    <text x="22" y="132" font-family="{FONT}" font-size="21" font-weight="800" fill="#0F172A">Dokumenty · Dowody dzieci</text>
    <g id="Card_Dowody_Dzieci">
      <rect x="20" y="152" width="353" height="444" rx="22" fill="url(#gradTealChild)"/>
      <text x="38" y="188" font-family="{FONT}" font-size="17.5" font-weight="800" fill="#FFFFFF">Dowody dzieci (2)</text>
      <rect x="260" y="168" width="95" height="20" rx="10" fill="#FFFFFF" fill-opacity="0.22"/>
      <text x="307" y="182" text-anchor="middle" font-family="{FONT}" font-size="9.5" font-weight="800" fill="#FFFFFF">HOLOGRAM RP ✓</text>

      <rect x="38" y="206" width="142" height="32" rx="16" fill="#FFFFFF"/>
      <text x="109" y="226" text-anchor="middle" font-family="{FONT}" font-size="11.5" font-weight="800" fill="#0F172A">Zosia · 9 lat</text>
      <rect x="188" y="206" width="142" height="32" rx="16" fill="#FFFFFF" fill-opacity="0.16" stroke="#FFFFFF" stroke-opacity="0.5"/>
      <text x="259" y="226" text-anchor="middle" font-family="{FONT}" font-size="11.5" font-weight="700" fill="#FFFFFF">Leon · 4 lata</text>

      <rect x="38" y="254" width="68" height="84" rx="12" fill="#DCE3EC" stroke="#FFFFFF" stroke-width="2"/>
      <circle cx="72" cy="285" r="14" fill="#7C8798"/>
      <path d="M50 338C52 318 60 307 72 307C84 307 92 318 94 338H50Z" fill="#0F766E"/>
      <text x="122" y="280" font-family="{FONT}" font-size="20" font-weight="800" fill="#FFFFFF">ZOSIA</text>
      <text x="122" y="301" font-family="{FONT}" font-size="11" font-weight="700" fill="#ECFEFF">mLegitymacja · SP nr 14 (ulga 37%)</text>
      <text x="122" y="321" font-family="{FONT}" font-size="11" font-weight="600" fill="#CCFBF1">PESEL: 17251408224 · DKA 412908</text>

      <rect x="38" y="354" width="317" height="120" rx="14" fill="#042F2E" fill-opacity="0.45" stroke="#FFFFFF" stroke-opacity="0.24"/>
      <text x="52" y="378" font-family="{FONT}" font-size="11.5" font-weight="600" fill="#CCFBF1">Data ur.: 14.05.2017 · Ważny do: 12.05.2030</text>
      <text x="52" y="400" font-family="{FONT}" font-size="11.5" font-weight="700" fill="#FFFFFF">IKP: Grupa A Rh+ · Szczepienia aktualne ✓</text>
      <text x="52" y="422" font-family="{FONT}" font-size="11.5" font-weight="600" fill="#CCFBF1">Opiekun prawny: Sebastian M. (PESEL ✓)</text>
      <text x="52" y="454" font-family="{FONT}" font-size="11" font-weight="700" fill="#5EEAD4">Powiązano automatycznie z Rejestru PESEL / SIO</text>

      <rect x="38" y="488" width="317" height="40" rx="12" fill="#FFFFFF"/>
      <text x="196" y="513" text-anchor="middle" font-family="{FONT}" font-size="12" font-weight="800" fill="#0F172A">🏥 Okaż IKP i alergie dziecka (Lekarz / SOR)</text>
      <rect x="38" y="538" width="317" height="40" rx="12" fill="#FFFFFF" fill-opacity="0.18" stroke="#FFFFFF" stroke-opacity="0.65"/>
      <text x="196" y="563" text-anchor="middle" font-family="{FONT}" font-size="12" font-weight="700" fill="#FFFFFF">✈ Zgoda na odbiór / wyjazd dziecka</text>
    </g>
    <g id="Card_mDowod_Bottom">
      <rect x="20" y="610" width="353" height="68" rx="20" fill="#054EB1"/>
      <text x="38" y="650" font-family="{FONT}" font-size="16" font-weight="800" fill="#FFFFFF">mDowód (Sebastian M.)</text>
    </g>
    <g id="Prompt_Pill_Child">
      <rect x="20" y="704" width="353" height="48" rx="24" fill="#FFFFFF" stroke="#E5E7EB"/>
      <text x="40" y="733" font-family="{FONT}" font-size="13" font-weight="600" fill="#64748B">Zapytaj o dokumenty dzieci…</text>
      <circle cx="347" cy="728" r="18" fill="#DC143C"/>
      <text x="347" y="733" text-anchor="middle" font-family="{FONT}" font-size="15" font-weight="800" fill="#FFFFFF">↑</text>
    </g>
{render_bottom_tabbar_svg(1)}
  </g>
</svg>'''


children_fname = "28_Dowody_Dzieci_mDowod_mLegitymacja_IKP.svg"
children_svg = render_children_ids_svg()
children_fpath = os.path.join(OUT_DIR, children_fname)
with open(children_fpath, "w", encoding="utf-8") as chf:
    chf.write(children_svg)
ET.parse(children_fpath)
print(f"OK: {children_fname} ({len(children_svg)} bytes)")


def render_bikes_svg() -> str:
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="393" height="852" viewBox="0 0 393 852" fill="none">
  <defs>
    <linearGradient id="gradAmberBike" x1="0" y1="0" x2="353" y2="360" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#D9721E"/>
      <stop offset="55%" stop-color="#E59A3C"/>
      <stop offset="100%" stop-color="#ECC168"/>
    </linearGradient>
  </defs>
  <g id="29_Moje_Pojazdy_Rowery_WIBEROO">
    <rect id="Screen_BG" x="0" y="0" width="393" height="852" rx="40" fill="#F2F4F8" stroke="#CBD5E1" stroke-width="1.5"/>
    <g id="StatusBar_iOS">
      <rect x="0" y="0" width="393" height="44" fill="#FFFFFF"/>
      <text x="24" y="27" font-family="{FONT}" font-size="14" font-weight="700" fill="#0F172A">9:41</text>
      <rect x="304" y="13" width="65" height="18" rx="9" fill="#F0FDF4"/>
      <text x="336" y="25" text-anchor="middle" font-family="{FONT}" font-size="10" font-weight="700" fill="#059669">5G · Online</text>
    </g>
    <g id="TopBar_Clean">
      <rect x="0" y="44" width="393" height="54" fill="#FFFFFF"/>
      <line x1="0" y1="98" x2="393" y2="98" stroke="#E2E8F0"/>
      <rect x="18" y="56" width="30" height="30" rx="9" fill="#DC143C"/>
      <path d="M33 62L39 65V70.5C39 74.2 36.5 77 33 78C29.5 77 27 74.2 27 70.5V65L33 62Z" stroke="#FFFFFF" stroke-width="1.5"/>
      <text x="56" y="76" font-family="{FONT}" font-size="16" font-weight="800" fill="#0F172A">mObywatel</text>
      <rect x="248" y="55" width="127" height="32" rx="16" fill="#EEF1F6"/>
      <rect x="251" y="58" width="60" height="26" rx="13" fill="#0052CC"/>
      <text x="281" y="75" text-anchor="middle" font-family="{FONT}" font-size="11" font-weight="700" fill="#FFFFFF">Obywatel</text>
      <text x="343" y="75" text-anchor="middle" font-family="{FONT}" font-size="11" font-weight="700" fill="#475569">mFirma</text>
    </g>
    <text x="22" y="132" font-family="{FONT}" font-size="21" font-weight="800" fill="#0F172A">Dokumenty · Moje pojazdy</text>
    <g id="Card_Moje_Pojazdy_Rowery">
      <rect x="20" y="152" width="353" height="444" rx="22" fill="url(#gradAmberBike)"/>
      <text x="38" y="188" font-family="{FONT}" font-size="17" font-weight="800" fill="#FFFFFF">Moje pojazdy (Auto i rowery)</text>
      <rect x="260" y="168" width="95" height="20" rx="10" fill="#FFFFFF" fill-opacity="0.22"/>
      <text x="307" y="182" text-anchor="middle" font-family="{FONT}" font-size="9.5" font-weight="800" fill="#FFFFFF">HOLOGRAM RP ✓</text>

      <circle cx="44" cy="212" r="3.5" fill="#4ADE80"/>
      <text x="54" y="216" font-family="{FONT}" font-size="11" font-weight="700" fill="#FFFFFF">Krajowy Rejestr Rowerów · WIBEROO ✓</text>

      <rect x="38" y="230" width="98" height="30" rx="15" fill="#FFFFFF" fill-opacity="0.16" stroke="#FFFFFF" stroke-opacity="0.5"/>
      <text x="87" y="249" text-anchor="middle" font-family="{FONT}" font-size="11" font-weight="700" fill="#FFFFFF">🚗 Opel Astra</text>
      <rect x="142" y="230" width="110" height="30" rx="15" fill="#FFFFFF"/>
      <text x="197" y="249" text-anchor="middle" font-family="{FONT}" font-size="11" font-weight="800" fill="#0F172A">🚲 Kross Esker</text>
      <rect x="258" y="230" width="97" height="30" rx="15" fill="#FFFFFF" fill-opacity="0.16" stroke="#FFFFFF" stroke-opacity="0.5"/>
      <text x="306" y="249" text-anchor="middle" font-family="{FONT}" font-size="11" font-weight="700" fill="#FFFFFF">⚡ Ecobike</text>

      <rect x="38" y="274" width="317" height="196" rx="14" fill="#451A03" fill-opacity="0.38" stroke="#FFFFFF" stroke-opacity="0.24"/>
      <text x="52" y="298" font-family="{FONT}" font-size="12" font-weight="800" fill="#FFFFFF">Kross Esker 4.0 (Gravel · 2025)</text>
      <text x="52" y="320" font-family="{FONT}" font-size="11.5" font-weight="600" fill="#FEF3C7">Typ: Rower tradycyjny · Koła 28&quot;</text>
      <text x="52" y="344" font-family="{FONT}" font-size="11.5" font-weight="700" fill="#FFFFFF">Numer ramy: KR5402918PL</text>
      <text x="52" y="368" font-family="{FONT}" font-size="11.5" font-weight="600" fill="#FEF3C7">e-Znakowanie: KMP Gdańsk · PL-GD-48192 ✓</text>
      <text x="52" y="392" font-family="{FONT}" font-size="11.5" font-weight="600" fill="#FEF3C7">OC Rowerzysty + Casco PZU do 30.09.2027 ✓</text>
      <text x="52" y="424" font-family="{FONT}" font-size="11.5" font-weight="800" fill="#BBF7D0">Status: Własność potwierdzona · Niekradziony ✓</text>
      <text x="52" y="448" font-family="{FONT}" font-size="10.5" font-weight="600" fill="#FDE68A">PCC-3 przy sprzedaży: 0 zł do 1 000 zł (powyżej 2%)</text>

      <rect x="38" y="486" width="317" height="40" rx="12" fill="#FFFFFF"/>
      <text x="196" y="511" text-anchor="middle" font-family="{FONT}" font-size="12" font-weight="800" fill="#0F172A">🔍 Paszport QR i sprawdź numer ramy</text>
      <rect x="38" y="536" width="317" height="40" rx="12" fill="#FFFFFF" fill-opacity="0.18" stroke="#FFFFFF" stroke-opacity="0.65"/>
      <text x="196" y="561" text-anchor="middle" font-family="{FONT}" font-size="12" font-weight="700" fill="#FFFFFF">🚨 Alert kradzieżowy roweru (Policja)</text>
    </g>
    <g id="Card_mDowod_Bottom">
      <rect x="20" y="610" width="353" height="68" rx="20" fill="#054EB1"/>
      <text x="38" y="650" font-family="{FONT}" font-size="16" font-weight="800" fill="#FFFFFF">mDowód (Sebastian M.)</text>
    </g>
    <g id="Prompt_Pill_Bikes">
      <rect x="20" y="704" width="353" height="48" rx="24" fill="#FFFFFF" stroke="#E5E7EB"/>
      <text x="40" y="733" font-family="{FONT}" font-size="13" font-weight="600" fill="#64748B">Sprawdź numer ramy roweru…</text>
      <circle cx="347" cy="728" r="18" fill="#DC143C"/>
      <text x="347" y="733" text-anchor="middle" font-family="{FONT}" font-size="15" font-weight="800" fill="#FFFFFF">↑</text>
    </g>
{render_bottom_tabbar_svg(1)}
  </g>
</svg>'''


bikes_fname = "29_Moje_Pojazdy_Rowery_eZnakowanie_Policja.svg"
bikes_svg = render_bikes_svg()
bikes_fpath = os.path.join(OUT_DIR, bikes_fname)
with open(bikes_fpath, "w", encoding="utf-8") as bf:
    bf.write(bikes_svg)
ET.parse(bikes_fpath)
print(f"OK: {bikes_fname} ({len(bikes_svg)} bytes)")


extra_services_specs = [
    (
        "30_Krajowy_Rejestr_Karny_Niekaralnosc.svg",
        "obywatel",
        "Niekaralność z sądu (KRK)",
        [
            {"kicker": "REJESTR PESEL · ZERO FORMULARZY", "title": "Sebastian M. · PESEL 92041804912", "desc": "Ur. 18.04.1992 w Gdańsku · Bez wizyty w Sądzie Rejonowym.", "bg": "#FFFFFF", "stroke": "#E5E7EB", "kicker_fg": "#4F46E5"},
            {"kicker": "WYBRANY CEL I OPŁATA", "title": "✓ Do pracy / Praca z dziećmi (Ustawa Kamilka)", "desc": "Opłata: 20,00 zł BLIK (Wolontariat: 0,00 zł) · 10 zł taniej niż w sądzie.", "bg": "#FFFFFF", "stroke": "#CBD5E1", "kicker_fg": "#0052CC"},
            {"kicker": "MINISTERSTWO SPRAWIEDLIWOŚCI · E-KRK", "title": "NIE FIGURUJE w Kartotece Karnej KRK ✓", "desc": "Nr KRK/MS/2026/884120 · Pieczęć kwalifikowana PDF + XML · Kod QR na 7 dni.", "bg": "#ECFDF5", "stroke": "#A7F3D0", "kicker_fg": "#059669"},
        ],
        "📥 Pobierz zaświadczenie KRK (PDF)",
        "#059669",
        2,
    ),
    (
        "31_eDoreczenia_Skrzynka_ADE_Obywatela.svg",
        "obywatel",
        "e-Doręczenia (Skrzynka ADE)",
        [
            {"kicker": "TWÓJ ADRES DORĘCZEŃ ELEKTRONICZNYCH", "title": "AE:PL-48291-77310-SEBMA-26", "desc": "Zero papierowego awizo. Wysyłka pism do urzędów i sądów z PZ za 0 zł.", "bg": "#FFFFFF", "stroke": "#CBD5E1", "kicker_fg": "#0052CC"},
            {"kicker": "PILNE · TARCZA 14-DNIOWA (DZIEŃ 12 Z 14)", "title": "Pierwszy Urząd Skarbowy w Gdańsku", "desc": "Wezwanie do wyjaśnienia ulgi PIT-37 · Zostało 47 h · Nr EPO-ADE-2026-441092.", "bg": "#FFF1F2", "stroke": "#FECDD3", "kicker_fg": "#DC143C", "critical": True},
            {"kicker": "ODEBRANE · SĄD REJONOWY / ZUS", "title": "Elektroniczne zaświadczenie e-KRK i ZUS", "desc": "Wyjaśnij AI w 3 pkt (PLLuM Opt-In) lub pobierz Dowód Doręczenia EPO PDF.", "bg": "#ECFDF5", "stroke": "#A7F3D0", "kicker_fg": "#059669"},
        ],
        "✉️ Odpowiedz / wyślij pismo (0 zł)",
        "#0052CC",
        2,
    ),
    (
        "32_Nabory_Edukacja_Zlobek_Przedszkole_Szkola_Studia.svg",
        "obywatel",
        "Nabory: Żłobek → Studia",
        [
            {"kicker": "4 ETAPY W 1 REKRUTACJI (ONCE-ONLY API)", "title": "👶 Żłobek · 🎨 Przedszkole · 🏫 Szkoła · 🎓 Studia", "desc": "Kryteria PIT, ZUS, KDR, IKP, SIO e-Świadectwo i matury OKE KReM automatycznie.", "bg": "#FFFFFF", "stroke": "#CBD5E1", "kicker_fg": "#0052CC"},
            {"kicker": "LISTA PREFERENCJI I PUNKTACJA", "title": "1. Żłobek nr 3 Bursztynek (145 pkt) ✓", "desc": "2. Żłobek nr 7 Meewka · Lub wybierz liceum SIO / studia IRK Politechnika (89,4 pkt).", "bg": "#FFFFFF", "stroke": "#E5E7EB", "kicker_fg": "#4F46E5"},
            {"kicker": "WNIOSEK ELEKTRONICZNY · PROFIL ZAUFANY", "title": "0 papierowych załączników ✓", "desc": "Zgoda drugiego rodzica push lub opłata IRK 85 zł BLIK jednym kliknięciem.", "bg": "#ECFDF5", "stroke": "#A7F3D0", "kicker_fg": "#059669"},
        ],
        "🔐 Złóż wniosek rekrutacyjny →",
        "#059669",
        2,
    ),
]

for fname, ctx, heading, cards, cta, cta_col, tab in extra_services_specs:
    svg_txt = render_screen_svg(
        fname.replace(".svg", ""),
        ctx,
        heading,
        cards,
        cta,
        cta_color=cta_col,
        active_tab=tab,
    )
    fpath = os.path.join(OUT_DIR, fname)
    with open(fpath, "w", encoding="utf-8") as exf:
        exf.write(svg_txt)
    ET.parse(fpath)
    print(f"OK: {fname} ({len(svg_txt)} bytes)")