# Station audit

Done 2026-11-25 by querying the live services (NOAA CO-OPS metadata API, IOOS Sensors
ERDDAP search, USGS site service) for stations near each site's water-body coordinates.
Distances are from those coordinates, not from a lease. Re-run the queries when a site's
position is refined.

## Field sites

| Site | Tide predictions | Water temperature | Salinity | River discharge | Baseline record (hourly water temp) |
|---|---|---|---|---|---|
| York River, VA | Gloucester Point 8637624 (0.1 km) | Yorktown USCG 8637689 (3 km) | Yorktown USCG 8637689 | Pamunkey 01673000, Mattaponi 01674500 | Yorktown, 2016–2025, 10 full years |
| Hungars Creek, VA | Cape Charles Harbor 8632366 (16 km, bay side) | Kiptopeke 8632200 (26 km); CBIBS Stingray Point 44058 (31 km) | Kiptopeke (Stingray Point salinity is mis-scaled upstream and dropped) | none gauged | Kiptopeke, 10 years (2023 at 63%) |
| Topsail Sound, NC | Ocean City Beach pier 8657419 (7 km, ocean side) | Wrightsville Beach 8658163 (31 km); UNCW hatchery dock; CORMP ILM2 | UNCW hatchery dock; CORMP ILM2 | NE Cape Fear 02108000 (regional proxy) | Wrightsville Beach, 10 years |
| Corpus Christi Bay, TX | Corpus Christi NAS 8775421 (2 km) | Packery Channel 8775792 (11 km); Ingleside 8775283 (13 km); USS Lexington 8775296 (15 km) | Ingleside 8775283; CBI SALT03 Nueces Bay (its DO feed is mis-scaled and skipped) | Nueces at Calallen 08211500 | Packery Channel, 10 years |
| Matagorda Bay, TX (to be confirmed) | Port O'Connor 8773701 (13 km) | Port O'Connor (13 km); Port Lavaca 8773259 (19 km) | none found | Colorado 08162500, Lavaca 08164000 | Port O'Connor, 8 usable years (2016–2017 partial) |
| Netarts Bay, OR | Netarts 9437262 (1 km) | Garibaldi 9437540 (15 km, Tillamook Bay), via ERDDAP | none found | Wilson 14301500 (regional proxy) | Whiskey Creek Shellfish Hatchery intake, in the bay (2 km), 2014–2019; 54–84% of hours per year |
| Willapa Bay, WA | Nahcotta 9440747 (8 km) | PSI Nahcotta mooring (8 km) and PSI Tokeland mooring (18 km), via NANOOS NVS; Toke Point 9440910 (18 km) | PSI Nahcotta and Tokeland moorings (also DO and pH) | Willapa 12013500, Naselle 12010000 | Toke Point, 10 years |

## Hatcheries and broodstock facilities

| Site | Tide predictions | Water temperature | Baseline record |
|---|---|---|---|
| VIMS ABC hatchery, Gloucester Point | Gloucester Point 8637624 | Yorktown USCG 8637689 (3 km; also salinity) | Yorktown, 10 years |
| Texas A&M mariculture facility, Flour Bluff | Packery Channel 8775792 (6 km) | Packery Channel; Bob Hall Pier 8775870 (11 km) | Packery Channel, 10 years |
| ARS broodstock repository, Yaquina Bay | South Beach 9435380 (0.4 km) | South Beach 9435380 | South Beach, 8 usable years (2023 missing) |
| NOAA Manchester Research Station | Clam Bay 9445938 (0.2 km) | Seattle 9447130 (16 km) | Seattle, 2016–2018 only |

## Findings

1. **Three field sites have no public gauge in their own water body**: Hungars Creek,
   Topsail Sound and Netarts Bay. Nearest observations are 15 to 35 km away and in deeper
   or different water. Project sondes are the only way to close this.
2. **Salinity is the thinnest variable.** Public real-time salinity exists near York River,
   Hungars Creek (26 km), Topsail (about 35 km), Corpus Christi and, since the 2026-12-05
   check below, inside Willapa Bay.
3. **If the second Texas site is Copano Bay**, CO-OPS Copano Bay 8774513 (8 km) and
   Rockport 8774770 (10 km) both report water temperature; Mission and Copano Creek gauges
   (USGS 08189500, 08189200) cover inflow.
4. **Garibaldi's record is unreliable**: under 50% coverage in most years and at least one
   obvious spike (24 °C on 2020-12-28). Replaced as the Netarts baseline on 2026-12-05 by
   the archived Whiskey Creek Hatchery record (see below).
5. **Seattle's water temperature record stops in early 2019**, so Manchester has no recent
   baseline. ORCA buoys or LiveOcean are the alternatives.

## Candidates not yet verified or wired in

NERRS CDMO (CBNERR-VA Gloucester Point, Goodwin Islands, Claybank; NC NERR Masonboro Island;
Mission-Aransas Copano Bay), VIMS VECOS, Chesapeake Bay Program stations, TWDB coastal
datasondes, LCRA Matagorda Bay sondes, WA Ecology marine stations, NOAA OFS models (CBOFS, NGOFS2, WCOFS), UW LiveOcean, NOAA
CoastWatch SST and chlorophyll.

NERRS web services require a registered IP address, which GitHub-hosted runners cannot
provide; use CDMO bulk downloads for history and an ERDDAP mirror for real time.

## Live check, 2026-11-25

- Garibaldi water temperature was null for the whole previous week, so Netarts Bay currently
  has no live public water temperature at all.
- CBIBS Stingray Point (44058) salinity arrives as about 19847 where about 19.8 is expected.
  The ingest drops values outside a plausible range and says so on the site page.
- TAMU-CC CBI SALT03 (Nueces Bay) dissolved oxygen reads about 0.007 while labeled mg/L.
  That variable is skipped for that station in `web/sites.json`.

## Netarts and Willapa check, 2026-12-05

- **Willapa Bay is wired to two Pacific Shellfish Institute moorings on NANOOS NVS**:
  Nahcotta Port hatchery mooring (`PSI_Nahcotta`, 46.5007, -124.0304) and Tokeland mooring
  (`PSI_Tokeland`, 46.7150, -123.9750). Both report water temperature, salinity, dissolved
  oxygen and pH and were current on the day of the check. Neither is on the IOOS Sensors
  ERDDAP or the NANOOS ERDDAP, so the ingest reads the JSON that the NVS pages load
  (`nvs.nanoos.org/ssa/get_platform_data.php`, no session needed). That is not a documented
  API; asking NANOOS for a supported endpoint is worth doing. NVS serves about two months, so
  these stations cannot supply a baseline; the archive accumulates them from here on.
- Toke Point (CO-OPS 9440910) water temperature last reported 2026-11-08. It stays as the
  Willapa baseline station for its 10-year record.
- The Bay Center mooring (`PSI_Baycenter`) last reported 2019-10-22. The WA Ecology Willapa
  mooring (`WADOE_WPA13`) showed no observations on NVS.
- **Netarts Bay still has no live public water temperature or salinity.** Whiskey Creek
  Hatchery (`WCSH_Whiskey1` on NVS) last reported 2019-09-21, and Garibaldi water temperature
  last reported 2024-06-23. The nearest recent record is the Tillamook Bay South Jetty wave
  buoy (CDIP 270, `edu_ucsd_cdip_270`), ocean surface temperature only, last 2026-11-12.
- **Netarts temperature now comes from satellite.** The NASA JPL MUR sea surface temperature
  analysis (`jplMURSST41` on NOAA CoastWatch ERDDAP, 1 km, daily, about a day behind) is read
  for the ocean pixel at 45.42, -124.00, about 5 km west of the site and outside the bay. On
  2026-11-11 it read 12.33 °C at the Tillamook buoy position against the buoy's 12.7 °C (one
  day, not a validation). It is surface ocean water and will not show warming over the tidal
  flats.
- No usable public salinity for Netarts: the LiveOcean forecast that NVS serves at the
  Whiskey Creek position returns an empty series (it returns data at Nahcotta), and satellite
  salinity (SMOS, 0.25°) is too coarse for a nearshore point.
- **Netarts baseline now comes from inside the bay.** The archived Whiskey Creek Shellfish
  Hatchery record (Fairchild 2021, Oregon State University, https://doi.org/10.7267/9z903634r,
  public domain) is reduced to hourly means in `baseline/whiskey-creek/`. It runs from
  2014-05-09 to 2019-12-22 with 54–84% of hours present per year and thin coverage in October
  and November, when the hatchery shuts down. The sensor is on the hatchery intake line. The
  warmest 7-day mean is 18.6 °C (2019), against 14–15 °C in the Garibaldi record it replaces.
  The file also holds hourly salinity, not yet used.
