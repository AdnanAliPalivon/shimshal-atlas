"""Captions, timing and credits for each lesson video (read by post.py to write research/lesson-video/meta/<ID>.json).
Captions: 3-4 short sentences, child reading level, true to the story and key_facts in research/lesson-video/lessons.json."""

CREDITS = {
    "dem": {"what": "Elevation model of the Shimshal region (3D terrain)", "creator": "Mapzen Terrain Tiles (AWS Open Data)",
            "license": "Public domain / open data (SRTM, GMTED2010, ETOPO1); see attribution",
            "license_url": "https://github.com/tilezen/joerd/blob/master/docs/attribution.md",
            "source_url": "https://registry.opendata.aws/terrain-tiles/",
            "attribution": "Mapzen Terrain Tiles (AWS Open Data) from SRTM (NASA), GMTED2010 (USGS) and ETOPO1 (NOAA)"},
    "s2": {"what": "Satellite imagery draped on the terrain", "creator": "EOX IT Services GmbH",
           "license": "CC BY 4.0", "license_url": "https://creativecommons.org/licenses/by/4.0/",
           "source_url": "https://s2maps.eu/",
           "attribution": "Sentinel-2 cloudless 2016 by EOX IT Services GmbH (Contains modified Copernicus Sentinel data 2016)"},
    "outlines": {"what": "Glacier outlines and river lines used to place the overlays", "creator": "Shimshal Atlas map layers",
                 "license": "See data/geojson sources", "license_url": "", "source_url": "data/geojson/map-layers.geojson",
                 "attribution": "Shimshal Atlas map layers (data/geojson/map-layers.geojson)"},
    "own": {"what": "3D animation (Blender render, made for the Shimshal Atlas)", "creator": "Shimshal Atlas",
            "license": "Made for this project", "license_url": "", "source_url": "app/video-src/blender/",
            "attribution": "Shimshal Atlas, rendered in Blender from app/video-src/blender/"},
}
TERRAIN = "Blender render of real Shimshal terrain (SRTM elevation, Sentinel-2 cloudless 2016 imagery) with stylised overlays"
DIAGRAM = "Blender 3D concept diagram (stylised cut-away block, not to scale)"

META = {
    "EDU-007": {
        "seconds": 14.0, "poster": 300,
        "steps": [
            {"t": 0.0, "text": "For years, Khurdopin Glacier creeps along slowly, and ice piles up high on it."},
            {"t": 4.5, "text": "Then it surges: the stored ice races downhill, 10 to 100 times faster than before."},
            {"t": 8.5, "text": "The front of the glacier pushes out across the valley and blocks the river."},
            {"t": 11.5, "text": "Khurdopin has surged like this in 1979, 1999 and 2017."},
        ],
        "credits": ["dem", "s2", "outlines", "own"], "made_with": TERRAIN,
        "notes": "Facts checked against topics.json key_facts (EDU-007): surge = quiet build-up then 10-100x faster flow and snout advance; Khurdopin surged 1979, 1999, 2017 and blocked the Virjerab River. Ice bulge height, wave and the extent of the advance are stylised; terrain and imagery are real (imagery shows 2016, before the surge).",
    },
}

META["EDU-004"] = {
    "seconds": 14.0, "tail": 30, "poster": 330,
    "steps": [
        {"t": 0.0, "text": "The Karakoram Fault is a giant crack where two huge blocks of rock meet."},
        {"t": 3.0, "text": "As India pushes north, the two sides slowly slide sideways past each other."},
        {"t": 7.0, "text": "Look across the crack: the far side has moved to your right, cutting the road and the river."},
        {"t": 10.6, "text": "Scientists disagree on how far it has slid: from about 20 to about 120 kilometres."},
    ],
    "credits": ["own"], "made_with": DIAGRAM,
    "notes": "Facts checked against topics.json key_facts (EDU-004): right-lateral (dextral) Karakoram Fault; max offset c. 120 km on the central fault, minimum 17-25 km; GPS shows convergence continues. Camera looks north, so the far (north) block moves right. Block, road and river are illustrative, not to scale.",
}

META["EDU-009"] = {
    "seconds": 14.0, "poster": 165,
    "steps": [
        {"t": 0.0, "text": "When Khurdopin surges, its ice can push across the valley and dam the river."},
        {"t": 2.8, "text": "The river water has nowhere to go, so a lake fills up behind the ice."},
        {"t": 6.6, "text": "Then the water lifts or tunnels through the ice dam, and the lake drains fast."},
        {"t": 9.4, "text": "A flood rushes down the valley. People once lit bonfires to warn families downstream."},
    ],
    "credits": ["dem", "s2", "outlines", "own"], "made_with": TERRAIN,
    "notes": "Facts checked against topics.json key_facts (EDU-009): Khurdopin's tongue has repeatedly blocked the Virjerab River, forming an ice-dammed lake; the 2017 lake drained 21 July - 5 August and the flood damaged the road and a bridge; bonfire early-warning system. Lake depth, flood width and bonfire glow are exaggerated to be visible; timing is compressed.",
}

CREDITS["s2globe"] = dict(CREDITS["s2"], what="Satellite image of the whole Earth wrapped on the globe")

META["EDU-001"] = {
    "seconds": 14.0, "tail": 30, "poster": 345,
    "steps": [
        {"t": 0.0, "text": "Long ago, an ocean lay between India and Asia, with a chain of volcanic islands in it."},
        {"t": 3.5, "text": "India moved slowly north, and the ocean floor slid down beneath Asia."},
        {"t": 7.0, "text": "By about 50 million years ago the ocean was gone. India, the islands and Asia were pressed together."},
        {"t": 10.5, "text": "The squeezed rocks folded, thickened and rose into the Karakoram. India is still pushing north today."},
    ],
    "credits": ["own"], "made_with": DIAGRAM,
    "notes": "Facts checked against topics.json key_facts (EDU-001): India-Kohistan arc-Asia collision c. 50 Ma; convergence continues (GPS 1998-2011); crustal thickening and melting at depth continue. India moves north (left to right); Shimshal is marked on the Asian side. Proportions are illustrative.",
}
META["EDU-002"] = {
    "seconds": 14.0, "tail": 30, "poster": 400,
    "steps": [
        {"t": 0.0, "text": "250 to 300 million years ago, Shimshal's rocks lay at the edge of a continent, next to a sea."},
        {"t": 3.4, "text": "Mud, sand and shells settled on the sea floor, layer by layer, and slowly turned into rock."},
        {"t": 7.2, "text": "Much later, India pushed into Asia. The push folded the old sea-floor layers and lifted them high."},
        {"t": 10.6, "text": "Then rivers and glaciers cut deep gorges through them, like the gorges in Shimshal today."},
    ],
    "credits": ["own"], "made_with": DIAGRAM,
    "notes": "Facts checked against topics.json key_facts (EDU-002): Permian passive-margin sediments with brachiopods (Lupghar Fm.) in the Shimshal section; no marine sedimentation after the Jurassic/Cretaceous; folding and uplift from the later India-Asia collision. Diagram is schematic.",
}
META["EDU-003"] = {
    "seconds": 14.0, "tail": 30, "poster": 380,
    "steps": [
        {"t": 0.0, "text": "Before India reached Asia, a chain of volcanic islands, the Kohistan arc, stood in the ocean between them."},
        {"t": 3.6, "text": "As India moved north, the islands were trapped and squeezed, like the filling in a sandwich."},
        {"t": 7.6, "text": "Where they meet the Asian side is a giant break called the Main Karakoram Thrust."},
        {"t": 10.4, "text": "Tilted and worn down, Kohistan shows the whole island chain, from deep rock to old lava. Shimshal lies north, on the Asian side."},
    ],
    "credits": ["own"], "made_with": DIAGRAM,
    "notes": "Facts checked against topics.json key_facts (EDU-003): Kohistan is an intra-oceanic island arc between the Indian and Asian plates exposing mantle to volcanic rocks; it lies south of the Karakoram along the MKT; Shimshal is north of it. Timing of arc-Asia joining is debated, so no date is shown. Schematic.",
}
META["EDU-005"] = {
    "seconds": 14.0, "tail": 30, "poster": 360,
    "steps": [
        {"t": 0.0, "text": "Mountains grow and wear away at the same time, like a tug of war."},
        {"t": 3.0, "text": "India's push makes the land thicker and lifts the mountains up."},
        {"t": 6.8, "text": "Frost, ice, landslides and rivers wear them down. Most mud is carried away in summer, when snow and ice melt."},
        {"t": 10.6, "text": "So much rock has gone that stones once buried kilometres deep now lie at the surface."},
    ],
    "credits": ["own"], "made_with": DIAGRAM,
    "notes": "Facts checked against topics.json key_facts (EDU-005): uplift by crustal thickening; deep crust (30-55 km) exhumed; 80-85% of Hunza-type annual sediment load moves in July-August. The river turns grey twice per loop to suggest repeated summers. Schematic.",
}
META["EDU-011"] = {
    "seconds": 14.0, "tail": 30, "poster": 290,
    "steps": [
        {"t": 0.0, "text": "A crystal is a solid whose atoms line up in a neat, repeating pattern."},
        {"t": 3.8, "text": "Deep underground, heat and squeezing change rocks. Limestone turns into white marble."},
        {"t": 6.8, "text": "In the Hunza valley near Karimabad, red rubies grew in marble like this. None are recorded in Shimshal."},
        {"t": 10.0, "text": "Hot water flowing through cracks can also leave crystals growing on the crack walls."},
    ],
    "credits": ["own"], "made_with": DIAGRAM,
    "notes": "Facts checked against topics.json key_facts (EDU-011): Hunza corundum and spinel occur in marble bands within gneiss and schist; gems formed at about 600 C and 7 kb; rubies are from near Karimabad, not Shimshal. Crystal sizes are exaggerated.",
}
META["EDU-046"] = {
    "seconds": 14.0, "tail": 30, "poster": 395,
    "steps": [
        {"t": 0.0, "text": "About 290 to 260 million years ago, small shelled sea animals called brachiopods lived on a sea floor here."},
        {"t": 3.6, "text": "When they died, mud and sand buried their shells. Slowly the layers hardened into rock."},
        {"t": 7.6, "text": "Much later, India pushed into Asia. The old sea floor folded and rose high into the sky."},
        {"t": 11.2, "text": "So today, fossil shells sit high in Shimshal's mountains, messages from an ancient sea."},
    ],
    "credits": ["own"], "made_with": DIAGRAM,
    "notes": "Facts checked against topics.json key_facts (EDU-046): Permian brachiopod-rich layers (Lupghar Fm.) in the Shimshal section; India-Kohistan-Asia collision c. 50 Ma, long after the Permian. Shell size and mountain shape are schematic.",
}
META["EDU-049"] = {
    "seconds": 14.0, "poster": 105,
    "steps": [
        {"t": 0.0, "text": "Earth is tilted. As it travels around the Sun, its tilt keeps pointing the same way."},
        {"t": 2.2, "text": "In June the northern half leans toward the Sun, so Shimshal gets long, warm days."},
        {"t": 8.4, "text": "In December it leans away: short, cold days. At Gilgit the longest day is about 14 and a half hours, the shortest under 10."},
        {"t": 11.8, "text": "It is not about distance: Earth is actually closest to the Sun in January."},
    ],
    "credits": ["s2globe", "own"], "made_with": "Blender 3D concept animation (globe textured with Sentinel-2 cloudless 2016); sizes and distances not to scale",
    "notes": "Facts checked against topics.json key_facts (EDU-049): tilt causes seasons; perihelion in January; Gilgit day length 14 h 36 min (21 June) and 9 h 43 min (21 December). The orbit is drawn as the near-circle it is; Earth spins only a few times per loop for clarity; the gold ring marks Shimshal's latitude (about 36.4 N).",
}

META["EDU-043"] = {
    "seconds": 14.0, "poster": 250,
    "steps": [
        {"t": 0.0, "text": "Khurdopin Glacier is about 41 kilometres long. In 2017 it surged forward."},
        {"t": 3.6, "text": "Its ice blocked the Virjerab River, and a lake grew behind it, week by week."},
        {"t": 7.0, "text": "By 28 June the lake held about 2 million cubic metres of water."},
        {"t": 10.6, "text": "In late July the water found a way out under the ice. Within about two weeks the lake was empty."},
    ],
    "credits": ["dem", "s2", "outlines", "own"], "made_with": TERRAIN,
    "notes": "Facts checked against topics.json key_facts (EDU-043): Khurdopin ~41 km long; surges ~every 20 years (1979, 1999, 2017), >5,000 m/yr in May 2017; 2017 lake 72,000 m3 in early May, peak ~2 million m3 on 28 June, drained ~21 July - 5 August. Months are compressed into seconds; lake depth exaggerated; imagery is from 2016 (before the surge).",
}

META["EDU-006"] = {
    "seconds": 14.0, "poster": 345,
    "steps": [
        {"t": 0.0, "text": "A glacier is a river of ice. High up, more snow falls each year than melts."},
        {"t": 3.5, "text": "The snow piles up and is pressed into grainy firn, then into hard glacier ice."},
        {"t": 7.0, "text": "Under its own weight, the ice slowly flows downhill toward the valley."},
        {"t": 10.4, "text": "Low down, the ice melts. The line between gaining and losing ice is the equilibrium line."},
    ],
    "credits": ["dem", "s2", "outlines", "own"], "made_with": TERRAIN,
    "notes": "Facts checked against topics.json key_facts (EDU-006): mass gain high, transfer by flow, loss low; equilibrium line drawn at ~5,360 m, the Himalaya-Karakoram mean glacier elevation used as a rough proxy for it. Shown on Yazghil Glacier, Shimshal valley. Snowfall, tints and flow dashes are stylised.",
}
META["EDU-019"] = {
    "seconds": 14.0, "poster": 330,
    "steps": [
        {"t": 0.0, "text": "Scientists check a glacier's health like a money box. Snow adds ice up high: that is saving."},
        {"t": 3.5, "text": "Melting takes ice away lower down: that is spending. The difference is the mass balance."},
        {"t": 7.0, "text": "Few Karakoram glaciers are measured on foot, so satellites map their height from space."},
        {"t": 10.4, "text": "Before its 2017 surge, part of Khurdopin Glacier became 50 to 160 metres thicker."},
    ],
    "credits": ["dem", "s2", "outlines", "own"], "made_with": TERRAIN,
    "notes": "Facts checked against topics.json key_facts (EDU-019): mass balance = gain minus loss; few ground measurements in the Karakoram; Khurdopin's surface rose 50-160 m between km 3 and km 12 in 2015-2017. The blue band marks that km 3-12 stretch (stylised); equilibrium line ~5,360 m proxy.",
}

META["EDU-008"] = {
    "seconds": 14.0, "poster": 160,
    "steps": [
        {"t": 0.0, "text": "Around the world, most mountain glaciers are shrinking."},
        {"t": 3.4, "text": "But many Karakoram glaciers, like these around Shimshal, have stayed about the same size. This is the Karakoram anomaly."},
        {"t": 7.0, "text": "Winter storms from the west bring lots of snow, summers have been cooler, and the glacier tops are high and cold."},
        {"t": 10.6, "text": "Scientists expect warming to win in time, so these glaciers will probably start to shrink too."},
    ],
    "credits": ["dem", "s2", "outlines", "own"], "made_with": TERRAIN,
    "notes": "Facts checked against topics.json key_facts (EDU-008): slight mass gains / balanced budgets in the Karakoram since ~2000; westerly winter snow, summer cooling, high elevations; long-term persistence unlikely with warming. Shimshal lies in an in-between zone; the overlays do not claim any single glacier is growing.",
}
META["EDU-010"] = {
    "seconds": 14.0, "poster": 210,
    "steps": [
        {"t": 0.0, "text": "Shimshal's river is fed by melting snow and glaciers. In winter it is low and clear."},
        {"t": 3.5, "text": "In summer it runs high, fast and grey. The grey is rock flour: rock ground to powder by glaciers."},
        {"t": 7.0, "text": "Sand, pebbles and boulders knock along the river bed and slowly cut it deeper."},
        {"t": 10.5, "text": "Over a very long time, this carved the deep, narrow gorge that leads to the Hunza River."},
    ],
    "credits": ["dem", "s2", "outlines", "own"], "made_with": TERRAIN,
    "notes": "Facts checked against topics.json key_facts and story (EDU-010): glacier/snow-fed, low clear winter flow and high grey summer flow; 80-85% of sediment in July-August in Hunza-type basins; Shimshal River joins the Hunza. River width and colour are painted on the real terrain and exaggerated; the loop runs winter-summer-winter.",
}

META["EDU-042"] = {
    "seconds": 14.0, "poster": 60,
    "steps": [
        {"t": 0.0, "text": "High on the Shimshal Pamir, at about 4,755 metres, lies a wide lake that people call Shuvorth."},
        {"t": 3.5, "text": "Its water comes from glaciers: meltwater runs in through streams and springs."},
        {"t": 7.2, "text": "The water is cold, only about 10 degrees even in July, and scientists found no fish in it."},
        {"t": 10.6, "text": "Ducks, herons, grasses, yaks, ibex and snow leopards share this harsh, high place."},
    ],
    "credits": ["dem", "s2", "outlines", "own"], "made_with": TERRAIN,
    "notes": "Facts checked against topics.json key_facts (EDU-042): Shimshal Pamir Lake (Shuvorth) at ~4,755 m, glacier-fed via streams and springs; surface water 10.2-10.3 C in July 2010, no fish; 48 bird species and large mammals recorded. The meltwater path is traced downhill on the DEM from the Shuwert Glacier snout and is illustrative; the international border is not drawn.",
}
