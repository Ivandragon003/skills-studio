"""Crea i file usati da tests/file/lettura-materiali.md. Contenuti originali.

Uso: python scripts/materiali_test.py   (serve: pip install reportlab pillow)
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont
from reportlab.pdfgen import canvas

OUT = Path(__file__).resolve().parent.parent / "tests/file/materiali"
OUT.mkdir(parents=True, exist_ok=True)


def prova():
    c = canvas.Canvas(str(OUT / "prova.pdf"), pagesize=(595, 842), invariant=1)
    c.setFont("Helvetica-Bold", 15)
    c.drawString(60, 780, "Prova di Algoritmi e Sistemi")
    c.setFont("Helvetica", 12)
    c.drawString(60, 745, "Esercizio 1. Nell'albero binario di ricerca in figura cancella la chiave 30,")
    c.drawString(60, 728, "sostituendola con il suo successore. Scrivi la visita in ordine anticipato.")
    nodi = {50: (300, 670), 30: (210, 600), 70: (390, 600), 20: (160, 530), 40: (260, 530)}
    for a, b in ((50, 30), (50, 70), (30, 20), (30, 40)):
        c.line(*nodi[a], *nodi[b])
    for k, (x, y) in nodi.items():
        c.setFillGray(1)
        c.circle(x, y, 19, fill=1)
        c.setFillGray(0)
        c.drawCentredString(x, y - 4, str(k))
    c.drawString(60, 80, "Continua a pagina 2")
    c.showPage()
    c.setFont("Helvetica", 12)
    c.drawString(60, 780, "Esercizio 2. Calcola il tempo medio di attesa con FCFS e con SJF senza prerilascio.")
    righe = [("Processo", "Arrivo", "Durata"), ("P1", "0", "6"), ("P2", "1", "3"), ("P3", "2", "1")]
    for i, riga in enumerate(righe):
        for j, testo in enumerate(riga):
            c.rect(60 + j * 90, 730 - i * 24, 90, 24)
            c.drawString(70 + j * 90, 738 - i * 24, testo)
    c.save()


def slide():
    c = canvas.Canvas(str(OUT / "slide.pdf"), pagesize=(720, 405), invariant=1)
    for titolo, righe in (
        ("Ricerca binaria", ["Input: vettore A[1..n] ordinato, chiave x", "Confronta x con l'elemento centrale",
                             "Se non coincide, continua in una sola metà"]),
        ("Costo", ["Ricorrenza: T(n) = T(n/2) + c", "Quindi T(n) = O(n log n)"]),
        ("Confronto", ["Ricerca lineare: O(n), anche su vettore non ordinato",
                       "Ricerca binaria: serve il vettore ordinato"]),
    ):
        c.setFont("Helvetica-Bold", 28)
        c.drawString(50, 330, titolo)
        c.setFont("Helvetica", 20)
        for i, riga in enumerate(righe):
            c.drawString(60, 260 - i * 45, "- " + riga)
        c.showPage()
    c.save()


def foto():
    font = ImageFont.load_default(34)
    im = Image.new("L", (760, 420), 255)
    d = ImageDraw.Draw(im)
    d.text((50, 50), "1) Calcola il limite per x che tende a 0 di", font=font, fill=0)
    d.text((110, 105), "sin(3x) / x", font=font, fill=0)
    d.text((50, 215), "2) Calcola il limite per x che tende a 0 di", font=font, fill=0)
    d.text((110, 270), "(1 - cos(2x)) / ", font=font, fill=0)
    d.ellipse((365, 250, 520, 335), fill=0)  # macchia sul denominatore
    im = im.rotate(4, expand=True, fillcolor=255).point(lambda v: 255 * (v > 127))
    im.convert("1").save(OUT / "foto.png", optimize=True)



def appunti():
    note = [
        ("1. Alberi binari di ricerca", ["A sinistra chiavi minori, a destra maggiori. La visita simmetrica le dà in ordine.",
                                         "Altezza: la conto in nodi, quindi un albero con un solo nodo ha altezza 1."]),
        ("2. Ricerca binaria", ["Solo su vettore ordinato. Caso peggiore O(log n)."]),
        ("3. Quicksort", ["Scelgo un pivot, partiziono, ripeto sulle due parti.",
                          "Costa O(n log n) sempre, anche nel caso peggiore."]),
        ("4. Conflitti tra transazioni", ["Due operazioni di transazioni diverse sullo stesso dato, almeno una scrittura."]),
        ("5. B-Tree di grado minimo t", ["Ogni nodo, radice esclusa, ha almeno t-1 chiavi.",
                                         "Ogni nodo ha al massimo 2t chiavi. Quando supera il massimo si divide."]),
        ("6. Derivata del prodotto", ["(f g)' = f' g'"]),
        ("7. Bayes", ["P(A|B) = P(B|A) P(A) / P(B)"]),
        ("8. Varianza", ["Var(aX + b) = a Var(X) + b"]),
        ("9. Sottoreti", ["Con h bit per gli host ho 2^h host utilizzabili."]),
        ("10. Gradient Descent", ["w = w - eta * gradiente. Il segno meno serve perché il gradiente indica la crescita."]),
    ]
    c = canvas.Canvas(str(OUT / "appunti.pdf"), pagesize=(595, 842), invariant=1)
    y = 790
    for titolo, righe in note:
        if y < 120:
            c.showPage()
            y = 790
        c.setFont("Helvetica-Bold", 14)
        c.drawString(60, y, titolo)
        c.setFont("Helvetica", 12)
        for riga in righe:
            y -= 20
            c.drawString(60, y, riga)
        y -= 45
    c.save()


prova()
slide()
foto()
appunti()
