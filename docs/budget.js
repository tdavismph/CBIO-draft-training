/* Budget model for the "budget slider" exercises.
   The steps and the example prices are those of the MCH part of the CBIO+ Budget Calculator
   (tdavismph/CBIOtools, budget-calculator/index.html, function modelMCHN, as it stood on 14 December 2026).
   An exercise shows the cost of a plan in US dollars at these example prices, for one year or for the
   whole project (the exercise's "unit"). Without a unit it shows a number where the example project
   (30,000 people, three years) is 100.
   qa/check_budget.mjs compares this file with the calculator itself. */
(function (root) {
  var DEFAULTS = { m_years: 3, m_pop: 30000, m_perHH: 5, m_hhPerComm: 100, m_hhPerCHV: 100, m_commPerCoord: 7, m_cbr: 30, m_womenPerCGV: 9, m_cgvPerGroup: 10, m_groupsPerProm: 2, m_careGroups: 1, m_homeVisits: 1, m_vitalEvents: 1, m_cbc: 0, m_nFacilities: 2, m_tba: 1, m_vhc: 1, m_ba: 1, m_meaningful: 1, m_cgvTablets: 0, m_kpc: 1, m_dissem: 1, m_chvStipend: 25, m_promStipend: 25, m_fieldSal: 5100, m_projLead: 4930, m_nurseSal: 5100, m_nursesPerFac: 2, m_tablet: 120, m_cgvTablet: 15, m_meaningfulUser: 180, m_meaningfulUsers: 0, m_anthroKit: 115, m_heightBoards: 0, m_heightBoard: 15, m_chvKit: 50, m_dayLabor: 10, m_mapGuide: 10, m_paintCan: 15, m_chvTrain: 25, m_cgvTrain: 15, m_baCost: 1000, m_entry: 47, m_vhcCost: 120, m_recognition: 8, m_refresher: 8, m_sms: 1800, m_router: 30, m_dataBundle: 5, m_dbHost: 25, m_laptop: 500, m_transport: 3600, m_office: 1581, m_kpcRound: 1300, m_audit: 3000, m_dissemCost: 300, m_tbaInc: 1.5, m_facilityDeliv: 80, m_solar: 20000, m_borehole: 8000, m_birthSpace: 500, m_clinEquip: 6000, m_cbcSupplies: 2400, m_taVisit: 3200, m_evalQA: 3500, m_contPct: 4, m_govInkind: 0 };
  var ceil = function (n) { return Math.ceil(n - 1e-9); };
  /* set: short names (pop, years, hhPerCHV, ...) that replace the calculator's starting values */
  function model(set) {
    var V = {}, k; for (k in DEFAULTS) V[k] = DEFAULTS[k]; for (k in (set || {})) V['m_' + k] = +set[k];
    var pop = V.m_pop, perHH = V.m_perHH || 1, HH = pop / perHH;
    var communities = ceil(HH / V.m_hhPerComm);
    var CHV = V.m_homeVisits ? ceil(HH / V.m_hhPerCHV) : ceil(HH / V.m_hhPerComm);
    var coordinators = Math.max(1, ceil(communities / V.m_commPerCoord));
    var births = pop * V.m_cbr / 1000, childrenU2 = births * 1.95, pregnant = births * 0.76, mothers = childrenU2 / 1.08, womenEnrolled = pregnant + mothers;
    var CGV = 0, careGroups = 0, promoters = 0;
    if (V.m_careGroups) { CGV = ceil(womenEnrolled / V.m_womenPerCGV); careGroups = ceil(CGV / V.m_cgvPerGroup); promoters = ceil(careGroups / V.m_groupsPerProm); }
    var facilities = V.m_cbc ? V.m_nFacilities : 0, nurses = facilities * V.m_nursesPerFac, years = V.m_years, facilityDeliveries = births * (V.m_facilityDeliv / 100);
    var cats = { staff: 0, setup: 0, equip: 0, cbc: 0, run: 0, me: 0, ta: 0 };
    var push = function (cat, cost, qty, oneTime) { if (qty > 0 && cost > 0) cats[cat] += cost * qty * (oneTime ? 1 : years); };
    // people who are paid a salary or a stipend (every year)
    push('staff', V.m_chvStipend * 12, CHV);
    if (V.m_careGroups) push('staff', V.m_promStipend * 12, promoters);
    push('staff', V.m_fieldSal, coordinators);
    push('staff', V.m_projLead, 1);
    if (facilities) push('staff', V.m_nurseSal, nurses);
    // census and set-up (once)
    if (V.m_vitalEvents) { push('setup', V.m_dayLabor, ceil(HH / 10), 1); push('setup', V.m_mapGuide, ceil(HH / 30), 1); push('setup', V.m_paintCan, ceil(HH / 20), 1); }
    push('setup', V.m_chvTrain, CHV + promoters, 1);
    if (V.m_careGroups) push('setup', V.m_cgvTrain, CGV, 1);
    push('setup', V.m_entry, communities, 1);
    if (V.m_ba) push('setup', V.m_baCost, 1, 1);
    // equipment (once)
    if (V.m_meaningful) { push('equip', V.m_tablet, CHV + promoters, 1); if (V.m_cgvTablets && V.m_careGroups) push('equip', V.m_tablet, CGV, 1); }
    if (V.m_careGroups) push('equip', V.m_cgvTablet, CGV, 1);
    push('equip', V.m_anthroKit, CHV, 1);
    push('equip', V.m_heightBoard, V.m_heightBoards, 1);
    if (V.m_meaningful) { push('equip', V.m_router, CHV + promoters, 1); push('equip', V.m_laptop, 1, 1); }
    push('equip', V.m_chvKit, CHV + promoters, 1);
    // birthing centers
    if (facilities) { push('cbc', V.m_solar, facilities, 1); push('cbc', V.m_borehole, facilities, 1); push('cbc', V.m_birthSpace, facilities, 1); push('cbc', V.m_clinEquip, facilities, 1); push('cbc', V.m_cbcSupplies, facilities); }
    // community work and running costs (every year)
    if (V.m_vhc) push('run', V.m_vhcCost, communities);
    var activeVols = CHV + promoters + (V.m_careGroups ? CGV : 0);
    push('run', V.m_recognition, activeVols); push('run', V.m_refresher, activeVols);
    if (V.m_meaningful) { push('run', V.m_meaningfulUser, V.m_meaningfulUsers); push('run', V.m_sms, 1); push('run', V.m_dataBundle * 12, CHV + promoters); push('run', V.m_dbHost * 12, 1); }
    push('run', V.m_transport, 1); push('run', V.m_office, 1);
    if (V.m_tba) push('run', V.m_tbaInc, facilityDeliveries);
    // surveys and review
    if (V.m_kpc) { push('me', V.m_kpcRound, 1, 1); push('me', V.m_kpcRound, 1, 1); }
    push('me', V.m_audit, 1);
    if (V.m_dissem) push('me', V.m_dissemCost, 1);
    // technical support
    push('ta', V.m_taVisit, 1); push('ta', V.m_evalQA, 1);
    var sub = 0; for (k in cats) sub += cats[k];
    var total = sub * (1 + V.m_contPct / 100);
    return {
      total: total, sub: sub, cats: cats, pop: pop, years: years, HH: HH, communities: communities, CHV: CHV, coordinators: coordinators, womenEnrolled: womenEnrolled, CGV: CGV, careGroups: careGroups, promoters: promoters,
      // figures the quality limits use
      visits: CHV ? womenEnrolled / CHV * 11 / 30 : 0,          // scheduled home visits for one CHW each month (the estimate taught in Module 4)
      chwPerSup: coordinators ? (CHV + promoters) / coordinators : 0,   // CHWs and promoters for one supervisor
      womenPerCGV: V.m_womenPerCGV, cgvPerGroup: V.m_cgvPerGroup, groupsPerProm: V.m_groupsPerProm, hhPerCHV: V.m_hhPerCHV, commPerCoord: V.m_commPerCoord,
      careGroupsOn: V.m_careGroups ? 1 : 0, kpc: V.m_kpc ? 1 : 0, vitalEvents: V.m_vitalEvents ? 1 : 0, ba: V.m_ba ? 1 : 0, vhc: V.m_vhc ? 1 : 0
    };
  }
  var BASE = model({}).total;
  /* cost of a plan where the example project is 100 */
  function index(set) { return model(set).total / BASE * 100; }
  var api = { DEFAULTS: DEFAULTS, model: model, index: index };
  if (typeof module !== 'undefined' && module.exports) module.exports = api; else root.CBIOBudget = api;
})(typeof window !== 'undefined' ? window : this);
