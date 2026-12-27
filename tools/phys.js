// The one physics file: lessons, labs, builder, game and tests all use these numbers. phys.py puts it in Main.dc.html.
// ROCKET is our own two-stage rocket. It is invented, with values typical of kerosene rockets. Units: SI (kg, N, m, s).
const PHYS = (() => {
  const G0 = 9.80665, MU = 3.986004e14, RE = 6371000, P0 = 101325;
  const ROCKET = {
    d: 4.4, length: 57, payload: 8000, fairing: 1800,
    s1: { dry: 22000, prop: 400000, n: 7, T0: 7.6e6, Tv: 8.2e6, isp0: 282, ispv: 304.3, tank: [[4.0, 14.4], [14.4, 31.6]] }, // tanks: fuel, oxygen; metres above the nozzle ends
    s2: { dry: 4500, prop: 108000, n: 1, Tv: 9.3e5, ispv: 348, tank: [[37.2, 40.6], [40.6, 45.4]] },
  };
  const launchMass = (R) => R.s1.dry + R.s1.prop + R.s2.dry + R.s2.prop + R.payload + R.fairing;
  const ve = (isp) => isp * G0;                       // speed of the gas, as the thrust sees it
  const thrust = (mdot, v) => mdot * v;               // N
  const flow = (T, isp) => T / (isp * G0);            // kg/s
  const twr = (T, m) => T / (m * G0);
  const accel = (T, m) => T / m - G0;                 // straight up, no air
  const dv = (isp, m0, m1) => isp * G0 * Math.log(m0 / m1);
  return { G0, MU, RE, P0, ROCKET, launchMass, ve, thrust, flow, twr, accel, dv };
})();
