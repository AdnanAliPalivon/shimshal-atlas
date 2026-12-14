import { GroupedCards } from "@/ui/Cards";
import { useIndex } from "@/lib/data";
import { href } from "@/lib/router";
import type { GroupKey } from "@/lib/types";
import { BackButton, Failed, Loading } from "@/ui/parts";
import { SatMap } from "@/screens/SatMap";

// Zone descriptions follow docs/SCOPE.md. Boundaries there are partly approximate; so is this drawing.
export const ZONES: { id: string; name: string; text: string; x: number; y: number; key: GroupKey }[] = [
  { id: "Z1", name: "Village and fields", text: "Shimshal's hamlets and irrigated fields, about 300 hectares at roughly 3,000–3,300 m. One crop a year.", x: 111, y: 214, key: "places" },
  { id: "Z2", name: "Shimshal Valley", text: "The Shimshal River from the Hunza confluence upstream past the village to the Khurdopin and Virjerab glacier snouts, with its side valleys.", x: 60, y: 196, key: "plants" },
  { id: "Z3", name: "Shimshal Pamir", text: "The high summer pastures around the Shimshal Pass, about 4,100–4,850 m, with the pass lakes and the herders' settlements.", x: 262, y: 92, key: "birds" },
  { id: "Z4", name: "Grazing lands beyond", text: "Pastures Shimshal herders use outside the valley and the Pamir, such as Ghujerav and the Braldu. Their edges need local checking.", x: 318, y: 176, key: "mammals" },
  { id: "Z5", name: "Mountains and glaciers", text: "Ice and rock whose meltwater reaches the valley: Khurdopin, Virjerab, Yazghil, Momhil, Malangutti and the peaks above them.", x: 190, y: 300, key: "rocks" },
];

export function MapScreen() {
  return <SatMap />;
}

export function ZoneList({ zone }: { zone: string }) {
  const idx = useIndex();
  if (idx.error) return <Failed error={idx.error} />;
  if (!idx.data) return <Loading />;
  const z = ZONES.find((x) => x.id === zone);
  const inShimshal = (e: { z: string[] }) => (zone === "all" ? e.z.some((x) => /^Z[1-5]$/.test(x)) : e.z.includes(zone));
  const list = idx.data.entries.filter(inShimshal);
  return (
    <>
      <header className="pad" style={{ paddingTop: "calc(18px + var(--safe-top))" }}>
        <div style={{ display: "flex", alignItems: "center", gap: 10 }}><BackButton to={href.map()} /><span className="lab soft">Shimshal</span></div>
        <h1 className="d" style={{ fontSize: 34, lineHeight: 1.05, marginTop: 12 }}>{zone === "all" ? "Everything recorded here" : z?.name || zone}</h1>
        <p className="small soft" style={{ marginTop: 6 }}>{list.length} entries whose records place them here. Strongest evidence first.</p>
      </header>
      <div className="pad" style={{ marginTop: 4, paddingBottom: 40 }}>
        <GroupedCards index={idx.data} list={list} />
      </div>
    </>
  );
}
