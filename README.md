<div align="center">

# 🌌 COSMOS

### Explore the archive. Track the station. Watch the Sun.

**A live space-data web app built with Python and Streamlit.**<br>
Follow the International Space Station, browse 30 years of NASA imagery, and find out whether the northern lights are out tonight.

<!-- After deploying on Streamlit Community Cloud, replace the link below with your real app URL. -->
[![Open in Streamlit](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://cosmos-space.streamlit.app)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-1.66-FF4B4B?logo=streamlit&logoColor=white)
![No API key needed](https://img.shields.io/badge/API%20key-not%20needed-2ea44f)

<img src="linkedin/slide-01.png" alt="COSMOS Live Space Tracker showing ISS altitude, speed, orbit period and the observer check" width="720">

</div>

---

## ✨ What it does

COSMOS turns live feeds from NASA, NOAA and other public space services into three interactive pages. Every number comes with a plain-English explanation, so you don't need to know any astronomy to use it.

| Page | What you can do |
| --- | --- |
| 🛰️ **Live Space Tracker** | See where the ISS is right now, where it's heading, and whether it will pass over you. Meet everyone currently in orbit. |
| 🔭 **NASA Image Explorer** | Search NASA's image library, or browse every Astronomy Picture of the Day since 16 June 1995. |
| 🌌 **Space Weather & Aurora** | Check the geomagnetic storm level, solar wind and flares, see the live aurora forecast, and get your own odds of seeing one. |

---

## 🛰️ Live Space Tracker

- **Live telemetry** refreshed every 10 seconds: altitude, speed, orbital period, sunlight or shadow, and the point on Earth below.
- **Orbit map** showing the past and next 45 minutes of the ground track, with Earth's night side shaded in real time.
- **"Where is the ISS relative to me?"** Enter your location to get the ground distance, line-of-sight distance, the station's elevation above your horizon, whether your sky is dark, and when it next rises or sets.
- **People in space right now**, with photos, agencies, age, time in space and spacewalk records. You can filter by agency or search by name.
- An animated hero with a turning Earth and the station racing round its orbit.

<div align="center">
<img src="linkedin/slide-04.png" alt="People in space right now: crew cards with photos, agencies and spacewalk records" width="560">
</div>

## 🔭 NASA Image Explorer

- **Search** NASA's public image library and filter by year and NASA centre (JPL, Goddard, Johnson, Kennedy…).
- **Open any image** for its full description, credit, location, keywords and download sizes up to the original.
- **"More like this"** and keyword buttons take you to related images.
- **Picture of the Day:** step day by day, jump to any date, or roll a random one. Works for images and videos.
- **Shareable links:** every search, filter, image and date is saved in the URL.
- **Works without an API key**, thanks to an automatic fallback to NASA Science's open feed.

<div align="center">
<img src="linkedin/slide-06.png" alt="Astronomy Picture of the Day: noctilucent clouds over Paris" width="560">
</div>

## 🌌 Space Weather & Aurora

- **Live readings:** Kp storm index, solar-wind speed and density, the magnetic **Bz** that drives auroras, and the current X-ray flare class.
- **A plain-English verdict**, such as *"Aurora likely at mid-high latitudes"*, combining the 24-hour Kp forecast with the live Bz.
- **NOAA OVATION aurora map** plus your personal chance of seeing aurora overhead.
- **The Sun right now** from NASA SDO in six different views (four ultraviolet wavelengths, visible light and a magnetogram) and the SOHO coronagraph, which shows coronal mass ejections.
- **History charts** of solar wind, Kp and X-ray flares over the past day and week, plus NOAA's latest alerts.
- **A beginner's guide** to what auroras are, where and when to look, and what every number on the page means.
- Animated aurora curtains that glow brighter and move faster as the live Kp rises.

<div align="center">
<img src="linkedin/slide-08.png" alt="Aurora forecast map and live images of the Sun from SDO and SOHO" width="560">
</div>

---

## 🧠 Under the hood

These are the parts I'm proudest of:

**Real orbital and solar maths, no astronomy libraries**
- Orbital period from Kepler's third law: `T = 2π √(a³ / μ)`.
- The ISS's elevation above your horizon, calculated with the haversine formula and spherical geometry.
- The sub-solar point (where the Sun is directly overhead) from NOAA's solar equations, used to draw the day/night terminator on the map and to tell you whether your sky is dark.
- Ground-track segments split at the ±180° antimeridian so orbit lines never streak across the map.

**Built to keep working when the internet doesn't**
- One shared HTTP session with automatic retries and backoff on `429` and `5xx` errors.
- A custom `Retry` class that waits out short rate limits but skips extremely long `Retry-After` headers, so the page never freezes.
- Every failure becomes a friendly message instead of a crash. When a live feed drops, the app keeps showing the last good data with a warning.
- Caching tuned per source: 5 seconds for ISS telemetry, 1 minute for solar wind, 1 hour for crew data to respect rate limits.

**Safe with data from outside**
- All API text is HTML-stripped and Markdown-escaped before display.
- URLs are validated and upgraded to HTTPS. Anything with credentials, odd ports or other schemes is dropped.
- User input from the URL (search, dates, IDs) is validated and clamped.

**A custom look in pure CSS**
- A dark space theme with a drifting two-layer starfield, an Earth-limb glow and shooting stars.
- Animated hero banners, staggered fade-ins and hover effects, all with no extra packages.
- Respects the visitor's *reduce motion* setting.

---

## 🏗️ How it fits together

```mermaid
flowchart LR
    U([You]) --> M[main.py<br/>navigation]
    M --> T[space_tracker.py]
    M --> P[photo_fetcher.py]
    M --> W[space_weather.py]
    T & P & W --> C[common.py<br/>HTTP · retries · sanitising · location]
    T & P & W --> TH[theme.py<br/>CSS theme · animations]
    C --> A1[(Where the ISS at?)]
    C --> A2[(Launch Library 2)]
    C --> A3[(NASA Images & APOD)]
    C --> A4[(NOAA SWPC)]
```

| File | What it does |
| --- | --- |
| `main.py` | App entry point and page navigation |
| `space_tracker.py` | ISS position, orbit map, observer check and crew |
| `photo_fetcher.py` | NASA image search and Astronomy Picture of the Day |
| `space_weather.py` | Space-weather readings, aurora forecast, Sun images, charts and alerts |
| `common.py` | Shared networking, error handling, sanitising and the location box |
| `theme.py` | Dark space theme, starfield, animated banners |

---

## 🚀 Run it yourself

You need **Python 3.10 or newer**.

```bash
git clone https://github.com/manavmistry30/COSMOS.git
cd COSMOS
pip install -r requirements.txt
streamlit run main.py
```

The app opens at **http://localhost:8501**. No API keys are needed.

**Optional:** with a free key from [api.nasa.gov](https://api.nasa.gov), create `.streamlit/secrets.toml` containing:

```toml
NASA_API_KEY = "your-key"
```

Picture of the Day will then try NASA's APOD API first.

---

## 📡 Data sources

All data comes from free, public services:

| Data | Source |
| --- | --- |
| ISS position and orbit | [Where the ISS at?](https://wheretheiss.at/w/developer) |
| People in space | [Launch Library 2](https://thespacedevs.com/llapi) by The Space Devs |
| Image search | [NASA Image and Video Library](https://images.nasa.gov) |
| Astronomy Picture of the Day | [NASA Science](https://science.nasa.gov/apod/) and the [APOD API](https://api.nasa.gov) |
| Space weather and aurora forecast | [NOAA Space Weather Prediction Center](https://www.swpc.noaa.gov) |
| Sun images | [NASA SDO](https://sdo.gsfc.nasa.gov) and [ESA/NASA SOHO](https://soho.nascom.nasa.gov) |

NASA and NOAA material is in the U.S. public domain. Individual APOD pictures may be copyrighted by their photographers, who are credited in the app. The aurora verdict is a rule of thumb, not an official NOAA forecast.

---

## 🛠️ Built with

**Python** · **Streamlit** · **PyDeck** (maps) · **Altair** (charts) · **pandas** · **requests** · hand-written CSS

## 📚 What I learned

I built COSMOS in my first semester. Along the way I learned how to:

- work with real REST APIs, including rate limits, timeouts and messy or missing data;
- turn physics formulas into working code and check the results against reality;
- structure a multi-page app into small, reusable modules;
- design an interface that explains itself to people who aren't experts;
- use Git and GitHub with branches and pull requests.

## 🗺️ Ideas for next

- [ ] Predicted ISS passes for the next few days, with a "visible tonight" flag
- [ ] Moon phase and cloud cover in the aurora verdict
- [ ] Mars rover photo browser
- [ ] Unit tests for the orbital and solar maths

---

<div align="center">

Made by **[Manav Mistry](https://github.com/manavmistry30)** · If you like it, please ⭐ the repo!

</div>
