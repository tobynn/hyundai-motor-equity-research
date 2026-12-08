"""Additional checks for the 2026-11-26 valuation; prices are dated observations."""
import json
from pathlib import Path
root=Path(__file__).resolve().parents[1]
s=json.loads((root/'model/final_scenario_20261127.json').read_text())
claim=json.loads((root/'model/common_claim_rebuild_20261127.json').read_text())
forecast=json.loads((root/'model/scenario_rebuild_20261126.json').read_text())['forecast']
shares=claim['shares']['sum']
dcf=s['dcf']; w=dcf['wacc']; g=dcf['growth']; roic=dcf['incremental_roic']
implied_equity=(268000*shares+claim['shares']['preferred_1']*claim['preferred']['pv_increment_per_pref1'])/1e9
implied_ev=dcf['vehicle_ev']+implied_equity-dcf['equity']
explicit_pv=sum(x['present_value'] for x in forecast)
terminal_pv=implied_ev-explicit_pv
implied_nopat=terminal_pv*(w-g)*(1+w)**5/((1+g)*(1-g/roic))
out={'reference_close_date':'2026-12-07','reference_close':268000,'reference_price_source':'https://markets.hankyung.com/stock/005380/chart','target_historical':s['target_price'],'price_difference_only':s['target_price']/268000-1,'implied_multiple_of_2027_eps_proxy':268000/claim['per']['common_eps_proxy'],'reverse_dcf':{'equity_bn':implied_equity,'vehicle_ev_bn':implied_ev,'pv_explicit_bn':explicit_pv,'pv_terminal_bn':terminal_pv,'required_2031_nopat_bn':implied_nopat,'implied_2031_ebit_margin':implied_nopat/.76/167000},'annual_sales_target':4000000,'jan_nov_sales':3550829,'nov_sales':331494,'dec_units_to_meet_guidance':4000000-3550829,'required_dec_vs_nov':(4000000-3550829)/331494-1,'sales_source':'https://dart.fss.or.kr/dsaf001/main.do?rcpNo=20261201800598','one_pctpoint_2027_margin_one_year_only_per_share':145500*.01*.76/(1+.095)*1e9/shares,'one_trillion_won_equity_per_share':1000e9/shares,'warnings':['2026-12-07 price check only; no revaluation or new recommendation','reverse is mechanical, not evidence of actual market expectations','2027 margin sensitivity excludes future and terminal spillovers','dividends excluded','2026 year-end assets and Nov 26 Kia market values still mixed']}
(root/'model/report_checks_20261208.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(out,ensure_ascii=False,indent=2))
