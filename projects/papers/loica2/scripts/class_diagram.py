#!/usr/bin/env python3
"""Generate the editable, Figma-importable LOICA 2 UML class diagram."""

from pathlib import Path
from xml.etree.ElementTree import Element, SubElement, ElementTree


WIDTH, HEIGHT = 1600, 1080
INK = "#172033"
MUTED = "#536078"
PURPLE = "#6D4C8D"
PURPLE_PALE = "#F7F3FA"
TEAL = "#087B78"
TEAL_PALE = "#EFF9F8"
GRID = "#D6DBE5"
WHITE = "#FFFFFF"


def attr(element, **values):
    element.attrib.update({key.replace("_", "-"): str(value) for key, value in values.items()})
    return element


svg = Element("svg", xmlns="http://www.w3.org/2000/svg", width=str(WIDTH), height=str(HEIGHT),
              viewBox=f"0 0 {WIDTH} {HEIGHT}")
SubElement(svg, "rect", x="0", y="0", width=str(WIDTH), height=str(HEIGHT), fill=WHITE)

defs = SubElement(svg, "defs")
marker = SubElement(defs, "marker", id="dependency-arrow", viewBox="0 0 10 10", refX="9", refY="5",
                    markerWidth="8", markerHeight="8", orient="auto-start-reverse")
SubElement(marker, "path", d="M 0 0 L 10 5 L 0 10", fill=WHITE, stroke=INK, stroke_width="1.4")


def text(x, y, content, *, size=18, weight=400, fill=INK, anchor="start", family="Inter, Arial, sans-serif",
         italic=False, group=svg):
    node = SubElement(group, "text", x=str(x), y=str(y), fill=fill, font_family=family,
                      font_size=str(size), font_weight=str(weight), text_anchor=anchor)
    if italic:
        node.set("font-style", "italic")
    node.text = content
    return node


def multiline(x, y, lines, *, size=15, leading=21, fill=INK, weight=400, group=svg):
    node = SubElement(group, "text", x=str(x), y=str(y), fill=fill,
                      font_family="Inter, Arial, sans-serif", font_size=str(size), font_weight=str(weight))
    for index, line_text in enumerate(lines):
        span = SubElement(node, "tspan", x=str(x), dy="0" if index == 0 else str(leading))
        span.text = line_text
    return node


def package(x, y, w, h, title, index, biological=True):
    color = PURPLE if biological else TEAL
    pale = PURPLE_PALE if biological else TEAL_PALE
    group = SubElement(svg, "g", id=f"level-{index}-{title.lower().replace(' ', '-')}")
    SubElement(group, "rect", x=str(x), y=str(y), width=str(w), height=str(h), rx="12",
               fill=pale, stroke=color, stroke_width="1.5", stroke_dasharray="8 7", opacity="0.94")
    SubElement(group, "rect", x=str(x + 16), y=str(y - 15), width="250", height="31", rx="5",
               fill=WHITE, stroke=color, stroke_width="1.5")
    text(x + 30, y + 7, f"{index}  {title}", size=17, weight=700, fill=color, group=group)
    return group


def class_box(node_id, x, y, w, title, attributes, operations=(), *, experimental=False, stereotype=None):
    color = TEAL if experimental else PURPLE
    header = TEAL_PALE if experimental else PURPLE_PALE
    header_h = 43 if stereotype is None else 58
    attr_h = max(55, 27 + 21 * len(attributes))
    op_h = 0 if not operations else 27 + 21 * len(operations)
    h = header_h + attr_h + op_h
    group = SubElement(svg, "g", id=node_id, **{"data-uml-type": "class"})
    SubElement(group, "rect", x=str(x), y=str(y), width=str(w), height=str(h), rx="4",
               fill=WHITE, stroke=color, stroke_width="2.3")
    SubElement(group, "rect", x=str(x), y=str(y), width=str(w), height=str(header_h), rx="4",
               fill=header, stroke="none")
    if stereotype:
        text(x + w / 2, y + 20, f"«{stereotype}»", size=12, fill=MUTED, anchor="middle", group=group)
        text(x + w / 2, y + 43, title, size=18, weight=700, fill=color, anchor="middle", group=group)
    else:
        text(x + w / 2, y + 28, title, size=18, weight=700, fill=color, anchor="middle", group=group)
    SubElement(group, "line", x1=str(x), y1=str(y + header_h), x2=str(x + w), y2=str(y + header_h),
               stroke=color, stroke_width="1.4")
    multiline(x + 12, y + header_h + 23, attributes, size=14, leading=20, group=group)
    if operations:
        divider_y = y + header_h + attr_h
        SubElement(group, "line", x1=str(x), y1=str(divider_y), x2=str(x + w), y2=str(divider_y),
                   stroke=color, stroke_width="1.2")
        multiline(x + 12, divider_y + 23, operations, size=14, leading=20, group=group)
    return {"id": node_id, "x": x, "y": y, "w": w, "h": h,
            "left": (x, y + h / 2), "right": (x + w, y + h / 2),
            "top": (x + w / 2, y), "bottom": (x + w / 2, y + h)}


def path(points, *, dashed=False, arrow=False, color=INK, width=2.0, group=svg):
    d = "M " + " L ".join(f"{x} {y}" for x, y in points)
    node = SubElement(group, "path", d=d, fill="none", stroke=color, stroke_width=str(width),
                      stroke_linejoin="round", stroke_linecap="round")
    if dashed:
        node.set("stroke-dasharray", "8 6")
    if arrow:
        node.set("marker-end", "url(#dependency-arrow)")
    return node


def diamond(x, y, direction, *, group=svg):
    if direction == "down":
        points = [(x, y), (x - 7, y + 10), (x, y + 20), (x + 7, y + 10)]
    elif direction == "left":
        points = [(x, y), (x - 10, y - 7), (x - 20, y), (x - 10, y + 7)]
    else:
        raise ValueError(direction)
    SubElement(group, "polygon", points=" ".join(f"{a},{b}" for a, b in points), fill=INK, stroke=INK)


def vertical_composition(owner, child, multiplicity, *, owner_offset=0, child_offset=0):
    group = SubElement(svg, "g", id=f"composition-{owner['id']}-{child['id']}")
    x1, y1 = owner["bottom"][0] + owner_offset, owner["bottom"][1]
    x2, y2 = child["top"][0] + child_offset, child["top"][1]
    diamond(x1, y1, "down", group=group)
    path([(x1, y1 + 20), (x1, (y1 + y2) / 2), (x2, (y1 + y2) / 2), (x2, y2)], group=group)
    text(x2 + 9, y2 - 8, multiplicity, size=13, weight=600, group=group)


def horizontal_composition(owner, child, multiplicity, *, via=None, label_y_offset=-10):
    group = SubElement(svg, "g", id=f"composition-{owner['id']}-{child['id']}")
    x1, y1 = owner["left"]
    x2, y2 = child["right"]
    diamond(x1, y1, "left", group=group)
    points = [(x1 - 20, y1)]
    if via is not None:
        points.extend([(via, y1), (via, y2)])
    points.append((x2, y2))
    path(points, group=group)
    text(x2 + 10, y2 + label_y_offset, multiplicity, size=13, weight=600, group=group)


def side_routed_composition(owner, child, multiplicity, *, owner_offset, lane):
    """Route a composition beside stacked classes instead of through them."""
    group = SubElement(svg, "g", id=f"composition-{owner['id']}-{child['id']}")
    x1, y1 = owner["bottom"][0] + owner_offset, owner["bottom"][1]
    x2, y2 = child["right"]
    diamond(x1, y1, "down", group=group)
    path([(x1, y1 + 20), (x1, y1 + 40), (lane, y1 + 40), (lane, y2), (x2, y2)], group=group)
    text(x2 + 8, y2 - 9, multiplicity, size=13, weight=600, group=group)


# Header and UML legend.
text(36, 48, "LOICA 2 — UML class diagram", size=28, weight=750)
text(36, 78, "Principal authoring and execution objects; implementation-accurate ownership and multiplicity", size=16, fill=MUTED)
legend = SubElement(svg, "g", id="legend")
SubElement(legend, "polygon", points="1000,48 1010,40 1020,48 1010,56", fill=INK)
SubElement(legend, "line", x1="1020", y1="48", x2="1080", y2="48", stroke=INK, stroke_width="2")
text(1090, 53, "composition", size=14, fill=MUTED, group=legend)
path([(1215, 48), (1275, 48)], dashed=True, arrow=True, width=1.7, group=legend)
text(1287, 53, "dependency", size=14, fill=MUTED, group=legend)
text(1550, 53, "1 / 0..*", size=14, fill=MUTED, anchor="end", group=legend)

# Four conceptual levels remain visible, while relationships use standard UML notation.
package(28, 120, 510, 920, "Cellular definition", "01", biological=True)
package(558, 120, 330, 920, "Community context", "02", biological=True)
package(908, 120, 310, 920, "Experimental condition", "03", biological=False)
package(1238, 120, 334, 920, "Experimental program", "04", biological=False)

# Cellular definition.
strain = class_box("class-strain", 170, 165, 230, "Strain",
                   ["− id: str", "− genome: Mapping", "    {metadata}", "− permeability: Mapping", "− removal_rate: float"],
                   ["+ port(component_id): Port"], stereotype="entity")
network = class_box("class-genetic-network", 52, 420, 220, "GeneticNetwork",
                    ["− id: str", "− components:", "    MolecularComponent[*]"], stereotype="container")
chassis = class_box("class-chassis", 302, 420, 210, "Chassis",
                    ["− name: str", "− cell_volume: L", "− mass_per_cell: g/cell"], stereotype="value object")
component = class_box("class-molecular-component", 52, 665, 220, "MolecularComponent",
                      ["− id: str", "− count: amount", "− compartment: str", "− functions: Function[*]"],
                      stereotype="abstract")
metabolism = class_box("class-metabolism", 302, 665, 210, "Metabolism",
                       ["− growth: GrowthLaw", "− expression_capacity: float"], stereotype="value object")
function = class_box("class-function", 52, 860, 220, "Function",
                     ["− model: Model", "− parameters: Mapping", "− inputs / outputs: Port[*]"],
                     stereotype="behavior")

# Community context.
environment = class_box("class-environment", 608, 165, 230, "Environment",
                        ["− id: str", "− volume: L", "− flow: L/s", "− feeds / sinks / clamps: Mapping"],
                        stereotype="entity")
genomic = class_box("class-genomic-network", 608, 430, 230, "GenomicNetwork",
                    ["− id: str", "− components: Strain[*]"], stereotype="container")
medium = class_box("class-medium", 608, 655, 230, "Medium",
                   ["− name: str", "− initial: Mapping"], stereotype="value object")
external = class_box("class-extracellular-pools", 608, 855, 230, "Extracellular pools",
                     ["− components:", "    MolecularComponent[*]", "− compartment: extracellular"],
                     stereotype="container")

# Experimental condition.
sample = class_box("class-sample", 948, 165, 230, "Sample",
                   ["− id: str", "− environment: Environment", "− conditions: Conditions", "− interventions: Intervention[*]"],
                   ["+ from_strain(...): Sample"], experimental=True, stereotype="entity")
conditions = class_box("class-conditions", 948, 475, 230, "Conditions",
                       ["− populations: Mapping", "− biomass: Mapping", "− intracellular: Mapping", "− extracellular: Mapping", "− parameters: Mapping"],
                       experimental=True, stereotype="value object")
intervention = class_box("class-intervention", 948, 790, 230, "Intervention",
                         ["− time: s", "− target: MolecularComponent", "− value: amount", "− strain: Strain?", "− mode: str"],
                         experimental=True, stereotype="value object")

# Experimental program.
assay = class_box("class-assay", 1285, 165, 240, "Assay",
                  ["− id: str", "− samples: Sample[*]", "− observations: identifier[*]", "− measurements: table", "− last_run: RunResult?"],
                  ["+ run(): Measurements"], experimental=True, stereotype="controller")
simulation = class_box("class-simulation", 1280, 510, 250, "Simulation",
                       ["− times: s[*]", "− backend / method: str", "− replicates / seed: int", "− rtol / atol / max_step: float"],
                       experimental=True, stereotype="configuration")
run = class_box("class-run-result", 1280, 805, 250, "RunResult",
                ["− measurements: tidy table", "− diagnostics: Mapping", "− provenance: Mapping"],
                ["+ save(path): None"], experimental=True, stereotype="result")

# UML composition inside each level.
vertical_composition(strain, network, "1", owner_offset=-55)
vertical_composition(strain, chassis, "1", owner_offset=55)
vertical_composition(network, component, "0..*")
vertical_composition(chassis, metabolism, "1")
vertical_composition(component, function, "0..*")

vertical_composition(environment, genomic, "1", owner_offset=-60)
side_routed_composition(environment, medium, "1", owner_offset=0, lane=857)
side_routed_composition(environment, external, "0..*", owner_offset=60, lane=875)

vertical_composition(sample, conditions, "1", owner_offset=-45)
side_routed_composition(sample, intervention, "0..*", owner_offset=45, lane=1202)

vertical_composition(assay, simulation, "1", owner_offset=-45)

# Cross-level ownership: owner is always at the filled-diamond end.
horizontal_composition(genomic, strain, "0..*", via=550)
horizontal_composition(sample, environment, "1", via=898)
horizontal_composition(assay, sample, "0..*", via=1228)

# Assay produces a run result: UML dependency, not ownership.
dependency = SubElement(svg, "g", id="dependency-assay-run-result")
path([(1525, assay["y"] + assay["h"] / 2), (1550, assay["y"] + assay["h"] / 2),
      (1550, run["y"] + run["h"] / 2), (1530, run["y"] + run["h"] / 2)],
     dashed=True, arrow=True, width=1.7, group=dependency)
text(1542, 635, "«produces»", size=13, fill=MUTED, anchor="end", italic=True, group=dependency)
dependency[-1].set("x", "1554")
dependency[-1].set("y", "700")
dependency[-1].set("text-anchor", "middle")
dependency[-1].set("transform", "rotate(-90 1554 700)")

# Footer provenance, kept inside the artwork so Figma and paper exports remain self-describing.
SubElement(svg, "line", x1="36", y1="1048", x2="1564", y2="1048", stroke=GRID, stroke_width="1")
text(36, 1068, "Scope: principal public authoring/execution classes; utility, serialization, standards adapters, and compiler internals omitted.",
     size=12, fill=MUTED)
text(1564, 1068, "Editable SVG • UML 2 composition notation", size=12, fill=MUTED, anchor="end")


output = Path(__file__).resolve().parents[1] / "figures" / "loica2-class-diagram.svg"
output.parent.mkdir(parents=True, exist_ok=True)

# Connectors belong behind class cards so routed segments never obscure labels.
relations = [
    child for child in list(svg)
    if (child.get("id") or "").startswith(("composition-", "dependency-"))
]
for relation in relations:
    svg.remove(relation)
first_class = next(i for i, child in enumerate(list(svg)) if (child.get("id") or "").startswith("class-"))
for relation in relations:
    svg.insert(first_class, relation)
    first_class += 1

# ElementTree accepts underscores in Python keyword arguments, but SVG/Figma
# require CSS-style hyphenated attribute names.
for element in svg.iter():
    for key in list(element.attrib):
        if "_" in key:
            element.set(key.replace("_", "-"), element.attrib.pop(key))

ElementTree(svg).write(output, encoding="utf-8", xml_declaration=True)
print(output)
