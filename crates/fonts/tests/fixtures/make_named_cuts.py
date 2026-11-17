"""Generate the CC0 static-cuts collection from the contributor-original one-glyph fixture."""
from pathlib import Path

from fontTools.ttLib import TTCollection, TTFont

directory = Path(__file__).parent
collection = TTCollection()
for style in ("Regular", "Bold", "Black"):
    font = TTFont(directory / "legacy-regular.ttf", recalcTimestamp=False)
    family = "DeckCraft Named Cuts"
    full = family + " " + style
    names = {1: family, 2: style, 3: full, 4: full, 6: "DeckCraftNamedCuts-" + style}
    for record in font["name"].names:
        record.string = names[record.nameID].encode(record.getEncoding())
    # All cuts keep the fixture's OS/2 weight 400, even the explicitly named Bold and Black.
    collection.fonts.append(font)
collection.save(directory / "named-cuts.ttc")
