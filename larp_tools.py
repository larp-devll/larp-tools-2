#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# ==============================================================================
# LARP TOOLS v69.420
# Il tool OSINT più potente che non funzionerà mai nella storia dell'umanità
#
# AVVISO LEGALE: Questo script è satirico. Non fa nulla di reale.
# Se pensi che questo tool funzioni davvero, hai bisogno di touch grass urgente.
#
# "Con grande LARP arriva grande responsabilità di non fare nulla"
#                                               — Uncle Ben, probabilmente
# ==============================================================================

import sys
import time
import random
import argparse
from colorama import Fore, Back, Style, init
from rich.console import Console
from rich.progress import Progress, SpinnerColumn, BarColumn, TextColumn, TimeElapsedColumn
from rich.panel import Panel
from rich.table import Table
from rich.text import Text
from rich import print as rprint
from rich.align import Align

# Inizializza colorama (perché senza colori non siamo hacker, siamo solo tristi)
init(autoreset=True)
console = Console()

# ==============================================================================
# COSTANTI — modificarle non servirà a nulla ma ti farà sentire produttivo
# ==============================================================================

VERSION = "69.420"
LARP_LEVEL = "OMEGA"

# Messaggi di errore generici per risparmio di neuroni
ERRORI_ITALIANI = [
    "❌ ERRORE: Il server ha rifiutato la tua vibrazione energetica.",
    "❌ Database irraggiungibile. Probabilmente è lunedì.",
    "❌ Accesso negato dal Re del LARP.",
    "❌ Il firewall ti ha guardato negli occhi e ha riso.",
    "❌ Timeout. Il target ha smesso di esistere.",
    "❌ 403 Forbidden: Non sei abbastanza hacker.",
    "❌ Il proxy anonimo ti ha bloccato perché ti conosce.",
    "❌ Stack overflow nell'immaginazione.",
]

# Frasi di caricamento per sembrare seri
LOADING_PHRASES = [
    "Penetrazione dei firewall galattici in corso...",
    "Consultazione del Necronomicon digitale...",
    "Decriptando gli archivi del Vaticano...",
    "Bypassando la sicurezza della CIA (quella finta)...",
    "Interrogando i server del metaverso abbandonato...",
    "Caricamento moduli oscuri da GitHub privato...",
    "Triangolazione satellitare con il GPS del bar sotto casa...",
    "Connessione al darkweb tramite Internet Explorer 6...",
    "Compilando exploit in Pascal...",
    "Bruteforcing con dizionario 'password123' e varianti...",
    "Analisi delle onde energetiche digitali...",
    "Contatto con intelligence extraterrestre...",
]

# ==============================================================================
# BANNER — la parte più importante dell'intero script
# ==============================================================================

def print_banner():
    """
    Stampa il banner epico. Senza questo, il tool non ha senso.
    Con questo, il tool ha ancora meno senso, ma almeno è bello.
    """
    console.clear()

    banner = r"""
[bold red]
    ██╗      █████╗ ██████╗ ██████╗     ████████╗ ██████╗  ██████╗ ██╗     ███████╗
    ██║     ██╔══██╗██╔══██╗██╔══██╗    ╚══██╔══╝██╔═══██╗██╔═══██╗██║     ██╔════╝
    ██║     ███████║██████╔╝██████╔╝       ██║   ██║   ██║██║   ██║██║     ███████╗
    ██║     ██╔══██║██╔══██╗██╔═══╝        ██║   ██║   ██║██║   ██║██║     ╚════██║
    ███████╗██║  ██║██║  ██║██║            ██║   ╚██████╔╝╚██████╔╝███████╗███████║
    ╚══════╝╚═╝  ╚═╝╚═╝  ╚═╝╚═╝            ╚═╝    ╚═════╝  ╚═════╝ ╚══════╝╚══════╝
[/bold red]"""

    dragon = r"""[bold yellow]
         ≋≋≋  LARP TOOLS v69.420  ≋≋≋
    🐉  Il Dragone dell'OSINT Inutile  🐉
    ⚔️   Forgiato nelle fiamme del Nulla  ⚔️
[/bold yellow]"""

    matrix = r"""[bold green]
    01001100 01000001 01010010 01010000  ←  Questo è "LARP" in binario
    (Sì, l'abbiamo verificato. Sì, era necessario? No.)
    ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░
    ░ SISTEMA ATTIVO  ░  LARP LEVEL: OMEGA ░
    ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░
[/bold green]"""

    rprint(banner)
    rprint(dragon)
    rprint(matrix)
    console.print()


def print_menu():
    """
    Stampa il menu principale. 12 opzioni, 0 funzionanti.
    Efficienza del 0%. Siamo fieri.
    """
    table = Table(title="⚔️  LARP TOOLS — MENU PRINCIPALE  ⚔️", border_style="bold red")
    table.add_column("#", style="bold yellow", width=4, justify="center")
    table.add_column("Tool OSINT", style="bold white")
    table.add_column("Stato", style="bold green", width=20)
    table.add_column("LARP Level", style="bold magenta", width=12)

    tools = [
        ("01", "🕵️  Username Deep LARP",              "● ATTIVO",  "OMEGA"),
        ("02", "📧  Email Tracer (Medieval Edition)",   "● ATTIVO",  "ALTO"),
        ("03", "📱  Phone Number Reality Breaker",      "● ATTIVO",  "MASSIMO"),
        ("04", "🌐  IP Address LARP Trace",             "● ATTIVO",  "EPICO"),
        ("05", "👁️  Social Media Stalker Sim 3000",    "● ATTIVO",  "ILLEGALE*"),
        ("06", "😶  Facial Recognition Meme Finder",    "● ATTIVO",  "AI FAKE"),
        ("07", "🏛️  Government Database Troll Access", "● ATTIVO",  "404"),
        ("08", "🕸️  Dark Web Scraper (Tor Finto)",     "● ATTIVO",  "SCURO"),
        ("09", "₿   Bitcoin Wallet LARP Tracker",       "● ATTIVO",  "CRYPTO"),
        ("10", "🔓  Password Cracker (LARP Edition)",   "● ATTIVO",  "BRUTE"),
        ("11", "💔  Ex-Tracker OSINT",                  "● ATTIVO",  "TRISTE"),
        ("12", "👩  Mia Madre Intelligence Module",     "● ATTIVO",  "TOP SECRET"),
    ]

    for num, nome, stato, livello in tools:
        table.add_row(num, nome, stato, livello)

    console.print(Align.center(table))
    console.print()
    console.print(Align.center("[bold cyan]* ILLEGALE solo moralmente, non praticamente perché non funziona[/bold cyan]"))
    console.print()
    console.print(Align.center("[bold white][ 0 ] Esci  |  [ ? ] Crediti  |  Premi ENTER per confermare[/bold white]"))
    console.print()


# ==============================================================================
# UTILITY — funzioni di supporto per il massimo dell'inutilità professionale
# ==============================================================================

def larp_sleep(seconds: float):
    """Aspetta. Non fa nulla di utile in questo tempo. Esattamente come il tool."""
    time.sleep(seconds)


def progress_bar_inutile(description: str, steps: int = 20, delay: float = 0.15):
    """
    Progress bar che sembra fare qualcosa ma in realtà non fa niente.
    Come la maggior parte delle riunioni aziendali.
    """
    with Progress(
        SpinnerColumn(spinner_name="dots12", style="bold red"),
        TextColumn("[bold cyan]{task.description}"),
        BarColumn(bar_width=40, style="red", complete_style="bold green"),
        TextColumn("[bold yellow]{task.percentage:>3.0f}%"),
        TimeElapsedColumn(),
        console=console,
    ) as progress:
        task = progress.add_task(description, total=steps)
        for i in range(steps):
            larp_sleep(delay + random.uniform(0, 0.1))
            # A volte rallentiamo drammaticamente per più tensione
            if random.random() < 0.15:
                progress.update(task, description=f"[bold red]{random.choice(LOADING_PHRASES)}")
                larp_sleep(random.uniform(0.3, 0.8))
            progress.advance(task)


def dramatic_print(text: str, delay: float = 0.04):
    """
    Stampa testo carattere per carattere come nei film di hacker anni '90.
    Completamente inutile nel 2026. Perfetto.
    """
    for char in text:
        print(char, end='', flush=True)
        time.sleep(delay)
    print()


def fake_ip():
    """Genera un IP falso per sembrare più convincente del necessario."""
    return f"{random.randint(1,254)}.{random.randint(0,255)}.{random.randint(0,255)}.{random.randint(1,254)}"


def fake_coordinates():
    """Coordinate GPS false. Sono sempre nel mezzo del mare."""
    return f"{random.uniform(-89, 89):.6f}°N, {random.uniform(-179, 179):.6f}°E"


def get_input_target(label: str) -> str:
    """
    Chiede l'input all'utente con stile.
    Qualsiasi cosa inserisca, non cambierà nulla.
    """
    console.print(f"\n[bold yellow]🎯 TARGET: [/bold yellow]", end="")
    target = console.input(f"[bold white]Inserisci {label}: [/bold white]")
    if not target.strip():
        target = "LARP_USER_IGNOTO"
    return target.strip()


def print_separator():
    console.print("\n[bold red]" + "═" * 70 + "[/bold red]\n")


def print_section_header(title: str):
    console.print(Panel(f"[bold red]{title}[/bold red]", border_style="bold yellow"))
    console.print()


# ==============================================================================
# I 12 TOOL FAKE — il cuore pulsante del nulla più elaborato
# ==============================================================================

def tool_01_username_deep_larp():
    """
    Tool 01: Username Deep LARP
    Cerca username su piattaforme che non esistono più dal 2015.
    """
    print_section_header("🕵️  USERNAME DEEP LARP — Ricerca Multi-Dimensionale")

    username = get_input_target("username da tracciare")
    console.print(f"\n[bold green]> Avvio ricerca profonda per: [bold red]{username}[/bold red][/bold green]")
    console.print("[dim]> Connessione a 847 piattaforme (di cui 6 esistono ancora)...[/dim]\n")

    platforms = [
        "MySpace", "Friendster", "Google+", "Vine", "MSN Spaces",
        "Bebo", "Hi5", "Orkut", "Xanga", "AIM Profiles",
        "Instagram", "TikTok", "OnlyFans", "LinkedIn",
        "Dark Web Forum v3.1", "Matrix Federation Nodo IT-42",
        "Database Segreto CIA (mirror)", "Archivio Vaticano Digitale",
    ]

    progress_bar_inutile("Scansione piattaforme in corso...", steps=30, delay=0.12)

    console.print("\n[bold cyan]═══ RISULTATI RICERCA ═══[/bold cyan]\n")

    # Risultati completamente inventati ma dall'aria professionale
    found = random.randint(0, 3)
    for p in random.sample(platforms, found):
        console.print(f"  [bold green]✓ TROVATO[/bold green] su [bold white]{p}[/bold white] — "
                      f"ultimo accesso: {random.randint(1,28)}/{random.randint(1,12)}/{random.randint(2015,2019)}")
        larp_sleep(0.3)

    console.print(f"\n  [bold red]✗ NON TROVATO[/bold red] su {len(platforms)-found} piattaforme")

    progress_bar_inutile("Analisi comportamentale AI (finta)...", steps=15, delay=0.2)

    console.print(Panel(
        f"""[bold red]⚠ ANALISI PSICOLOGICA LARP (NON REALE) ⚠[/bold red]

[white]Username:[/white] [yellow]{username}[/yellow]
[white]Threat Level:[/white] [red]{"MOLTO LARP" if len(username) > 8 else "ABBASTANZA LARP"}[/red]
[white]Probabilità che abbia vita sociale:[/white] [red]{random.randint(0, 12)}%[/red]
[white]Probabilità che usi ancora Internet Explorer:[/white] [red]{random.randint(60, 99)}%[/red]
[white]Verdetto AI:[/white] [bold magenta]"{username}" ha sicuramente un account su una piattaforma\n         che non esiste più e non si ricorda la password.[/bold magenta]

[dim italic]NOTA: Questi dati sono completamente inventati. LARP.[/dim italic]""",
        border_style="bold red"
    ))


def tool_02_email_tracer_medieval():
    """
    Tool 02: Email Tracer Medieval Edition
    Traccia le email usando tecnologia del XIV secolo.
    """
    print_section_header("📧  EMAIL TRACER — Medieval Edition™")

    email = get_input_target("indirizzo email (o pergamena digitale)")
    console.print(f"\n[bold green]> Dispiego dei piccioni viaggiatori digitali per: [red]{email}[/red][/bold green]")
    console.print("[dim]> Interrogazione del Mago del DNS in corso...[/dim]\n")

    progress_bar_inutile("Consultazione degli archivi medievali...", steps=25, delay=0.15)

    # Controllo se l'email è valida (non lo è mai per i nostri scopi)
    dominio = email.split("@")[-1] if "@" in email else "dominio.sconosciuto"

    console.print(f"\n[bold cyan]═══ REPORT EMAIL MEDIEVALE ═══[/bold cyan]\n")

    dati_finti = [
        ("Dominio", dominio, "green"),
        ("Server MX", f"mx{random.randint(1,9)}.{dominio}", "white"),
        ("IP Finto del Server", fake_ip(), "yellow"),
        ("Posizione Geografica", random.choice(["Castello di Shadowmere", "Borgo di Pixel", "Torre del LARP", "Dungeon del WiFi Lento"]), "magenta"),
        ("Proprietario (inventato)", random.choice(["Marchese di Spam", "Cavaliere del Phishing", "Arcivescovo di Gmail", "Stregone di Outlook"]), "red"),
        ("Data Creazione (falsa)", f"Anno Domini {random.randint(1995, 2005)}", "cyan"),
        ("Livello LARP del Dominio", f"{random.randint(60,100)}% MEDIEVAL", "bold red"),
    ]

    table = Table(border_style="yellow")
    table.add_column("Campo", style="bold yellow")
    table.add_column("Valore Inventato", style="white")

    for campo, valore, stile in dati_finti:
        table.add_row(campo, f"[{stile}]{valore}[/{stile}]")

    console.print(table)

    progress_bar_inutile("Analisi breach database immaginari...", steps=20, delay=0.18)

    breaches_fake = random.randint(3, 47)
    console.print(f"\n[bold red]⚔️  TROVATA IN {breaches_fake} BREACH (tutti inventati)[/bold red]")
    console.print("[dim italic]Tra cui: LinkedIn 2016 (reale), Adobe 2013 (reale), LARPDatabase 2024 (non reale)[/dim italic]")
    console.print(f"\n[bold yellow]VERDETTO MEDIEVALE:[/bold yellow] Questa email ha più segreti di un palazzo reale.")
    console.print("[bold magenta]Consiglio del Mago: Cambia password ogni 300 anni, minimo.[/bold magenta]")


def tool_03_phone_reality_breaker():
    """
    Tool 03: Phone Number Reality Breaker
    Non solo traccia il numero, rompe la realtà stessa per farlo.
    """
    print_section_header("📱  PHONE NUMBER REALITY BREAKER — v∞")

    phone = get_input_target("numero di telefono (con o senza +39, non cambia nulla)")
    console.print(f"\n[bold green]> Inizializzazione rottura della realtà per: [red]{phone}[/red][/bold green]")
    console.print("[dim]> Connessione ai satelliti immaginari... [/dim]\n")

    progress_bar_inutile("Bypassando la realtà stessa...", steps=35, delay=0.1)

    operatori_inventati = [
        "TIM (in realtà Telecom del LARP)",
        "Vodafone (in realtà Vodafone del Metaverso)",
        "WIND TRE (in realtà WIND TRE e mezzo)",
        "Iliad (in realtà non è illusione, è Iliad)",
        "CoopVoce (in realtà è una cooperativa di voci)",
        "Ho Mobile (in realtà 'Ho Fatto il LARP Mobile')",
    ]

    console.print(Panel(
        f"""[bold red]📱 REPORT NUMERO: {phone}[/bold red]

[bold cyan]INFORMAZIONI BASE (INVENTATE):[/bold cyan]
  Operatore:      [yellow]{random.choice(operatori_inventati)}[/yellow]
  Tipo Numero:    [white]{random.choice(["Mobile", "Fisso", "VoIP", "Passaporto Galleggiante", "Satellite Privato"])}[/white]
  Paese:          [white]{random.choice(["Italia", "Italia (probabilmente)", "Sicuramente Italia", "Non Italia ma vuol fare l'italiano"])}[/white]
  Prefisso Area:  [white]{random.choice(["Roma", "Milano", "Napoli", "Borgo LARP (BO)", "Mordor Sud"])}[/white]
  SPAM Score:     [red]{random.randint(0,100)}/100 (punteggio inventato)[/red]

[bold cyan]ANALISI COMPORTAMENTALE (FALSA):[/bold cyan]
  Numero chiamate perse ignorate:   [red]{random.randint(0, 847)}[/red]
  Probabilità WhatsApp con 2 spunte blu lette: [red]{random.randint(70,99)}%[/red]
  Genere musicale suoneria:   [magenta]{random.choice(["Trap italiana", "Melodie LARP", "Silenzio (adulthood)", "Ancora la stessa suoneria di default dal 2018"])}[/magenta]
  Carattere (AI bullshit):    [white]{random.choice(["LARP Avanzato", "Troll Intermedio", "Hacker del Sabato", "Osservatore Passivo di Meme"])}[/white]

[bold red]LOCALIZZAZIONE GPS FINTA:[/bold red]
  Coordinate: {fake_coordinates()}
  Zona: [yellow]{random.choice(["Vicino a un bar", "In macchina probabilmente", "Sul divano di sicuro", "In bagno (dati sensibili)"])}[/yellow]

[dim italic]NOTA: Se riconosci questo numero stai proiettando. È tutto inventato.[/dim italic]""",
        border_style="bold cyan"
    ))


def tool_04_ip_larp_trace():
    """
    Tool 04: IP Address LARP Trace
    Geolocalizzazione con precisione di un metro... del 1842.
    """
    print_section_header("🌐  IP ADDRESS LARP TRACE — Geolocalizzazione Quantistica")

    ip = get_input_target("indirizzo IP da tracciare (es: 8.8.8.8 o 'quello cattivo')")
    console.print(f"\n[bold green]> Triangolazione satellitare per: [red]{ip}[/red][/bold green]")
    console.print("[dim]> Lancio dei satelliti immaginari LARP-1 e LARP-2...[/dim]\n")

    progress_bar_inutile("Triangolazione quantistica in corso...", steps=28, delay=0.13)
    progress_bar_inutile("Consultazione con geolocalizzazione ad occhio...", steps=15, delay=0.2)

    posti_assurdi = [
        "Ufficio del Presidente degli Stati Uniti (Stanza del LARP)",
        "Server Farm sotto il Colosseo, Roma",
        "Data Center nel Cratere del Vesuvio",
        "Bunker NATO-LARP, coordinate segrete",
        "Appartamento 404, Via Non Trovata, Milano",
        "Supermercato Esselunga (reparto IT), Bergamo",
        "Castello di Hogwarts (IP riservato)",
        "Il cloud (fisicamente. Una nuvola.)",
    ]

    isp_finti = [
        "Fastweb (ma lento)",
        "TIM Internet (del XIV Secolo)",
        "LARP Telecom Italia",
        "Cloudflare del Vaticano",
        "Amazon AWS Dungeon Region",
        "Google Fibra dei Sogni",
    ]

    console.print(Panel(
        f"""[bold red]🌐 TRACE COMPLETATO: {ip}[/bold red]

[bold yellow]LOCALIZZAZIONE LARP:[/bold yellow]
  Indirizzo Fisico:   [white]{random.choice(posti_assurdi)}[/white]
  Coordinate GPS:     [yellow]{fake_coordinates()}[/yellow]
  Paese:              [white]IT — Italia (o un VPN italiano di qualcuno)[/white]
  ISP:                [cyan]{random.choice(isp_finti)}[/cyan]
  ASN:                [dim]AS{random.randint(10000,99999)} (inventato)[/dim]
  PTR Record:         [dim]larp-{random.randint(100,999)}.fake.osint.lol[/dim]
  Reverse DNS:        [dim]{ip}.in-addr.arpa → nessuno risponde[/dim]

[bold yellow]ANALISI SICUREZZA (BULLSHIT COMPLETO):[/bold yellow]
  VPN Rilevata:    [red]{"SÌ (probabilmente)" if random.random() > 0.5 else "NO (ma non siamo sicuri)"}[/red]
  Tor Node:        [red]{"SÌ (tipo)" if random.random() > 0.7 else "NO (ma ci sembra Tor)"}[/red]
  Proxy:           [red]{"SÌ (immaginario)" if random.random() > 0.4 else "Forse"}[/red]
  Hosting:         [red]{"Sicuramente qualcosa" if random.random() > 0.5 else "Sì"}[/red]
  Risk Score:      [bold red]{random.randint(0,100)}/100 — SIGNIFICATO: nulla[/bold red]
  Threat Level:    [magenta]{random.choice(["SCRIPT KIDDIE", "LARP OPERATOR", "HACKER DEL WEEKEND", "MINACCIA EPICA", "BENIGNO MA SOSPETTO"])}[/magenta]

[dim italic]Questo IP è stato probabilmente cercato da qualcuno che non capisce\ncome funziona internet. Benvenuto.[/dim italic]""",
        border_style="bold green"
    ))


def tool_05_social_media_stalker_sim():
    """
    Tool 05: Social Media Stalker Simulator 3000
    Simula lo stalking in modo completamente etico perché non funziona.
    """
    print_section_header("👁️  SOCIAL MEDIA STALKER SIMULATOR 3000™")

    console.print("[bold red]⚠  AVVISO ETICO: Questo tool simula. Non stalkerizza. Mai. Fine.[/bold red]\n")

    target = get_input_target("nome/username del target (immaginario)")
    console.print(f"\n[bold green]> Dispiego degli spider sociali su: [red]{target}[/red][/bold green]\n")

    social_networks = [
        ("Instagram", "📸"), ("TikTok", "🎵"), ("Twitter/X", "🐦"),
        ("Facebook", "😔"), ("LinkedIn", "💼"), ("BeReal", "😐"),
        ("Pinterest", "📌"), ("Tumblr", "💀"), ("Reddit", "👽"),
        ("Mastodon", "🐘"), ("OnlyFans", "👀"), ("MySpace (ancora?)", "💿"),
    ]

    with Progress(
        SpinnerColumn(spinner_name="earth", style="bold blue"),
        TextColumn("[bold cyan]Scansione {task.description}"),
        BarColumn(bar_width=30),
        TextColumn("[yellow]{task.percentage:>3.0f}%"),
        console=console,
    ) as progress:
        for nome, emoji in social_networks:
            task = progress.add_task(f"{emoji} {nome}", total=random.randint(10, 30))
            for _ in range(progress.tasks[-1].total):
                time.sleep(random.uniform(0.05, 0.15))
                progress.advance(task)

    found_on = random.sample(social_networks, random.randint(2, 5))

    console.print(f"\n[bold cyan]═══ PROFILO SINTETICO DI {target.upper()} (INVENTATO) ═══[/bold cyan]\n")

    table = Table(border_style="cyan", show_header=True)
    table.add_column("Piattaforma", style="bold yellow")
    table.add_column("Username Trovato (Finto)", style="white")
    table.add_column("Follower (Immaginari)", style="bold green")
    table.add_column("Ultima Attività (Falsa)", style="dim")

    for nome, emoji in found_on:
        table.add_row(
            f"{emoji} {nome}",
            f"@{target.lower().replace(' ','_')}{random.randint(1,99)}",
            str(random.randint(3, 50000)),
            f"{random.randint(1,59)} minuti fa",
        )

    console.print(table)

    console.print(f"""
[bold red]🧠 ANALISI PSICOLOGICA AI (COMPLETAMENTE FALSA):[/bold red]

  Personalità Online:  [magenta]{random.choice(["Ghost con ansia sociale", "Lurker professionista", "Poster compulsivo di Stories", "Commenta mai, guarda sempre", "LARP continuo della propria vita"])}[/magenta]
  Ore Online al Giorno: [red]{random.randint(4, 16)} ore[/red] (pura invenzione)
  Contenuto Postato:   [white]{random.choice(["Cibo", "Tramonto", "Quote motivazionali senza fonte", "Selfie in macchina", "Meme di 3 anni fa"])}[/white]
  Threat Level:        [bold red]BASSO — non è una minaccia, sta solo scrollando[/bold red]

[dim italic]Questo tool non ha accesso a nessun social network. LARP.[/dim italic]
""")


def tool_06_facial_recognition_meme():
    """
    Tool 06: Facial Recognition Meme Finder
    Riconosce il tuo volto nel database mondiale dei meme.
    """
    print_section_header("😶  FACIAL RECOGNITION MEME FINDER — Powered by LARP-AI™")

    console.print("[bold cyan]🖼️  Inserisci il percorso di un'immagine (o inventane uno):[/bold cyan]")
    image_path = console.input("[bold white]Path immagine: [/bold white]") or "foto_del_target.jpg"

    console.print(f"\n[bold green]> Caricamento immagine: [red]{image_path}[/red][/bold green]")
    console.print("[dim]> Inizializzazione rete neurale LARP (addestrata su 69 meme)...[/dim]\n")

    progress_bar_inutile("Analisi biometrica facciale con IA del 2009...", steps=40, delay=0.1)
    progress_bar_inutile("Ricerca nel database mondiale dei meme (9gag + ifunny + catcontent)...", steps=20, delay=0.2)

    meme_matches = [
        ("Distracted Boyfriend", "97.4%", "Si gira a guardare i tool OSINT inutili"),
        ("This is Fine Dog", "94.1%", "Ambiente in fiamme, caffè in mano"),
        ("Wojak Crying", "89.7%", "Compatibilità emotiva verificata"),
        ("Giga Chad", "12.3%", "Solo aspirazionalmente"),
        ("NPC Face", "87.2%", "Corrispondenza preoccupante"),
        ("Baby Yoda Sipping Tea", "76.5%", "Ha visto cose che non vuole spiegare"),
    ]

    console.print(f"\n[bold cyan]═══ FACIAL MATCH RESULTS (INVENTATI) ═══[/bold cyan]\n")

    table = Table(border_style="magenta")
    table.add_column("Meme Corrispondente", style="bold white")
    table.add_column("Similarità", style="bold red")
    table.add_column("Diagnosi LARP", style="yellow")

    for meme, perc, diagnosi in random.sample(meme_matches, 4):
        table.add_row(meme, perc, diagnosi)

    console.print(table)

    console.print(f"""
[bold red]🧬 ANALISI DNA DIGITALE DEL VOLTO (PSEUDO-SCIENTIFICA):[/bold red]

  Emozione Prevalente:   [yellow]{random.choice(["Stanchezza esistenziale", "Fame costante", "FOMO acuta", "Serenità di chi ignora le notifiche"])}[/yellow]
  Probabilità NPC:       [red]{random.randint(40,95)}%[/red]
  Meme Karmico:          [magenta]{random.choice(["Boomer reagisce", "Zoomer confused", "Millennial crying", "Gen Alpha incomprensibile"])}[/magenta]
  Prossimo Post Previsto: [white]{random.choice(["Selfie in macchina stasera", "Storia con canzone triste domani", "Foto del cibo nel weekend"])}[/white]

[bold yellow]VERDETTO:[/bold yellow] Il volto analizzato è classificato come [bold red]"HUMAN (non verificato)"[/bold red].

[dim italic]LARP TOOLS non analizza nessun volto reale. Non abbiamo nemmeno letto l'immagine.[/dim italic]
""")


def tool_07_government_database_troll():
    """
    Tool 07: Government Database Troll Access
    Accede ai database governativi con la stessa efficacia di bussare alla porta del Quirinale.
    """
    print_section_header("🏛️  GOVERNMENT DATABASE TROLL ACCESS — Livello: TOP SECRET LARP")

    target = get_input_target("nome del soggetto da ricercare")
    console.print(f"\n[bold green]> Avvio accesso database governativi per: [red]{target}[/red][/bold green]")
    console.print("[dim]> Inizializzazione exploit del Codice Civile...[/dim]\n")

    databases = [
        "Anagrafe Nazionale (ANPR)",
        "Casellario Giudiziale",
        "Registro Imprese",
        "Catasto Immobiliare",
        "Archivio INPS",
        "Database INTERPOL-LARP",
        "CIA World Factbook (sezione privata)",
        "Archivio Segreto Vaticano",
        "File X — FBI Field Office Roma",
        "Database NATO Classificato OMEGA",
    ]

    for db in databases:
        console.print(f"[bold cyan]> Tentativo accesso: [yellow]{db}[/yellow]...[/bold cyan]")
        larp_sleep(random.uniform(0.4, 1.2))
        esito = random.choices(
            ["[bold red]❌ ACCESSO NEGATO[/bold red]",
             "[bold red]❌ 403 FORBIDDEN[/bold red]",
             "[bold red]❌ ACCESSO NEGATO DAL RE DEL LARP[/bold red]",
             "[bold red]❌ TIMEOUT (il server si è stancato)[/bold red]",
             "[bold yellow]⚡ CONNECTING...[/bold yellow]"],
            weights=[35, 25, 25, 10, 5]
        )[0]
        console.print(f"    {esito}")

    console.print()
    progress_bar_inutile("Tentativo di bypass con password 'admin123'...", steps=10, delay=0.3)
    console.print()

    console.print(Panel(
        f"""[bold red]🏛️ RISULTATO FINALE ACCESSO GOVERNATIVO[/bold red]

[bold yellow]TARGET:[/bold yellow] [white]{target}[/white]

[bold red]ESITO:[/bold red] [bold white]ACCESSO COMPLETAMENTE NEGATO[/bold white]

Motivazione ufficiale:
  → Il soggetto non è nel database (o il database non esiste)
  → Il firewall del governo ha riso di te
  → Nessun exploit è stato eseguito perché questo tool è LARP
  → La password 'admin123' non ha funzionato (sorpresa)
  → L'Avvocato dello Stato è stato allertato (no)

[bold cyan]INFORMAZIONI TROVATE SU {target.upper()}:[/bold cyan]
  • È probabilmente una persona (alta certezza)
  • Respira ossigeno con elevata probabilità
  • Ha un'identità digitale da qualche parte
  • Tutto il resto: CLASSIFICATO o INVENTATO

[bold red]NOTA FINALE:[/bold red] [dim]Questo tool non accede a nessun database reale.
Accedere abusivamente a sistemi informatici è un reato (art. 615-ter c.p.).
Non fatelo. Per davvero.[/dim]""",
        border_style="bold red"
    ))


def tool_08_dark_web_scraper_finto():
    """
    Tool 08: Dark Web Scraper (Tor Finto)
    Naviga nel dark web esattamente come faresti con Google.
    Perché è Google.
    """
    print_section_header("🕸️  DARK WEB SCRAPER — Tor Finto Edition™")

    query = get_input_target("cosa cercare nel dark web (termini di ricerca)")
    console.print(f"\n[bold green]> Avvio Tor finto per ricerca: [red]{query}[/red][/bold green]\n")

    # Animazione connessione Tor (finta, ovviamente)
    nodi_finti = [
        ("🇩🇪", "Nodo Germania (Frankfurt)", fake_ip()),
        ("🇳🇱", "Nodo Olanda (Amsterdam)", fake_ip()),
        ("🇸🇪", "Nodo Svezia (Stockholm)", fake_ip()),
        ("🇫🇮", "Nodo Finlandia (Helsinki)", fake_ip()),
        ("🌊", "Nodo LARP (Atlantide)", fake_ip()),
    ]

    console.print("[bold cyan]🔄 Costruzione circuito Tor FINTO:[/bold cyan]")
    for flag, nodo, ip in nodi_finti:
        console.print(f"  {flag} [bold yellow]{nodo}[/bold yellow] → [dim]{ip}[/dim]")
        larp_sleep(0.4)
    console.print("[bold green]✓ Circuito costruito (nella nostra immaginazione)[/bold green]\n")

    progress_bar_inutile("Navigazione .onion links (= Google con adblocker)...", steps=30, delay=0.12)

    risultati_dark_finti = [
        f"[REDACTED].onion — Forum di discussione sui meme vintage",
        f"[CLASSIFIED].onion — Database di password vecchie già pubbliche",
        f"[LARP-HUB].onion — Community di appassionati di LARP (meta)",
        f"[SHADOW].onion — Sito che vende PDF di libri in pubblico dominio",
        f"[NOTHING].onion — Pagina vuota con CSS minimalista",
        f"[FORUM-404].onion — Forum che non risponde dal 2019",
    ]

    console.print(f"\n[bold cyan]═══ RISULTATI DARK WEB per '{query}' (INVENTATI) ═══[/bold cyan]\n")
    for i, r in enumerate(random.sample(risultati_dark_finti, 4), 1):
        console.print(f"  [bold red]{i}.[/bold red] [white]{r}[/white]")
        larp_sleep(0.3)

    console.print(f"""
[bold red]📊 STATISTICHE SESSIONE TOR FINTA:[/bold red]
  IP Nascosto:      [green]SÌ[/green] (non eravamo connessi a nulla)
  Velocità Media:   [yellow]{random.randint(10,200)} KB/s[/yellow] (velocità immaginaria)
  Nodi Attraversati: [cyan]3[/cyan] (di cui 0 reali)
  Dati Trovati:     [red]Nulla di rilevante, come previsto[/red]

[bold yellow]VERDETTO:[/bold yellow] Il dark web non ha informazioni su '{query}'.
O ce le ha, ma questo tool non ci è arrivato perché è LARP.

[dim italic]Il vero Tor è uno strumento legittimo per la privacy. Non è questo.[/dim italic]
""")


def tool_09_bitcoin_wallet_larp_tracker():
    """
    Tool 09: Bitcoin Wallet LARP Tracker
    Traccia wallet crypto con la stessa tecnologia blockchain di tua nonna.
    """
    print_section_header("₿  BITCOIN WALLET LARP TRACKER — Blockchain Immaginaria")

    wallet = get_input_target("indirizzo wallet Bitcoin (o inventane uno)")
    console.print(f"\n[bold green]> Analisi blockchain per: [red]{wallet}[/red][/bold green]")
    console.print("[dim]> Connessione ai nodi LARP della blockchain...[/dim]\n")

    progress_bar_inutile("Sincronizzazione blockchain (tutti i 800GB)...", steps=35, delay=0.1)
    progress_bar_inutile("Analisi transazioni con AI del futuro...", steps=20, delay=0.15)

    saldo_finto = random.uniform(0.00001, 420.69)
    valore_finto = saldo_finto * random.uniform(50000, 100000)

    console.print(Panel(
        f"""[bold yellow]₿ WALLET ANALYSIS REPORT (TUTTO INVENTATO)[/bold yellow]

[bold cyan]WALLET:[/bold cyan] [white]{wallet[:20]}...{wallet[-8:] if len(wallet) > 28 else wallet}[/white]

[bold cyan]SALDO:[/bold cyan]
  BTC:   [bold yellow]{saldo_finto:.8f} BTC[/bold yellow] (= €{valore_finto:,.2f} finti)
  EUR:   [red]Non abbastanza per comprare un caffè a Milano[/red]

[bold cyan]TRANSAZIONI (FINTE):[/bold cyan]
  Totale TX:        {random.randint(1, 9999)}
  Prima TX:         {random.randint(2010, 2017)}-{random.randint(1,12):02d}-{random.randint(1,28):02d} (epoca LARP)
  Ultima TX:        {random.randint(2022, 2024)}-{random.randint(1,12):02d}-{random.randint(1,28):02d}
  Fondi Ricevuti:   {random.uniform(0.1, 100):.8f} BTC (non reali)
  Fondi Inviati:    {random.uniform(0.01, 50):.8f} BTC (nemmeno quelli)

[bold cyan]ANALISI RISCHIO (PSEUDO-SCIENTIFICA):[/bold cyan]
  Exchange Noti:     {random.choice(["Binance (forse)", "Coinbase (tipo)", "Exchange del LARP", "Borsa di Valori di Atlantide"])}
  KYC Status:        {random.choice(["ANONIMO (non lo sappiamo)", "VERIFICATO (non da noi)", "LARP_UNVERIFIED"])}
  Mixer Usato:       {random.choice(["SÌ (probabilmente)", "NO (forse)", "CHI LO SA", "CHIEDI A SATOSHI"])}
  Darknet Markets:   [red]Non classificabile perché non abbiamo dati[/red]

[bold red]VERDETTO LARP:[/bold red]
  Questo wallet probabilmente appartiene a qualcuno.
  Quel qualcuno ha Bitcoin (o li aveva).
  Fine dell'analisi utile.

[dim italic]Questo tool non legge la blockchain. Non può. LARP.[/dim italic]""",
        border_style="bold yellow"
    ))


def tool_10_password_cracker_larp():
    """
    Tool 10: Password Cracker LARP Edition
    Cracking a velocità della luce... di una candela accesa in una stanza buia.
    """
    print_section_header("🔓  PASSWORD CRACKER — LARP Edition™ (Ultra Instinct)")

    console.print("[bold cyan]Modalità di attacco disponibili:[/bold cyan]")
    console.print("  [yellow]1.[/yellow] Dizionario (usando 'rockyou.txt' immaginario)")
    console.print("  [yellow]2.[/yellow] Brute Force (alphabet + numeri + preghiere)")
    console.print("  [yellow]3.[/yellow] Rainbow Table (arcobaleno reale, tabella no)")
    console.print("  [yellow]4.[/yellow] Attacco Psichico™ (brevettato LARP Tools)")
    console.print()
    modalita = console.input("[bold white]Scegli modalità (1-4): [/bold white]") or "4"

    hash_input = get_input_target("hash o servizio da attaccare (es: MD5, SHA256, 'email di lavoro')")
    console.print()

    nomi_modalita = {
        "1": "Dizionario LARP",
        "2": "Brute Force Immaginario",
        "3": "Rainbow Table Finta",
        "4": "Attacco Psichico™"
    }
    nome_mod = nomi_modalita.get(modalita, "Attacco Casuale")

    progress_bar_inutile(f"Caricamento wordlist ({random.randint(10,600)}M di password)...", steps=15, delay=0.15)

    console.print(f"\n[bold cyan]> Avvio {nome_mod} su: [red]{hash_input}[/red][/bold green]\n")

    # Simulazione di tentativi
    passwords_tentate = [
        "password", "123456", "admin", "letmein", "qwerty",
        "password123", "abc123", "monkey", "1234567890",
        "larptools", "hacker2024", "iltuonome123",
        "nonindovinerai", "sicuramente" + str(random.randint(1,999)),
    ]

    for pwd in random.sample(passwords_tentate, 6):
        console.print(f"  [dim]Tentativo: [red]{pwd}[/red] → ✗ ERRATA[/dim]")
        larp_sleep(random.uniform(0.1, 0.3))

    progress_bar_inutile("Tentativo con lista 'le_100_password_piu_usate_in_italia.txt'...", steps=25, delay=0.12)

    # Risultato: sempre fail tranne rarissime volte per il meme
    if random.random() < 0.05:  # 5% di "successo" fake per più laughs
        console.print(Panel(
            "[bold green]✓ PASSWORD TROVATA (non è vera)[/bold green]\n\n"
            f"Password: [bold red]{'hunter2' if random.random() > 0.5 else 'admin123'}[/bold red]\n\n"
            "[dim italic]Scherzo. Questa è la password di riferimento meme.\nNon abbiamo crackato nulla.[/dim italic]",
            border_style="bold green"
        ))
    else:
        console.print(Panel(
            f"""[bold red]✗ PASSWORD NON TROVATA[/bold red]

Tentativi effettuati:  [yellow]{random.randint(100000, 99999999):,}[/yellow] (tutti falliti)
Tempo impiegato:       [yellow]{random.uniform(0.1, 420):.2f} secondi[/yellow]
Velocità:              [yellow]{random.randint(1000, 999999):,} hash/s[/yellow] (inventata)
Progressso dizionario: [red]100% completato, 0% utile[/red]

[bold yellow]MOTIVO DEL FALLIMENTO:[/bold yellow]
  → La password è troppo lunga
  → O troppo corta
  → O è una frase con simboli
  → O semplicemente questo tool è LARP
  → Probabilmente tutte le precedenti

[bold cyan]CONSIGLIO SINCERO:[/bold cyan] Usa un password manager.
Non questo tool. Un password manager vero.

[dim italic]Il cracking di password su sistemi non autorizzati è illegale.\nQuesto tool non cracca nulla. Doppia protezione.[/dim italic]""",
            border_style="bold red"
        ))


def tool_11_ex_tracker_osint():
    """
    Tool 11: Ex-Tracker OSINT
    Il tool più usato della suite. Diciamocelo.
    """
    print_section_header("💔  EX-TRACKER OSINT — Emotional Intelligence Edition")

    console.print("[bold red]⚠  AVVISO TERAPEUTICO: Hai davvero bisogno di questo?[/bold red]")
    console.print("[bold yellow]    Risposta onesta: No. Ma vai avanti lo stesso.[/bold yellow]\n")

    nome_ex = get_input_target("nome dell'ex (o chi ti ha ghostato)")
    console.print(f"\n[bold green]> Avvio investigazione emotiva su: [red]{nome_ex}[/red][/bold green]\n")

    # Fasi dell'elaborazione del lutto in progress bars
    fasi_lutto = [
        ("Negazione: ricerca social attivi...", 15),
        ("Rabbia: scan email e numero vecchio...", 12),
        ("Contrattazione: controllo ultimi accessi WhatsApp...", 18),
        ("Depressione: analisi like su tue storie...", 14),
        ("Accettazione (opzionale)...", 8),
    ]

    for fase, steps in fasi_lutto:
        progress_bar_inutile(fase, steps=steps, delay=0.18)

    posizioni_assurde = [
        f"Un posto che non è casa tua",
        f"Probabilmente felice (scusa)",
        f"Con qualcuno di meglio (statistica pura)",
        f"Fuori a divertirsi mentre tu usi questo tool",
        f"Instagram Stories: attivo 2 minuti fa",
        f"Ha appena postato una foto sorridente. Coincidenza? Sì.",
    ]

    stato_relazione_attuale = [
        "In una relazione (con la persona giusta per loro, non tu)",
        "Single ma non disponibile",
        "Ha rifatto completamente la vita",
        "Ti ha rimosso da tutti i social",
        f"Ha bloccato il tuo numero da {random.randint(1,18)} mesi",
        "Ti ha dimenticato con efficienza industriale",
    ]

    console.print(Panel(
        f"""[bold red]💔 REPORT FINALE: {nome_ex.upper()}[/bold red]

[bold cyan]LOCALIZZAZIONE:[/bold cyan]
  Posizione Fisica:   [white]{random.choice(posizioni_assurde)}[/white]
  Attività Online:    [yellow]Attivo/a {random.randint(2, 59)} minuti fa (non su tue storie)[/yellow]
  Ultimo Avvistamento: [dim]Vita sua, non la tua[/dim]

[bold cyan]STATO EMOTIVO RILEVATO (INVENTATO):[/bold cyan]
  Umore:         [green]{random.choice(["Bene", "Meglio di prima", "Sereno/a", "Decisamente avanti"])}[/green]
  Pensieri su di te: [red]{random.randint(0, 2)} al mese (in diminuzione)[/red]
  Nostalgia:     [yellow]{random.choice(["Bassa", "Minima", "Zero", "Trascurabile"])}[/yellow]

[bold cyan]SITUAZIONE ATTUALE:[/bold cyan]
  [white]{random.choice(stato_relazione_attuale)}[/white]

[bold red]━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━[/bold red]

[bold yellow]🧠 ANALISI PSICOLOGICA (GRATIS E NON RICHIESTA):[/bold yellow]

  Usare questo tool non ti farà stare meglio.
  Non cambierà quello che è successo.
  Non risponderà alle tue domande reali.

  [bold white]La risposta che cerchi non è in nessun database.[/bold white]

  [bold cyan]Consiglio vero:[/bold cyan] Parla con qualcuno.
  Un amico. Un terapeuta. Il tuo gatto.
  Non un tool LARP alle 2 di notte.

[dim italic]Questo tool non traccia persone reali. Non lo farebbe neanche se potesse.[/dim italic]""",
        border_style="bold red"
    ))


def tool_12_mia_madre_intelligence():
    """
    Tool 12: Mia Madre Intelligence Module
    Il modulo più classificato. Le madri sanno già tutto.
    Questo tool non sa nulla. Contraddizione accettata.
    """
    print_section_header("👩  MIA MADRE INTELLIGENCE MODULE — Classificato OMEGA SUPREMO")

    console.print("[bold red]⚠  LIVELLO DI ACCESSO RICHIESTO: FIGLIO/FIGLIA[/bold red]")
    console.print("[bold yellow]    Autenticazione in corso...[/bold yellow]\n")

    larp_sleep(1.5)
    console.print("[bold green]✓ Autenticazione completata: sei autorizzato/a (stai usando il PC di casa)[/bold green]\n")

    nome = get_input_target("nome del soggetto da analizzare (scrivi 'mia madre' per il pieno potere)")

    console.print(f"\n[bold green]> Accesso OMEGA al modulo per: [red]{nome}[/red][/bold green]")
    console.print("[dim]> Attivazione rete di intelligence informale...[/dim]\n")

    progress_bar_inutile("Consultazione vicine di casa...", steps=15, delay=0.2)
    progress_bar_inutile("Analisi conversazioni a tavola degli ultimi 30 anni...", steps=20, delay=0.15)
    progress_bar_inutile("Decodifica dei 'non mi dire niente' con tono specifico...", steps=12, delay=0.25)
    progress_bar_inutile("Accesso al database 'lo so già tutto'...", steps=10, delay=0.3)

    console.print(Panel(
        f"""[bold red]👩 RAPPORTO INTELLIGENCE MATERNA — TOP SECRET[/bold red]

[bold yellow]SOGGETTO:[/bold yellow] [white]{nome}[/white]
[bold yellow]FONTE:[/bold yellow] [white]Rete informale, istinto materno, telefonata domenicale[/white]

[bold cyan]DOSSIER (ESTRATTO DECLASSIFICATO):[/bold cyan]

  Stato Fisico:    [yellow]"Mangi abbastanza?" → Probabilmente no secondo lei[/yellow]
  Stato Emotivo:   [yellow]"Hai una faccia strana" → Fonte affidabile al 100%[/yellow]
  Attività:        [white]{random.choice(["Non chiama abbastanza", "Non viene a trovare", "Torna sempre tardi", "Lavora troppo o troppo poco"])}[/white]
  Relazioni:       [red]{random.choice(["'Quando ti sposi?'", "'Quella/o non mi convince'", "'Il/La vecchio/a era meglio'", "'I figli dei tuoi cugini...'"])}[/red]
  Salute:          [magenta]{random.choice(["'Mettiti una maglia'", "'Esci che prendi freddo'", "'Hai controllato la pressione?'"])}[/magenta]

[bold cyan]ANALISI GEOPOLITICA FAMILIARE:[/bold cyan]
  Alleanza Nonni:       [green]FORTE[/green] (asse strategico consolidato)
  Zii/Cugini:           [yellow]NEUTRALE[/yellow] (variano per contesto)
  Papà:                 [blue]ALLEATO TATTICO[/blue] (ma "chiedi a tua madre")

[bold cyan]INFORMAZIONI RISERVATE:[/bold cyan]
  Sa già dove sei stato/a sabato scorso.
  Sa già con chi.
  Sa già cosa hai mangiato.
  Non dirà come lo sa.

[bold yellow]━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━[/bold yellow]

[bold red]CONCLUSIONE INTELLIGENCE:[/bold red]
  Il sistema di raccolta informazioni materno supera
  qualsiasi tool OSINT esistente.

  Precisione: [green]99.7%[/green]
  Copertura:  [green]360°[/green]
  Aggiornamento: [green]Tempo reale (telefonata)[/green]
  Costo operativo: [green]Pranzo della domenica + chiamata settimanale[/green]

[dim italic]LARP TOOLS non è responsabile di eventuali conversazioni\nimbarazzanti scaturite dalla lettura di questo report.[/dim italic]""",
        border_style="bold magenta"
    ))

    larp_sleep(0.5)
    console.print("\n[bold yellow]📞 AZIONE CONSIGLIATA: Chiama tua madre.[/bold yellow]")
    console.print("[dim italic]   Davvero. Questo è l'unico consiglio utile di tutto il tool.[/dim italic]\n")


# ==============================================================================
# COMANDI SEGRETI — per chi legge il README fino in fondo (o il codice)
# ==============================================================================

def secret_larp_mode():
    """--larp-mode: Attiva la modalità massima LARP. Il tool è già tutto LARP. Quindi... questo."""
    console.clear()
    dramatic_print(Fore.RED + """
╔══════════════════════════════════════════════════╗
║         ⚔️  LARP MODE ATTIVATO  ⚔️               ║
║                                                  ║
║   Congratulazioni. Hai trovato la modalità      ║
║   speciale che non cambia assolutamente         ║
║   nulla di come funziona il tool.               ║
║                                                  ║
║   LARP MODE significa che:                      ║
║   → Tutto è ancora più finto                   ║
║   → Le progress bar sono 20% più lente         ║
║   → I risultati sono identici                  ║
║   → Hai perso 3 secondi a leggerlo             ║
║                                                  ║
║          ⚔️  ONORE AL LARP  ⚔️                    ║
╚══════════════════════════════════════════════════╝
""" + Style.RESET_ALL, delay=0.01)
    larp_sleep(2)


def secret_touch_grass():
    """--touch-grass: Messaggio per chi ha passato troppe ore sul PC."""
    console.clear()
    rprint(Panel(
        """[bold green]🌿  TOUCH GRASS MODULE — Attivato  🌿[/bold green]

[white]LARP TOOLS ha rilevato che stai usando questo tool.[/white]

[bold yellow]Analisi comportamentale:[/bold yellow]
  • Ore passate su tool OSINT finti: [red]troppe[/red]
  • Ultima volta all'aperto: [red]non classificabile[/red]
  • Vitamina D livelli: [red]allarmanti[/red]
  • Ratio skill sociali / skill LARP: [red]preoccupante[/red]

[bold cyan]RACCOMANDAZIONI SISTEMA:[/bold cyan]

  1. Chiudi questo terminale
  2. Alzati dalla sedia
  3. Apri la finestra (o la porta)
  4. Esci di casa
  5. Tocca dell'erba vera
  6. Respira aria esterna
  7. Parla con un essere umano fisico

[bold green]Tornerai un hacker migliore.[/bold green]
[dim]O almeno con più Vitamina D.[/dim]

[bold white]Il codice starà ancora qui.[/bold white]
[dim italic]Sempre. Non va da nessuna parte. Come te, ultimamente.[/dim italic]""",
        border_style="bold green",
        title="🌿 SISTEMA DI BENESSERE LARP 🌿"
    ))
    sys.exit(0)


def secret_cry():
    """--cry: Per i momenti difficili. Non giudichiamo."""
    console.clear()
    rprint(Panel(
        """[bold cyan]💙  LARP TOOLS EMOTIONAL SUPPORT MODULE  💙[/bold cyan]

[white]Ehi.[/white]

[white]Non sappiamo perché hai digitato --cry.[/white]
[white]Non chiediamo.[/white]

[white]Ma se stai passando un momento difficile:[/white]

[bold yellow]  • Va bene non stare bene[/bold yellow]
[bold yellow]  • Va bene chiedere aiuto[/bold yellow]
[bold yellow]  • Le cose difficili passano[/bold yellow]

[white]Se hai bisogno di parlare con qualcuno:[/white]

[bold green]  Telefono Amico: 02 2327 2327[/bold green]
[bold green]  Telefono Azzurro: 19696[/bold green]
[bold green]  Linea di Ascolto: 800 274 274[/bold green]

[dim]Questo è l'unico momento in cui LARP TOOLS smette di scherzare.[/dim]

[bold white]Prenditi cura di te. ✊[/bold white]""",
        border_style="bold cyan",
        title="💙 PAUSA SERIA 💙"
    ))
    sys.exit(0)


# ==============================================================================
# CREDITI — la parte che nessuno legge ma che scriviamo lo stesso
# ==============================================================================

def print_credits():
    console.print(Panel(
        """[bold red]⚔️  LARP TOOLS v69.420 — CREDITI  ⚔️[/bold red]

[bold cyan]Sviluppato da:[/bold cyan] [white]Team LARP Italia (2 persone e un gatto)[/white]

[bold cyan]Ispirazioni:[/bold cyan]
  → Tutti i tool OSINT seri che non capivamo
  → Anni di meme della community italiana
  → Quella volta che qualcuno ha usato Maltego al bar
  → Le notifiche di "hacker" su LinkedIn

[bold cyan]Tecnologie:[/bold cyan]
  → Python (linguaggio serio usato non seriamente)
  → colorama (per i colori)
  → rich (per far sembrare tutto professionale)
  → Nessuna API reale (punto di orgoglio)

[bold cyan]Versioni precedenti:[/bold cyan]
  v1.0    → Esisteva solo il banner ASCII
  v42.0   → Aggiunto menu (ancora non funzionava niente)
  v69.420 → Release corrente — PEAK LARP

[bold yellow]DISCLAIMER FINALE:[/bold yellow]
  [white]È per LARP.[/white]
  [white]Non funziona.[/white]
  [white]Se lo usi sul serio sei più LARP di noi.[/white]
  [dim italic]E lo diciamo con affetto.[/dim italic]

[bold red]⚔️  ONORE AL LARP  ⚔️[/bold red]""",
        border_style="bold yellow",
        title="CREDITI"
    ))


# ==============================================================================
# MAIN — dove tutto si tiene insieme male ma con stile
# ==============================================================================

def main():
    """
    Funzione principale. Gestisce tutto.
    'Tutto' = menu e niente di reale.
    """

    # Parsing argomenti segreti
    parser = argparse.ArgumentParser(
        description="LARP TOOLS — Tool OSINT 100% finti",
        add_help=True
    )
    parser.add_argument("--larp-mode", action="store_true",
                        help="Attiva la modalità LARP massima (non cambia nulla)")
    parser.add_argument("--touch-grass", action="store_true",
                        help="Messaggio importante per chi usa troppo questo tool")
    parser.add_argument("--cry", action="store_true",
                        help="Per i momenti difficili")

    args = parser.parse_args()

    # Gestione comandi segreti
    if args.touch_grass:
        secret_touch_grass()
    if args.cry:
        secret_cry()
    if args.larp_mode:
        secret_larp_mode()

    # Mappa dei tool
    tools = {
        "1":  tool_01_username_deep_larp,
        "01": tool_01_username_deep_larp,
        "2":  tool_02_email_tracer_medieval,
        "02": tool_02_email_tracer_medieval,
        "3":  tool_03_phone_reality_breaker,
        "03": tool_03_phone_reality_breaker,
        "4":  tool_04_ip_larp_trace,
        "04": tool_04_ip_larp_trace,
        "5":  tool_05_social_media_stalker_sim,
        "05": tool_05_social_media_stalker_sim,
        "6":  tool_06_facial_recognition_meme,
        "06": tool_06_facial_recognition_meme,
        "7":  tool_07_government_database_troll,
        "07": tool_07_government_database_troll,
        "8":  tool_08_dark_web_scraper_finto,
        "08": tool_08_dark_web_scraper_finto,
        "9":  tool_09_bitcoin_wallet_larp_tracker,
        "09": tool_09_bitcoin_wallet_larp_tracker,
        "10": tool_10_password_cracker_larp,
        "11": tool_11_ex_tracker_osint,
        "12": tool_12_mia_madre_intelligence,
        "?":  print_credits,
    }

    # Loop principale
    while True:
        print_banner()
        print_menu()

        scelta = console.input("[bold yellow]⚔️  Scegli il tuo destino (1-12, 0 per uscire): [/bold yellow]").strip()

        if scelta == "0":
            console.print("\n[bold red]> Disconnessione dal LARP in corso...[/bold red]")
            larp_sleep(1)
            console.print("[bold yellow]> Grazie per aver usato LARP TOOLS.[/bold yellow]")
            console.print("[bold cyan]> Ricorda: È per LARP. Non funziona. Arrivederci.[/bold cyan]\n")
            sys.exit(0)

        if scelta in tools:
            print_separator()
            try:
                tools[scelta]()
            except KeyboardInterrupt:
                console.print("\n\n[bold red]> Operazione interrotta. Il target ha abilitato il LARP Shield™.[/bold red]")
            print_separator()
        else:
            console.print(f"\n[bold red]❌ Scelta '{scelta}' non valida. Skill issue.[/bold red]")
            larp_sleep(1)
            continue

        # Chiedi se continuare
        console.print()
        riprova = console.input("[bold cyan]> Tornare al menu? (s/n): [/bold cyan]").strip().lower()
        if riprova not in ("s", "si", "sì", "y", "yes", ""):
            console.print("\n[bold yellow]> Uscita dal LARP. La realtà ti attende.[/bold yellow]\n")
            sys.exit(0)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        console.print("\n\n[bold red]> Interruzione forzata. Il LARP è stato sospeso.[/bold red]")
        console.print("[bold yellow]> Arrivederci, operatore.[/bold yellow]\n")
        sys.exit(0)
