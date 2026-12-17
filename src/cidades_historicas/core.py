"""Core of ARA 1386 Historic City Guide.

Turns a list of historic stops (local grid coordinates in metres) into a
walking route: chronological (oldest first, so the city tells its story in
order) or shortest-walk (nearest neighbour). Computes walking distance and
time, visiting time, total duration, timeline span, stops by type and by
century, and the longest leg. Pure standard library, offline.
"""
import math
from collections import Counter
from xml.sax.saxutils import escape

TYPES = {"square", "church", "museum", "fort", "street",
         "market", "bridge", "theatre", "house"}
WALK_M_PER_MIN = 75.0  # 4.5 km/h, a gentle sightseeing pace


def century_of(year):
    year = int(year)
    return (year - 1) // 100 + 1 if year > 0 else 1


def distance_m(a, b):
    return round(math.hypot(float(a["x_m"]) - float(b["x_m"]),
                            float(a["y_m"]) - float(b["y_m"])), 1)


def validate(stops):
    if not stops:
        raise ValueError("no stops")
    names = set()
    for s in stops:
        if not s.get("name"):
            raise ValueError("stop without name")
        if s["name"] in names:
            raise ValueError(f"duplicate stop: {s['name']}")
        names.add(s["name"])
        if s.get("type") not in TYPES:
            raise ValueError(f"unknown type: {s.get('type')}")
        year = int(s["year"])
        if not (1 <= year <= 2100):
            raise ValueError(f"bad year: {s['name']}")
        if float(s["visit_min"]) <= 0:
            raise ValueError(f"visit_min must be positive: {s['name']}")
        float(s["x_m"]); float(s["y_m"])  # raises if not numeric


def order_stops(stops, order="chrono", start=None):
    validate(stops)
    if order == "chrono":
        return sorted(stops, key=lambda s: (int(s["year"]), s["name"]))
    if order == "shortest":
        remaining = list(stops)
        if start:
            first = next((s for s in remaining if s["name"] == start), None)
            if first is None:
                raise ValueError(f"unknown start: {start}")
        else:
            first = min(remaining, key=lambda s: (int(s["year"]), s["name"]))
        route = [first]
        remaining.remove(first)
        while remaining:
            nxt = min(remaining,
                      key=lambda s: (distance_m(route[-1], s), s["name"]))
            route.append(nxt)
            remaining.remove(nxt)
        return route
    raise ValueError(f"unknown order: {order}")


def story_for(stop, lang="en"):
    """Story of a stop in the requested language, with honest fallbacks."""
    for key in (f"story_{lang}", "story", "story_en", "story_pt", "story_es"):
        if stop.get(key):
            return stop[key]
    return ""


def analyze(stops, order="chrono", city="", start=None):
    route_stops = order_stops(stops, order=order, start=start)
    route, cum_m, clock = [], 0.0, 0.0
    longest = {"from": "", "to": "", "m": 0.0}
    for i, s in enumerate(route_stops):
        leg = distance_m(route_stops[i - 1], s) if i else 0.0
        if i and leg > longest["m"]:
            longest = {"from": route_stops[i - 1]["name"],
                       "to": s["name"], "m": leg}
        cum_m = round(cum_m + leg, 1)
        arrival = round(clock + leg / WALK_M_PER_MIN, 1)
        clock = arrival + float(s["visit_min"])
        route.append({**s, "position": i + 1,
                      "century": century_of(s["year"]),
                      "leg_from_prev_m": leg,
                      "cumulative_m": cum_m,
                      "arrival_min": arrival})
    total_walk_m = cum_m
    total_walk_min = round(total_walk_m / WALK_M_PER_MIN, 1)
    total_visit = round(sum(float(s["visit_min"]) for s in stops), 1)
    total_min = round(total_visit + total_walk_min, 1)
    years = [int(s["year"]) for s in stops]
    return {
        "agent": "ara1386", "date": "2026-12-17", "city": city,
        "order": order, "count": len(stops),
        "oldest_year": min(years), "newest_year": max(years),
        "span_years": max(years) - min(years),
        "total_walk_m": total_walk_m, "total_walk_min": total_walk_min,
        "total_visit_min": total_visit, "total_min": total_min,
        "fit": ("half_day" if total_min <= 300
                else "full_day" if total_min <= 540 else "two_days"),
        "longest_leg": longest,
        "by_type": dict(sorted(Counter(s["type"] for s in stops).items())),
        "by_century": {str(k): v for k, v in sorted(
            Counter(century_of(s["year"]) for s in stops).items())},
        "route": route,
    }


def filter_stops(stops, type_=None, century=None):
    validate(stops)
    return [s for s in order_stops(stops, "chrono")
            if (not type_ or s["type"] == type_)
            and (not century or century_of(s["year"]) == int(century))]


def demo_city():
    return "Vila do Calçamento"


def demo_stops():
    """Fictional historic town; coordinates are a local metre grid."""
    return [
        {"name": "Forte do Morro", "type": "fort", "year": 1698,
         "x_m": -220, "y_m": -140, "visit_min": 50,
         "story_en": "The hill fort watched the river crossing; every later street in town still bends toward its gate.",
         "story_pt": "O forte do morro vigiava a travessia do rio; toda rua posterior da vila ainda se curva para o seu portão.",
         "story_es": "El fuerte del cerro vigilaba el cruce del río; cada calle posterior del pueblo aún se curva hacia su puerta."},
        {"name": "Largo da Matriz", "type": "square", "year": 1712,
         "x_m": 0, "y_m": 0, "visit_min": 25,
         "story_en": "The main square was laid out in stone so market carts could turn without sinking in the rainy season.",
         "story_pt": "O largo principal foi calçado em pedra para as carroças do mercado girarem sem atolar na estação das chuvas.",
         "story_es": "La plaza principal se empedró para que los carros del mercado giraran sin atascarse en la época de lluvias."},
        {"name": "Igreja de Pedra", "type": "church", "year": 1738,
         "x_m": 180, "y_m": 60, "visit_min": 35,
         "story_en": "Quarrymen signed the church blocks with small chisel marks; forty different marks survive on the south wall.",
         "story_pt": "Os canteiros assinaram os blocos da igreja com pequenas marcas de cinzel; quarenta marcas diferentes sobrevivem na parede sul.",
         "story_es": "Los canteros firmaron los bloques de la iglesia con pequeñas marcas de cincel; cuarenta marcas distintas sobreviven en el muro sur."},
        {"name": "Casa do Ouvidor", "type": "museum", "year": 1756,
         "x_m": 320, "y_m": 140, "visit_min": 40,
         "story_en": "The magistrate's house is now the town museum; its ledger room still smells of ink, wax and dust.",
         "story_pt": "A casa do ouvidor hoje é o museu da vila; sua sala de livros ainda cheira a tinta, cera e poeira.",
         "story_es": "La casa del magistrado hoy es el museo del pueblo; su sala de libros aún huele a tinta, cera y polvo."},
        {"name": "Rua das Pedras", "type": "street", "year": 1769,
         "x_m": 470, "y_m": 110, "visit_min": 20,
         "story_en": "Each household paved the stretch in front of its door, so the cobbles change pattern house by house.",
         "story_pt": "Cada família calçou o trecho diante da sua porta, por isso o padrão das pedras muda de casa em casa.",
         "story_es": "Cada familia empedró el tramo frente a su puerta, por eso el patrón de las piedras cambia de casa en casa."},
        {"name": "Mercado Velho", "type": "market", "year": 1804,
         "x_m": 610, "y_m": 210, "visit_min": 30,
         "story_en": "The old market roof was raised on ship timbers, and stallholders still argue over the oldest corner pitch.",
         "story_pt": "O telhado do mercado velho foi erguido com madeiras de navio, e os feirantes ainda disputam o ponto de esquina mais antigo.",
         "story_es": "El techo del mercado viejo se levantó con maderas de barco, y los vendedores aún disputan el puesto de esquina más antiguo."},
        {"name": "Ponte do Arco", "type": "bridge", "year": 1831,
         "x_m": 760, "y_m": 300, "visit_min": 15,
         "story_en": "The single-arch bridge replaced a ferry; its keystone carries the mason's initials and the flood line of 1859.",
         "story_pt": "A ponte de um só arco substituiu uma balsa; sua pedra de fecho traz as iniciais do pedreiro e a marca da cheia de 1859.",
         "story_es": "El puente de un solo arco sustituyó a una balsa; su piedra clave lleva las iniciales del albañil y la marca de la crecida de 1859."},
        {"name": "Teatro da Vila", "type": "theatre", "year": 1897,
         "x_m": 900, "y_m": 260, "visit_min": 45,
         "story_en": "The little theatre opened with a travelling opera company; the painted curtain still shows the town as it looked then.",
         "story_pt": "O teatrinho abriu com uma companhia de ópera itinerante; a cortina pintada ainda mostra a vila como era na época.",
         "story_es": "El teatrito abrió con una compañía de ópera itinerante; el telón pintado aún muestra el pueblo como era entonces."},
    ]


def chart_svg(stops):
    """Deterministic timeline: one bar per stop, oldest to newest."""
    s = analyze(stops, order="chrono", city=demo_city())
    route = s["route"]
    max_visit = max(float(p["visit_min"]) for p in route) or 1
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 460" '
           'role="img" aria-label="Historic stops timeline">',
           '<rect width="880" height="460" fill="#1a1206"/>',
           '<text x="40" y="46" font-family="monospace" font-size="24" '
           'font-weight="700" fill="#fdf3e0">ARA 1386 — Walking timeline '
           '(oldest to newest)</text>',
           '<line x1="60" y1="390" x2="840" y2="390" stroke="#b45309" '
           'stroke-width="3"/>']
    slot = 780 / len(route)
    for i, p in enumerate(route):
        h = float(p["visit_min"]) / max_visit * 250
        x = 60 + i * slot + slot * 0.22
        w = slot * 0.56
        out.append(f'<rect x="{x:.1f}" y="{390 - h:.1f}" width="{w:.1f}" '
                   f'height="{h:.1f}" rx="8" fill="#d97706"/>')
        out.append(f'<circle cx="{x + w / 2:.1f}" cy="{390 - h - 18:.1f}" '
                   f'r="11" fill="#f59e0b" stroke="#fdf3e0" stroke-width="2"/>')
        out.append(f'<text x="{x + w / 2:.1f}" y="{390 - h - 13:.1f}" '
                   f'text-anchor="middle" font-family="monospace" '
                   f'font-size="12" font-weight="700" fill="#1a1206">'
                   f'{i + 1}</text>')
        out.append(f'<text x="{x + w / 2:.1f}" y="416" text-anchor="middle" '
                   f'font-family="monospace" font-size="13" fill="#fde68a">'
                   f'{int(p["year"])}</text>')
        out.append(f'<text x="{x + w / 2:.1f}" y="438" text-anchor="middle" '
                   f'font-family="monospace" font-size="11" fill="#e7c07a">'
                   f'{escape(p["name"][:16])}</text>')
    out.append(f'<text x="40" y="86" font-family="monospace" font-size="15" '
               f'fill="#e7c07a">{s["count"]} stops · {s["span_years"]} years '
               f'· {s["total_walk_m"]:.0f} m on foot · '
               f'{s["total_min"]:.0f} min total</text>')
    out.append("</svg>")
    return "\n".join(out) + "\n"
