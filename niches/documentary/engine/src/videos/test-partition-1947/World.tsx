import React from "react";
import { AbsoluteFill, Audio, interpolate, staticFile } from "remotion";
import { T } from "../../styles/dossier/tokens";
import {
  BurnFlash,
  clamp,
  CountryFocus,
  FilmLayer,
  Gate,
  K,
  MapBase,
  MapText,
  mapXY,
  NATION,
  PenPath,
  pinAt,
  printBox,
  PulseMarker,
  Roll,
  RouteLine,
  Stamp,
  StringLine,
  TypeLabel,
  useProg,
  useSec,
  wobblyEllipse,
  WorldCam,
  WorldDesk,
  WPrint,
} from "../../styles/dossier/kit";
import TL from "./timeline.json";
import MAP from "../../../public/test-partition-1947/map_south_asia.json";

const E = TL.ev;
const monoW = (n: number, size: number) => n * 0.68 * size;

// World layout (world px)
const M = { x: 2400, y: 1500, s: 0.62 };
const mw = (p: [number, number]): [number, number] => [M.x + p[0] * M.s, M.y + p[1] * M.s];

const LAHORE_PLATE = mapXY(MAP, 74.35, 31.55);
const DELHI_PLATE = mapXY(MAP, 77.21, 28.61);
const CALCUTTA_PLATE = mapXY(MAP, 88.36, 22.57);
const LAHORE_WORLD = mw(LAHORE_PLATE);

const PUNJAB_ROUTE_PTS = [
  mapXY(MAP, 75.5, 32.8),
  mapXY(MAP, 74.5, 31.6),
  mapXY(MAP, 73.6, 30.1),
  mapXY(MAP, 71.1, 28.2),
];
const BENGAL_ROUTE_PTS = [
  mapXY(MAP, 88.7, 26.6),
  mapXY(MAP, 88.9, 24.4),
  mapXY(MAP, 89.2, 22.1),
];
const toPath = (pts: [number, number][]) =>
  "M" + pts.map(([x, y]) => `${x.toFixed(1)},${y.toFixed(1)}`).join(" L");

const RAD = {
  w: 600,
  a: 0.736,
  keys: [
    { t: 3.34, x: 2450, y: 660, s: 1, r: -2.0 },
    { t: 10.45, x: 2450, y: 660, s: 1, r: -2.0 },
    { t: 11.2, x: 2230, y: 640, s: 0.5, r: -6.0 },
  ] as K[],
};

const PUNJAB_DOC = {
  w: 780,
  a: 1.2605,
  keys: [{ t: 11.37, x: 3180, y: 635, s: 1, r: 1.8 }] as K[],
};

const REFUGEES = {
  w: 440,
  a: 1.0156,
  keys: [{ t: 21.65, x: 3060, y: 2340, s: 1, r: -3.5 }] as K[],
};

const CAM: K[] = [
  { t: 0.0, x: 960, y: 540, z: 1.0, r: 0 },
  { t: 2.85, x: 960, y: 532, z: 1.07, r: 0 },
  { t: 3.2, x: 1700, y: 600, z: 0.78, r: -1.5 },
  { t: 3.6, x: 2450, y: 660, z: 1.0, r: 0 },
  { t: 10.45, x: 2450, y: 660, z: 1.06, r: 0 },
  { t: 11.15, x: 2780, y: 670, z: 0.84, r: 1.0 },
  { t: 11.75, x: 2940, y: 690, z: 0.9, r: 0 },
  { t: 15.55, x: 2980, y: 745, z: 0.92, r: 0 },
  { t: 16.05, x: 3350, y: 1450, z: 0.56, r: -2.0 },
  { t: 16.55, x: 3720, y: 2120, z: 1.18, r: 0 },
  { t: 21.15, x: 3740, y: 2135, z: 1.24, r: 0 },
  { t: 21.75, x: 3680, y: 2160, z: 0.9, r: 0 },
  { t: 24.56, x: 3680, y: 2165, z: 0.94, r: 0 },
];

const DateCard: React.FC = () => {
  const { s } = useSec();
  const rule = useProg(E.A_year.t, 0.45);
  const dot = interpolate(s, [E.A_year.t2, E.A_year.t2 + 0.12], [0, 1], clamp);
  const yOp = interpolate(s, [E.A_year.t - 0.05, E.A_year.t + 0.12], [0, 1], clamp);
  return (
    <>
      <TypeLabel
        text={E.A_day.text}
        t={E.A_day.t}
        cps={E.A_day.cps}
        size={34}
        bar={false}
        style={{ color: T.color.title, left: 960 - monoW(E.A_day.text.length, 34) / 2, top: 395 }}
      />
      <div
        style={{
          position: "absolute",
          left: 0,
          width: 1920,
          top: 450,
          textAlign: "center",
          fontFamily: T.font.serif,
          fontWeight: 700,
          fontSize: 190,
          color: T.color.title,
          opacity: yOp,
          textShadow: "0 6px 30px rgba(0,0,0,0.6)",
        }}
      >
        <Roll from={E.A_year.from} to={E.A_year.to} t={E.A_year.t} t2={E.A_year.t2} />
        <span style={{ color: T.color.red, opacity: dot }}>.</span>
      </div>
      <div
        style={{
          position: "absolute",
          top: 560,
          left: 960 - 270 - 260 * rule,
          width: 260 * rule,
          height: 2,
          background: "rgba(239,230,210,0.55)",
        }}
      />
      <div
        style={{
          position: "absolute",
          top: 560,
          left: 960 + 270,
          width: 260 * rule,
          height: 2,
          background: "rgba(239,230,210,0.55)",
        }}
      />
    </>
  );
};

const RadcliffePrint: React.FC = () => {
  const { b, W, H } = printBox(RAD.w, RAD.a);
  return (
    <WPrint src="test-partition-1947/01_radcliffe.jpg" aspect={RAD.a} w={RAD.w} keys={RAD.keys} t0={3.34} from={[-120, 240, 8]}>
      <svg width={W} height={H} style={{ position: "absolute", left: 0, top: 0, overflow: "visible" }}>
        <PenPath d={wobblyEllipse(b + RAD.w * 0.5, b + (RAD.w / RAD.a) * 0.34, 145, 165, 4)} t={E.B_circle.t} dur={E.B_circle.dur} width={5} />
      </svg>
      <TypeLabel text={E.B_name.text} t={E.B_name.t} cps={E.B_name.cps} size={24} style={{ left: -24, top: -44 }} />
      <TypeLabel text={E.B_place.text} t={E.B_place.t} cps={E.B_place.cps} size={24} style={{ left: -24, top: 2 }} />
      <TypeLabel
        text={E.B_never.text}
        t={E.B_never.t}
        cps={E.B_never.cps}
        size={24}
        style={{ left: -24, top: 48, background: T.color.red, color: "#f6eee0" }}
      />
    </WPrint>
  );
};

const PunjabAwardBeat: React.FC = () => {
  const { s } = useSec();
  const statOp = interpolate(s, [E.C_roll.t - 0.08, E.C_roll.t + 0.12], [0, 1], clamp);
  return (
    <>
      <WPrint src="test-partition-1947/02_punjab_award.jpg" aspect={PUNJAB_DOC.a} w={PUNJAB_DOC.w} keys={PUNJAB_DOC.keys} t0={11.37} from={[380, -60, 9]}>
        <TypeLabel
          text={E.C_weeks.text}
          t={E.C_weeks.t}
          cps={E.C_weeks.cps}
          size={30}
          style={{ left: -24, top: -18, background: T.color.red, color: "#f6eee0" }}
        />
      </WPrint>
      <div
        style={{
          position: "absolute",
          left: 2760,
          top: 990,
          width: 840,
          display: "flex",
          alignItems: "baseline",
          gap: 24,
          opacity: statOp,
        }}
      >
        <div
          style={{
            fontFamily: T.font.serif,
            fontWeight: 700,
            fontSize: 112,
            color: T.color.title,
            textShadow: "0 6px 24px rgba(0,0,0,0.65)",
          }}
        >
          <Roll from={E.C_roll.from} to={E.C_roll.to} t={E.C_roll.t} t2={E.C_roll.t2} />
        </div>
        <TypeLabel text={E.C_pop.text} t={E.C_pop.t} cps={E.C_pop.cps} size={32} style={{ position: "relative", top: -16 }} />
      </div>
    </>
  );
};

const SouthAsiaMap: React.FC = () => {
  const { s, f, fr } = useSec();
  const shapes = MAP.shapes as Record<string, string>;
  const pinIn = interpolate(f - fr(E.D_str.t - 0.15), [0, 6], [0, 1], clamp);
  const refPin = pinAt(REFUGEES.w, REFUGEES.a, REFUGEES.keys, s);
  const { H: refH } = printBox(REFUGEES.w, REFUGEES.a);
  return (
    <>
      <MapBase
        map={MAP}
        x={M.x}
        y={M.y}
        s={M.s}
        svg={
          <>
            {shapes["India"] ? <CountryFocus d={shapes["India"]} t={E.M_india.t} rgb={NATION.defender} id="ind" /> : null}
            {shapes["Pakistan"] ? <CountryFocus d={shapes["Pakistan"]} t={E.M_punjab.t} rgb={NATION.aggressor} id="pak" /> : null}
            {shapes["Bangladesh"] ? <CountryFocus d={shapes["Bangladesh"]} t={E.M_bengal.t} rgb={NATION.aggressor} id="bgd" /> : null}
            <MapText x={2250} y={1200} text="INDIA" size={44} spacing={0.5} />
            <MapText x={1150} y={960} text="WEST PAKISTAN" size={28} spacing={0.25} />
            <MapText x={3060} y={1360} text="EAST BENGAL" size={26} spacing={0.2} />
            <RouteLine d={toPath(PUNJAB_ROUTE_PTS)} t={E.M_punjab.t} dur={0.65} width={8} />
            <RouteLine d={toPath(BENGAL_ROUTE_PTS)} t={E.M_bengal.t} dur={0.55} width={8} />
            <PulseMarker x={LAHORE_PLATE[0]} y={LAHORE_PLATE[1]} t={E.M_punjab.t} r={14} />
            <MapText x={LAHORE_PLATE[0] - 95} y={LAHORE_PLATE[1] - 24} text="Lahore" size={28} spacing={0.05} />
            <PulseMarker x={DELHI_PLATE[0]} y={DELHI_PLATE[1]} t={E.M_india.t} r={13} />
            <MapText x={DELHI_PLATE[0] + 85} y={DELHI_PLATE[1] - 22} text="Delhi" size={28} spacing={0.05} />
            <PulseMarker x={CALCUTTA_PLATE[0]} y={CALCUTTA_PLATE[1]} t={E.M_bengal.t} r={13} />
            <MapText x={CALCUTTA_PLATE[0] - 110} y={CALCUTTA_PLATE[1] + 42} text="Calcutta" size={28} spacing={0.05} />
          </>
        }
      >
        <TypeLabel
          text={E.M_punjab_lab.text}
          t={E.M_punjab_lab.t}
          cps={E.M_punjab_lab.cps}
          size={34}
          style={{ left: LAHORE_PLATE[0] - 280, top: LAHORE_PLATE[1] - 150, background: T.color.red, color: "#f6eee0" }}
        />
        <TypeLabel
          text={E.M_bengal_lab.text}
          t={E.M_bengal_lab.t}
          cps={E.M_bengal_lab.cps}
          size={34}
          style={{ left: CALCUTTA_PLATE[0] - 40, top: CALCUTTA_PLATE[1] - 240, background: T.color.red, color: "#f6eee0" }}
        />
      </MapBase>
      {pinIn > 0 ? (
        <div
          style={{
            position: "absolute",
            left: LAHORE_WORLD[0] - 12,
            top: LAHORE_WORLD[1] - 12,
            width: 24,
            height: 24,
            borderRadius: "50%",
            transform: `scale(${2 - pinIn})`,
            opacity: pinIn,
            background: `radial-gradient(circle at 35% 35%, #e0605a, ${T.color.red} 55%, #5a0f12)`,
            boxShadow: "3px 6px 6px rgba(0,0,0,0.6)",
          }}
        />
      ) : null}
      <WPrint src="test-partition-1947/03_refugees.jpg" aspect={REFUGEES.a} w={REFUGEES.w} keys={REFUGEES.keys} t0={21.65} from={[-360, 140, -9]}>
        <TypeLabel text={E.D_ref_lab.text} t={E.D_ref_lab.t} cps={E.D_ref_lab.cps} size={24} style={{ left: 6, top: refH + 12 }} />
      </WPrint>
      <svg width={5400} height={3200} style={{ position: "absolute", left: 0, top: 0, overflow: "visible" }}>
        <StringLine a={refPin} b={LAHORE_WORLD} t={E.D_str.t} dur={E.D_str.dur} sag={65} />
      </svg>
      <Stamp text="PARTITIONED" t={E.D_stamp.t} x={3780} y={2450} size={60} rot={-8} />
    </>
  );
};

export const PartitionWorld: React.FC = () => {
  const { s } = useSec();
  const end = interpolate(s, [TL.duration - 0.5, TL.duration], [0, 1], clamp);
  return (
    <AbsoluteFill style={{ background: T.color.desk }}>
      <Gate shakes={[E.D_stamp.t]}>
        <WorldCam keys={CAM}>
          <WorldDesk w={5400} h={3200} />
          <DateCard />
          <SouthAsiaMap />
          <PunjabAwardBeat />
          <RadcliffePrint />
        </WorldCam>
      </Gate>
      <BurnFlash t={16.05} dur={0.35} />
      <FilmLayer vignette={0.86} />
      <AbsoluteFill style={{ background: "#000", opacity: end }} />
      <Audio src={staticFile("test-partition-1947/mix.wav")} />
    </AbsoluteFill>
  );
};
