export const VEHICLES = {
  GD4829X: {
    plate: "GD 4829X",
    makeModel: "Opel Astra V 1.4 Turbo",
    year: 2019,
    vin: "W0VBF6EH9JG128490",
    mileage: 84210,
    defaultPrice: 34500,
    ocInsurer: "PZU S.A.",
    ocPolicy: "PZU/2026/9821-442",
    ocValidTo: "14.05.2027",
    inspectionTo: "19.09.2027",
    liens: "Brak zastawów i zajęć w rejestrach",
    euPlatesOk: true,
    regFee: 66.5,
    regSaved: 93.5,
    office: "Urząd Miejski w Gdańsku",
    taxOffice: "Pierwszy Urząd Skarbowy w Gdańsku"
  },
  WA7712M: {
    plate: "WA 7712M",
    makeModel: "Toyota Corolla 1.8 Hybrid",
    year: 2021,
    vin: "SB1K93BE40E219044",
    mileage: 61400,
    defaultPrice: 68900,
    ocInsurer: "TUiR Warta S.A.",
    ocPolicy: "WAR/2026/4410-88",
    ocValidTo: "22.08.2027",
    inspectionTo: "10.10.2027",
    liens: "Brak zastawów i zajęć w rejestrach",
    euPlatesOk: true,
    regFee: 66.5,
    regSaved: 93.5,
    office: "Urząd m.st. Warszawy (Mokotów)",
    taxOffice: "Drugi Urząd Skarbowy Warszawa-Śródmieście"
  },
  KR9042P: {
    plate: "KR 9042P",
    makeModel: "Volkswagen Golf VIII 1.5 TSI",
    year: 2020,
    vin: "WVWZZZCDZLW099312",
    mileage: 92850,
    defaultPrice: 59000,
    ocInsurer: "ERGO Hestia S.A.",
    ocPolicy: "EHE/2026/7712-19",
    ocValidTo: "03.03.2027",
    inspectionTo: "04.06.2027",
    liens: "Brak zastawów i zajęć w rejestrach",
    euPlatesOk: true,
    regFee: 66.5,
    regSaved: 93.5,
    office: "Urząd Miasta Krakowa",
    taxOffice: "Urząd Skarbowy Kraków-Podgórze"
  }
};

export function lookupVehicleByPlate(raw) {
  const clean = String(raw || "").toUpperCase().replace(/[^A-Z0-9]/g, "");
  if (VEHICLES[clean]) return { ...VEHICLES[clean] };
  const formatted = String(raw || "PO 5120K").trim().toUpperCase() || "PO 5120K";
  return {
    plate: formatted,
    makeModel: "Škoda Octavia IV 2.0 TDI",
    year: 2021,
    vin: "TMBJJ7NX6MY" + (clean.slice(-6).padEnd(6, "4")),
    mileage: 73500,
    defaultPrice: 64000,
    ocInsurer: "PZU S.A.",
    ocPolicy: "PZU/2026/5520-118",
    ocValidTo: "30.06.2027",
    inspectionTo: "15.08.2027",
    liens: "Brak zastawów i zajęć w rejestrach",
    euPlatesOk: true,
    regFee: 66.5,
    regSaved: 93.5,
    office: "Wydział Komunikacji właściwy dla miejsca zamieszkania",
    taxOffice: "Pierwszy Urząd Skarbowy w Gdańsku"
  };
}

export const BICYCLES = [
  {
    id: "kross",
    shortLabel: "🚲 Kross Esker 4.0",
    makeModel: "Kross Esker 4.0 (Gravel · 2025)",
    typeBadge: "Rower tradycyjny · Koła 28\"",
    frameNo: "KR5402918PL",
    batteryNo: null,
    policeMark: "KMP Gdańsk · PL-GD-48192 ✓",
    insurance: "OC Rowerzysty + Casco PZU do 30.09.2027 ✓",
    defaultPrice: 4200,
    stolen: false
  },
  {
    id: "ecobike",
    shortLabel: "⚡ Ecobike RX 500",
    makeModel: "Ecobike Traffic City (E-Bike 250W · 2026)",
    typeBadge: "Rower elektryczny Pedelec (≤25 km/h)",
    frameNo: "ECB882014PL",
    batteryNo: "BAT-LG-504WH-991",
    policeMark: "KMP Gdańsk · PL-GD-90411 ✓",
    insurance: "Assistance baterii + OC Warta do 15.06.2027 ✓",
    defaultPrice: 6800,
    stolen: false
  }
];

export function lookupBicycleByFrame(raw, ownedBicycles = BICYCLES) {
  const clean = String(raw || "").toUpperCase().replace(/[^A-Z0-9]/g, "");
  const owned = ownedBicycles.find(b => b.frameNo.toUpperCase() === clean);
  if (owned) {
    return {
      frameNo: owned.frameNo,
      makeModel: owned.makeModel,
      stolen: Boolean(owned.stolen),
      policeMark: owned.policeMark,
      alertInfo: owned.stolen
        ? "ZGŁOSZONO KRADZIEŻ w KMP Gdańsk — pojazd zablokowany do obrotu!"
        : "Twój zarejestrowany rower · Własność potwierdzona w mObywatelu ✓"
    };
  }
  if (clean.includes("KRADZ") || clean.includes("STOLEN") || clean === "WIB999112" || clean.endsWith("999")) {
    return {
      frameNo: clean || "WIB999112",
      makeModel: "Trek Marlin 7 (MTB · 2024)",
      stolen: true,
      policeMark: "ALERT WIBEROO / SIS II",
      alertInfo: "FIGURUJE JAKO UTRACONY — KMP Warszawa-Śródmieście (18.11.2026). Nie kupuj pojazdu!"
    };
  }
  return {
    frameNo: clean || "RM2024881PL",
    makeModel: "Romet Wagant 6 (Trekking · 2024)",
    stolen: false,
    policeMark: "Krajowy Rejestr Rowerów WIBEROO ✓",
    alertInfo: "Brak zgłoszenia kradzieży w bazie Policji — bezpieczny zakup P2P ✓"
  };
}

export const COUNTERPARTY = {
  name: "Tomasz Nowak",
  peselMasked: "890412•••••",
  mDowodSeries: "DHC •••412 (mDowód ważny)",
  peselLock: "PESEL niezastrzeżony w chwili umowy ✓",
  address: "ul. Kartuska 84/12, 80-122 Gdańsk"
};

export const INITIAL_KSEF_INVOICES = [
  {
    id: "FA3-77401",
    ksefNo: "5261040827-20261124-A8F120-4C",
    seller: "Energia Pomorze S.A.",
    nip: "583-000-11-29",
    gross: "1 476,00 zł",
    net: "1 200,00 zł",
    due: "05.12.2026",
    attachment: "Rozliczenie_PPE_Listopad_2026.xml (Załącznik FA(3))",
    status: "accepted",
    suspicious: false
  },
  {
    id: "FA3-00419",
    ksefNo: "8990012211-20261125-FF0019-9B",
    seller: "FHU Widmo Consulting",
    nip: "899-001-22-11",
    gross: "12 300,00 zł",
    net: "10 000,00 zł",
    due: "28.11.2026",
    attachment: "Brak załącznika · Nieznany wystawca spoza Twojej bazy",
    status: "flagged",
    suspicious: true
  }
];

export const SIMULATED_PUSH_INVOICE = {
  id: "FA3-88912",
  ksefNo: "5252811099-20261126-C9012E-1A",
  seller: "CloudPol Infrastruktura Sp. z o.o.",
  nip: "525-281-10-99",
  gross: "4 920,00 zł",
  net: "4 000,00 zł",
  due: "10.12.2026",
  attachment: "Specyfikacja_Serwerow_SLA_11_2026.pdf (Załącznik FA(3))",
  status: "new",
  suspicious: false
};

export const MDORECZENIA_ITEMS = {
  firma: [
    {
      sender: "Pierwszy Urząd Skarbowy w Gdańsku",
      title: "Wyjaśnienie JPK_V7M za październik 2026",
      ade: "AE:PL-58331-94402-JDG-01",
      daysElapsed: 12,
      daysLimit: 14,
      urgent: true,
      summary: "Urząd prosi o wyjaśnienie różnicy 240 zł. Zostało 47 godzin do automatycznego uznania pisma za doręczone."
    },
    {
      sender: "ZUS Inspektorat w Gdańsku",
      title: "Potwierdzenie salda składek (DRA)",
      ade: "AE:PL-58331-94402-JDG-01",
      daysElapsed: 3,
      daysLimit: 14,
      urgent: false,
      summary: "Wszystkie składki rozliczone — brak zaległości."
    }
  ],
  prywatna: [
    {
      sender: "ZUS Oddział w Gdańsku",
      title: "Brak druku ERP-7 do wniosku",
      ade: "AE:PL-11092-88412-CIT-01",
      daysElapsed: 2,
      daysLimit: 7,
      urgent: true,
      summary: "Brak zaświadczenia o zarobkach za 2018 r. Pobraliśmy Twój PIT-11 z PUE ZUS do gotowej odpowiedzi."
    }
  ]
};

export const INITIAL_DELEGATIONS = [
  { id: "upl1", label: "Podatki i JPK (UPL-1)", sub: "Dostęp nadany na NIP biura rachunkowego, nie na jedną osobę", enabled: true },
  { id: "ksef", label: "Faktury KSeF 2.0", sub: "Odbieranie i wysyłka faktur (certyfikat ważny od 2027 r.)", enabled: true },
  { id: "zus", label: "ZUS Płatnik (DRA / ZCNA)", sub: "Rozliczenia składek bez osobnej aplikacji mZUS dla Płatnika", enabled: true },
  { id: "bae", label: "Firmowe e-Doręczenia", sub: "Alerty 7., 12. i 13. dnia dla właściciela i księgowości", enabled: false }
];

export const DATA_TRACKER_LOGS = [
  { time: "Dziś, 07:30", inst: "KGP — Rejestr Rowerów WIBEROO", reg: "e-Znakowanie Rowerów", reason: "Synchronizacja paszportu roweru Kross KR5402918PL", legal: "Twoje pojazdy", suspicious: false },
  { time: "Dziś, 08:41", inst: "CEPiK + UFG", reg: "Rejestr Pojazdów", reason: "Sprawdzenie auta GD 4829X przy umowie", legal: "Twoja zgoda", suspicious: false },
  { time: "25.11, 19:14", inst: "UCK w Gdańsku (SOR)", reg: "IKP i ubezpieczenie NFZ", reason: "Przekazanie karty alergii i leków przez telefon", legal: "Zbliżenie NFC", suspicious: false },
  { time: "24.11, 14:22", inst: "Sąd Rejonowy Gdańsk-Północ", reg: "Księgi Wieczyste", reason: "Wzmianka o wykreśleniu hipoteki", legal: "Czynność sądu", suspicious: false },
  { time: "22.11, 11:05", inst: "Nieznany Pośrednik Sp. z o.o.", reg: "Rejestr PESEL", reason: "Sprawdzenie numeru PESEL w nietypowych godzinach", legal: "Zapytanie zewnętrzne", suspicious: true }
];

export const WALLET_DOCUMENTS = [
  {
    id: "pojazdy",
    title: "Moje pojazdy (Auto i rowery)",
    theme: "amber",
    emblem: "eagle",
    rows: [
      { label: "Pojazd", value: "Opel Astra V 1.4 Turbo (2019)" },
      { label: "Rejestracja", value: "GD 4829X" },
      { label: "VIN", value: "W0VBF6EH9JG128490" },
      { label: "Polisa OC", value: "PZU S.A. do 14.05.2027 ✓" },
      { label: "Przegląd SKP", value: "Ważny do 19.09.2027 ✓" }
    ],
    ctaScreen: "auto_choice",
    ctaLabel: "Sprzedaj lub kup pojazd →"
  },
  {
    id: "prawo_jazdy",
    title: "mPrawo jazdy",
    theme: "plum",
    emblem: "eu_pl",
    rows: [
      { label: "Kategorie", value: "B, B1, AM · Bezterminowo" },
      { label: "Numer", value: "C0492/21/0084" },
      { label: "Punkty karne", value: "0 pkt ✓" }
    ],
    ctaScreen: "crash",
    ctaLabel: "Zgłoś stłuczkę (także offline) →"
  },
  {
    id: "kdr",
    title: "Karta Dużej Rodziny",
    theme: "violet",
    emblem: "kdr",
    rows: [
      { label: "Numer karty", value: "22019940281000421 · Aktywna ✓" },
      { label: "Zniżki", value: "PKP 37% · Paszport 50% · Parki 0 zł" }
    ],
    ctaScreen: "zero_hub",
    ctaLabel: "Usługi dla rodziny →"
  },
  {
    id: "dzieci",
    title: "Dowody dzieci (2)",
    theme: "teal",
    emblem: "kids"
  },
  {
    id: "mdowod",
    title: "mDowód",
    theme: "sapphire",
    emblem: "seal",
    holderFirst: "SEBASTIAN",
    holderFull: "SEBASTIAN M.",
    pesel: "92041804912",
    series: "DHC 849201",
    validTo: "14.08.2034",
    certStatus: "Ważny również offline ✓"
  }
];

export const CHILDREN_DOCUMENTS = [
  {
    id: "zosia",
    firstName: "ZOSIA",
    fullName: "Zosia M. (9 lat)",
    birthDate: "14.05.2017",
    pesel: "17251408224",
    series: "DKA 412908",
    validTo: "12.05.2030",
    schoolBadge: "mLegitymacja · SP nr 14 w Gdańsku (ulga 37% ✓)",
    bloodAndAllergy: "Grupa A Rh+ · Brak alergii · Szczepienia aktualne ✓",
    guardian: "Sebastian M. (władza rodzicielska z PESEL ✓)"
  },
  {
    id: "leon",
    firstName: "LEON",
    fullName: "Leon M. (4 lata)",
    birthDate: "03.09.2022",
    pesel: "22290304119",
    series: "DKB 774120",
    validTo: "03.09.2029",
    schoolBadge: "Przedszkole Publiczne nr 8 w Gdańsku",
    bloodAndAllergy: "Grupa 0 Rh+ · Alergia: białko mleka krowiego (!)",
    guardian: "Sebastian M. (władza rodzicielska z PESEL ✓)"
  }
];

export const SCANNED_DOC_TEMPLATES = {
  oswiadczenie: {
    id: "oswiadczenie",
    title: "Oświadczenie mieszkańca (PDF)",
    recipient: "Urząd Miejski w Gdańsku",
    refNo: "UMG/WOO/2026/1184",
    lines: [
      "Ja, niżej podpisany Sebastian M. (PESEL 92041804912),",
      "zam. ul. Długa 14/6, 80-831 Gdańsk, oświadczam pod",
      "rygorem art. 233 § 1 k.k., że przedkładany załącznik",
      "jest zgodny ze stanem faktycznym na dzień 26.11.2026."
    ]
  },
  pelnomocnictwo: {
    id: "pelnomocnictwo",
    title: "Pełnomocnictwo ogólne (PDF)",
    recipient: "Kancelaria / Biuro Rachunkowe",
    refNo: "PEL/2026/0419",
    lines: [
      "Udzielam pełnomocnictwa szczególnego Pani Annie Nowak",
      "(DOR-PL-294810) do reprezentowania mnie oraz",
      "składania dokumentów i odbioru korespondencji",
      "w systemie e-Doręczeń na okres 12 miesięcy."
    ]
  }
};

export const KRK_PURPOSES = [
  {
    id: "praca",
    label: "Do pracy / zatrudnienia",
    fee: "20,00 zł",
    feeValue: 20,
    scope: "Kartoteka Karna KRK (Ministerstwo Sprawiedliwości)",
    note: "10 zł taniej niż w okienku sądu (tam 30 zł). Gotowe PDF + XML w 10 sekund."
  },
  {
    id: "dzieci",
    label: "Praca z dziećmi (Ustawa Kamilka)",
    fee: "20,00 zł",
    feeValue: 20,
    scope: "KRK + Rejestr Sprawców Przestępstw na Tle Seksualnym",
    note: "Wymagane w szkołach, żłobkach, przedszkolach i na koloniach — dwa rejestry jednym podpisem."
  },
  {
    id: "wolontariat",
    label: "Wolontariat / działalność społeczna",
    fee: "0,00 zł",
    feeValue: 0,
    scope: "Kartoteka Karna KRK (zwolnienie z opłaty skarbowej)",
    note: "Bezpłatne zaświadczenie elektroniczne dla wolontariuszy i NGO."
  },
  {
    id: "przetarg",
    label: "Licencja / przetarg / zezwolenie",
    fee: "20,00 zł",
    feeValue: 20,
    scope: "KRK + e-Podpis Kwalifikowany MS (PDF + XML)",
    note: "Zgodne z formatem zamówień publicznych e-Zamówienia."
  }
];

export const EDORECZENIA_CITIZEN_ITEMS = {
  adeAddress: "AE:PL-48291-77310-SEBMA-26",
  odebrane: [
    {
      id: "ed-1",
      sender: "Pierwszy Urząd Skarbowy w Gdańsku",
      senderAde: "AE:PL-22014-88100-USGD-01",
      title: "Wezwanie do wyjaśnienia ulgi na dziecko (PIT-37)",
      receivedAt: "24.11.2026, 09:18",
      epoNo: "EPO-ADE-2026-441092",
      daysElapsed: 12,
      daysLimit: 14,
      urgent: true,
      summaryPoints: [
        "1. O co chodzi: Urząd prosi o potwierdzenie daty rozpoczęcia opieki nad synem Leonem przy uldze prorodzinnej.",
        "2. Ile masz czasu: Zostały 2 dni (47 h) do 14-dniowego terminu ustawowego doręczenia.",
        "3. Co jest gotowe: Możesz odpowiedzieć z podpisem Profilem Zaufanym za 0 zł bez wizyty na poczcie i bez papierowego awizo."
      ],
      rawExcerpt: "Na podstawie art. 155 § 1 Ordynacji podatkowej organ wzywa do przedstawienia wyjaśnień w terminie 7 dni od doręczenia..."
    },
    {
      id: "ed-2",
      sender: "Sąd Rejonowy Gdańsk-Północ (e-KRK)",
      senderAde: "AE:PL-88120-33019-SRGD-02",
      title: "Elektroniczne zaświadczenie z KRK — gotowe do pobrania",
      receivedAt: "26.11.2026, 08:45",
      epoNo: "EPO-ADE-2026-449811",
      daysElapsed: 1,
      daysLimit: 14,
      urgent: false,
      summaryPoints: [
        "1. O co chodzi: Sąd przesłał urzędowe poświadczenie z Krajowego Rejestru Karnego opatrzone kwalifikowaną pieczęcią MS.",
        "2. Status dokumentu: NIE FIGURUJE w Kartotece Karnej KRK — dokument jest ważny w wersji PDF i XML.",
        "3. Co możesz zrobić: Pobierz PDF lub udostępnij pracodawcy kodem QR w zakładce Niekaralność (KRK)."
      ],
      rawExcerpt: "Doręczenie elektroniczne w trybie ustawy o doręczeniach elektronicznych. Pismo podpisane kwalifikowaną pieczęcią Ministerstwa Sprawiedliwości..."
    },
    {
      id: "ed-3",
      sender: "ZUS Oddział w Gdańsku",
      senderAde: "AE:PL-10002-77400-ZUSG-01",
      title: "Potwierdzenie salda kapitału i składek za 2026 r.",
      receivedAt: "20.11.2026, 13:10",
      epoNo: "EPO-ADE-2026-432018",
      daysElapsed: 6,
      daysLimit: 14,
      urgent: false,
      summaryPoints: [
        "1. O co chodzi: Coroczna informacja o stanie konta ubezpieczonego w ZUS oraz subkoncie.",
        "2. Ile masz czasu: Dokument ma charakter wyłącznie informacyjny — nie wymaga odpowiedzi.",
        "3. Zysk: Zaktualizowana kwota zasiliła już Twój widok Moja Emerytura 360°."
      ],
      rawExcerpt: "Informacja o stanie konta ubezpieczonego na dzień 31.12.2025 wraz z waloryzacją składek za okres..."
    }
  ],
  wyslane: [
    {
      id: "ed-sent-1",
      recipient: "Urząd Miejski w Gdańsku — Wydział Komunikacji",
      title: "Zawiadomienie o zachowaniu tablic rejestracyjnych GD 4829X",
      sentAt: "25.11.2026, 16:04",
      epoNo: "EPO-WYS-2026-771204",
      status: "Doręczono · EPO ✓"
    }
  ],
  recipients: [
    "Pierwszy Urząd Skarbowy w Gdańsku (AE:PL-22014-88100-USGD-01)",
    "Urząd Miejski w Gdańsku (AE:PL-22011-10020-UMGD-01)",
    "Sąd Rejonowy Gdańsk-Północ (AE:PL-88120-33019-SRGD-02)",
    "ZUS Oddział w Gdańsku (AE:PL-10002-77400-ZUSG-01)"
  ]
};

export const EDUCATION_STAGES = {
  zlobek: {
    id: "zlobek",
    shortLabel: "👶 Żłobek",
    title: "Nabór do żłobka 2026/2027",
    candidate: "Leon M. (ur. 03.09.2022)",
    sourceBadge: "PESEL + ZUS + IKP (0 załączników)",
    score: "145 pkt",
    needSecondParent: true,
    feeNote: "Wniosek bezpłatny (0 zł) · wymagana zgoda obojga rodziców w telefonie",
    criteria: [
      "✓ Rozliczanie PIT w Gdańsku (MF e-Urząd Skarbowy): +60 pkt",
      "✓ Aktywność zawodowa obojga rodziców (ZUS PUE): +50 pkt",
      "✓ Karta Dużej Rodziny (KDR aktywna): +20 pkt",
      "✓ Obowiązkowe szczepienia ochronne (IKP): +15 pkt"
    ],
    options: [
      { id: "zl1", name: "Żłobek nr 3 „Bursztynek” (ul. Grunwaldzka 44)", meta: "0,8 km od domu · Wolne miejsca: 6" },
      { id: "zl2", name: "Żłobek nr 7 „Meewka” (ul. Kościuszki 19)", meta: "1,4 km od domu · Wolne miejsca: 3" },
      { id: "zl3", name: "Żłobek Niepubliczny „Kropelka” (dofinansowany 1 500 zł)", meta: "2,1 km od domu · Program Aktywnie w Żłobku ✓" }
    ]
  },
  przedszkole: {
    id: "przedszkole",
    shortLabel: "🎨 Przedszkole",
    title: "Rekrutacja do przedszkola",
    candidate: "Leon M. (4 lata · PESEL 22290304119)",
    sourceBadge: "PESEL + SIO + e-Urząd Skarbowy",
    score: "182 pkt",
    needSecondParent: true,
    feeNote: "Wniosek bezpłatny (0 zł) · akceptacja drugiego rodzica push w mObywatelu",
    criteria: [
      "✓ Kontynuacja lub rodzeństwo w tej samej placówce (SIO): +70 pkt",
      "✓ Dochód i PIT obojga rodziców w gminie Gdańsk (MF): +62 pkt",
      "✓ Zameldowanie w obwodzie (Rejestr PESEL): +50 pkt"
    ],
    options: [
      { id: "pr1", name: "Przedszkole Publiczne nr 8 „Neptun” (Śródmieście)", meta: "Oddział integracyjny + angielski · 1,1 km" },
      { id: "pr2", name: "Przedszkole nr 22 (Wrzeszcz Dolny)", meta: "Grupa 4-latków „Żeglarze” · 1,6 km" },
      { id: "pr3", name: "Zespół Szkolno-Przedszkolny nr 4", meta: "Razem ze szkołą siostry Zosi · 1,9 km" }
    ]
  },
  szkola: {
    id: "szkola",
    shortLabel: "🏫 Szkoła",
    title: "Nabór do szkoły (SP / Liceum / Technikum)",
    candidate: "Zosia M. (ur. 14.05.2017 · SIO)",
    sourceBadge: "SIO e-Świadectwo + OKE + PESEL",
    score: "168,5 / 200 pkt",
    needSecondParent: false,
    feeNote: "e-Świadectwo i wynik egzaminu OKE pobierane automatycznie — 0 papieru w sekretariacie",
    criteria: [
      "✓ Oceny na świadectwie + pasek (SIO Ministerstwo Edukacji): pobrane ✓",
      "✓ Wyniki sprawdzianu / egzaminu OKE (KReM): zsynchronizowane ✓",
      "✓ Pierwszeństwo obwodowe i Karta Dużej Rodziny: +30 pkt"
    ],
    options: [
      { id: "sz1", name: "SP nr 14 z Oddziałami Sportowymi i Dwujęzycznymi", meta: "Szkoła pierwszego wyboru · Profil angielski + pływanie" },
      { id: "sz2", name: "I LO im. Mikołaja Kopernika (klasa mat-inf-ang)", meta: "Klasa patronacka Politechniki Gdańskiej" },
      { id: "sz3", name: "Technikum Łączności nr 4 (Programista AI)", meta: "Praktyki w firmach IT + stypendium marszałkowskie" }
    ]
  },
  studia: {
    id: "studia",
    shortLabel: "🎓 Studia",
    title: "Rekrutacja na studia (IRK / POL-on)",
    candidate: "Sebastian M. (Świadectwo Dojrzałości OKE)",
    sourceBadge: "KReM OKE Matura + POL-on + BLIK IRK",
    score: "89,4 / 100 pkt",
    needSecondParent: false,
    feeNote: "Opłata rekrutacyjna IRK: 85,00 zł BLIK (rozliczana razem z jednym wnioskiem na kierunki)",
    criteria: [
      "✓ Świadectwo dojrzałości z KReM (Matematyka R 94%, Angielski R 96%): pobrane ✓",
      "✓ Numer PESEL, zdjęcie biometryczne i skan nie potrzebne — z mDowodu ✓",
      "✓ Po przyjęciu: automatyczna mLegitymacja Studencka (50% PKP/ZTM)"
    ],
    options: [
      { id: "st1", name: "Politechnika Gdańska — Informatyka (WETI · stacjonarne)", meta: "Próg 2025: 81,2 pkt · Szansa przyjęcia: 98% ✓" },
      { id: "st2", name: "Politechnika Gdańska — Sztuczna Inteligencja (AI)", meta: "Próg 2025: 84,0 pkt · Szansa przyjęcia: 94% ✓" },
      { id: "st3", name: "Uniwersytet Gdański — Prawo i Nowe Technologie", meta: "Próg 2025: 76,5 pkt · Szansa przyjęcia: 99% ✓" }
    ]
  }
};

export const SERVICES_CATALOG = [
  { go: "krk", iconKey: "gavel", colorCls: "icon-box--indigo", title: "Zaświadczenie o niekaralności (KRK)", desc: "Sądowe zaświadczenie z KRK w 10 s (PDF + XML, wolontariat 0 zł)", keywords: "krk sąd sad niekaralnosc niekaralności karalność zaswiadczenie zaświadczenie praca dzieci kamilka wolontariat" },
  { go: "edoreczenia", iconKey: "mail", colorCls: "icon-box--cobalt", title: "e-Doręczenia (Skrzynka ADE)", desc: "Odbiór i wysyłka pism urzędowych z EPO — zero papierowego awizo", keywords: "edoreczenia e-doręczenia ade skrzynka poczta urzad sad pismo epo awizo" },
  { go: "nabory", iconKey: "grad", colorCls: "icon-box--emerald", title: "Nabory: Żłobek, Przedszkole, Szkoła, Studia", desc: "Jedna rekrutacja bez papierowych zaświadczeń (ZUS, SIO, OKE, IRK)", keywords: "nabór nabory zlobek żłobek przedszkole szkola szkoła studia rekrutacja irk oKE dziecko" },
  { go: "doc_scan_sign", iconKey: "scanSign", colorCls: "icon-box--cobalt", title: "Skanuj i podpisz dokument", desc: "Papier → PDF + podpis odręczny i Profil Zaufany", keywords: "skan skaner pdf podpis profil zaufany wyslij doreczenia dokument" },
  { go: "dzieci_id", iconKey: "baby", colorCls: "icon-box--emerald", title: "Dowody dzieci (mDowód + IKP)", desc: "mDowód dziecka, mLegitymacja szkolna i zgoda na wyjazd/odbiór", keywords: "dziecko dzieci dowód mlegitymacja szkoła przedszkole ikp zgoda wyjazd" },
  { go: "caller_shield", iconKey: "phone", colorCls: "icon-box--crimson", title: "Tarcza „Kto dzwoni?”", desc: "Sprawdź, czy dzwoni prawdziwy bank lub Policja", keywords: "oszustwo spoofing telefon bank policja alarm cert" },
  { go: "hospital", iconKey: "hospital", colorCls: "icon-box--crimson", title: "Szpital i SOR w 5 sekund", desc: "IKP, alergie, leki i upoważnienie bliskiego", keywords: "sor lekarz recepta alergia nfc karta ice" },
  { go: "kw", iconKey: "home", colorCls: "icon-box--cobalt", title: "Księgi Wieczyste 2.0", desc: "Alert zmian w KW i wykreślenie hipoteki 1-klik", keywords: "mieszkanie dom hipoteka kw sąd bank kredyt" },
  { go: "pension", iconKey: "chart", colorCls: "icon-box--emerald", title: "Moja Emerytura 360°", desc: "Łącznie ZUS, PPK, OFE i IKE w jednym widoku", keywords: "emerytura zus ppk ofe ike ikze kapitał" },
  { go: "auto_choice", iconKey: "car", colorCls: "icon-box--cobalt", title: "Kupno / sprzedaż auta", desc: "Skan papierowej umowy lub cyfrowa umowa P2P", keywords: "samochód pojazd umowa pcc3 rejestracja oc cepik" },
  { go: "rowery_id", iconKey: "bike", colorCls: "icon-box--amber", title: "Moje rowery i e-Znakowanie Policji", desc: "Paszport roweru, numer ramy, OC i alert kradzieży 1-klik", keywords: "rower rowery ebike kross ecobike numer ramy kradzież policja znakowanie wiberoo pojazd" },
  { go: "crash", iconKey: "car", colorCls: "icon-box--amber", title: "mStłuczka 2.0 (Offline i UE)", desc: "Spisanie kolizji bez sieci i z autem zagranicznym", keywords: "kolizja wypadek stłuczka offline ue oc" },
  { go: "job", iconKey: "briefcase", colorCls: "icon-box--cobalt", title: "Pierwszy dzień w pracy", desc: "Cyfrowa teczka HR, dyplom i e-PIT-2", keywords: "praca kadry hr dyplom pit zus" },
  { go: "bereave", iconKey: "heart", colorCls: "icon-box--indigo", title: "Wsparcie po stracie (6 w 1)", desc: "Akt zgonu, zasiłek ZUS 7 000 zł, banki i media", keywords: "zgon pogrzeb zasiłek zus spadek media" },
  { go: "birth", iconKey: "baby", colorCls: "icon-box--emerald", title: "Narodziny dziecka (4 w 1)", desc: "Imię w USC, PESEL, meldunek i 800+", keywords: "dziecko narodziny usc pesel 800+" }
];

export const PENSION_DATA = {
  total: "418 640 zł",
  monthlyNow: "5 420 zł",
  monthlyPlus2Y: "6 310 zł",
  pillars: [
    { name: "ZUS (konto + subkonto)", amount: "312 400 zł", share: "75%" },
    { name: "PPK (Pracownicze Plany Kapitałowe)", amount: "48 900 zł", share: "12%" },
    { name: "IKE / IKZE (dobrowolne)", amount: "31 200 zł", share: "7%" },
    { name: "OFE", amount: "26 140 zł", share: "6%" }
  ]
};

export const TOUR_STEPS = [
  {
    screen: "hub",
    title: "1. Ekran główny (Calm UI 2026)",
    body: "Zero duplikatów: mFirma jest tylko w górnym przełączniku, karty są czyste i czytelne, a na dole działa lekka pigułka Asystenta AI."
  },
  {
    screen: "znak",
    title: "2. Stos Dokumentów + żywy hologram",
    body: "Nakładające się karty (mDowód, Auto i Rowery, mPrawo jazdy, KDR, Dzieci) z tykającym zegarem co do sekundy, zastrzeżeniem PESEL i Znak 18+ ZKP."
  },
  {
    screen: "caller_shield",
    title: "3. Tarcza „Kto do mnie dzwoni?”",
    body: "Ochrona przed oszustwami „na pracownika banku lub policjanta”: obywatel od razu widzi, czy połączenie jest zweryfikowane kryptograficznie."
  },
  {
    screen: "auto_p2p",
    title: "4. Umowa auta P2P bez urzędu",
    body: "Skan mObywatela drugiej osoby + wpisanie tablicy rejestracyjnej lub skan mPojazdu. Podpis QES, PCC-3 i oszczędność 93,50 zł na tablicach UE."
  },
  {
    screen: "kw",
    title: "5. Księgi Wieczyste 2.0 (Hipoteka)",
    body: "Bank wysyła cyfrową zgodę, a obywatel 1 kliknięciem wykreśla hipotekę w sądzie oraz ma darmowy Alert KW przed nieuprawnionym wpisem."
  },
  {
    screen: "mfirma",
    title: "6. Tryb mFirma (KSeF + Start firmy)",
    body: "Powiadomienia o fakturach FA(3), tarcza 14 dni dla e-Doręczeń, delegacje na NIP biura rachunkowego oraz pełne 1 Okienko założenia firmy."
  }
];

export const SVG_EXPORTS = [
  { file: "09_Portfel_Dokumenty_Stack_mDowod.svg", title: "09A • Dokumenty: Stos kart + zegar (v2)" },
  { file: "01_Hub_DualContext_OfflineFirst.svg", title: "01 • Start: Obywatel ⇄ mFirma (v2)" },
  { file: "23_Tarcza_Kto_Dzwoni_AntySpoofing.svg", title: "23 • NOWOŚĆ: Tarcza „Kto dzwoni?” (Anty-Oszustwo)" },
  { file: "24_Ksiegi_Wieczyste_2_0_Hipoteka_AlertKW.svg", title: "24 • NOWOŚĆ: Księgi Wieczyste 2.0 (Hipoteka + Alert KW)" },
  { file: "25_Moja_Emerytura_360_ZUS_PPK_IKE.svg", title: "25 • NOWOŚĆ: Moja Emerytura 360° (ZUS + PPK + IKE)" },
  { file: "19_mFirma_KSeF_Alert_mDoreczenia.svg", title: "19 • mFirma: Faktury KSeF & e-Doręczenia" },
  { file: "20_mFirma_Corppass_QES_B2B.svg", title: "20 • mFirma: Uprawnienia biura & Podpis B2B" },
  { file: "21_Auto_Kupno_Sprzedaz_2Opcje.svg", title: "21 • Auto: Kupno / Sprzedaż (2 opcje)" },
  { file: "22_Auto_Generator_Umowy_P2P.svg", title: "22 • Auto: Cyfrowa umowa P2P" },
  { file: "16_mStluczka_2_0_Offline_EU.svg", title: "16 • mStłuczka 2.0: Tryb offline i auta z UE" },
  { file: "09_mWiek_DoubleBlind_ZKP_mKartaPobytu.svg", title: "09 • Potwierdzenie wieku 18+ i mKarta Pobytu" },
  { file: "10_Slad_Danych_DataTracker_PLLuM_OptIn.svg", title: "10 • Ślad Danych i tryb prywatności AI" },
  { file: "26_Skaner_Dokumentow_PDF_Profil_Zaufany_WyslijDo.svg", title: "26 • NOWOŚĆ: Skaner PDF + Podpis PZ + Wyślij do" },
  { file: "27_Tryb_Wysokiego_Kontrastu_Czarno_Zolty_WCAG_AAA.svg", title: "27 • NOWOŚĆ: Kontrast Czarno-Żółty (Black & Yellow AAA)" },
  { file: "28_Dowody_Dzieci_mDowod_mLegitymacja_IKP.svg", title: "28 • NOWOŚĆ: Dowody dzieci (mDowód + mLegitymacja + IKP)" },
  { file: "29_Moje_Pojazdy_Rowery_eZnakowanie_Policja.svg", title: "29 • NOWOŚĆ: Moje pojazdy — Rowery i e-Znakowanie Policji" },
  { file: "30_Krajowy_Rejestr_Karny_Niekaralnosc.svg", title: "30 • NOWOŚĆ: Zaświadczenie z sądu (Niekaralność KRK)" },
  { file: "31_eDoreczenia_Skrzynka_ADE_Obywatela.svg", title: "31 • NOWOŚĆ: e-Doręczenia (Skrzynka ADE Obywatela)" },
  { file: "32_Nabory_Edukacja_Zlobek_Przedszkole_Szkola_Studia.svg", title: "32 • NOWOŚĆ: Nabory (Żłobek, Przedszkole, Szkoła, Studia)" }
];