# COSMOS

**Explore the archive. Track the station. Watch the Sun.**

COSMOS brings three live space experiences into one interactive app. Follow the International Space Station and the people aboard it, browse NASA's image library and 30 years of the Astronomy Picture of the Day, and check today's space weather to see whether the northern lights might be out tonight. It makes real space data approachable for students, educators and curious explorers by pairing live feeds and NASA imagery with interactive maps, charts and plain-English explanations.

## What you can explore

### 🛰️ Live Space Tracker
- The ISS's live position, altitude and speed, refreshed every 10 seconds
- Its orbit track for 45 minutes before and after, on a world map that shades Earth's night side
- **Where is the ISS relative to me?** Enter your location to see the distance to the station, how high it sits above your horizon, whether your sky is dark, and when it next rises or sets
- Everyone in space right now, with photos, agencies, time in space and spacewalk records

### 🔭 NASA Image Explorer
- Search NASA's public image library, filter by year and NASA center, and open any image for its full story, keywords and download sizes
- **Picture of the Day:** browse every Astronomy Picture of the Day since 16 June 1995 (images and videos), step day by day or jump to a random date
- Every search, image and date has its own link you can share

### 🌌 Space Weather & Aurora
- Live readings: the Kp storm level, solar wind speed, the magnetic Bz value that drives auroras, and the current solar flare class
- A plain-English verdict, such as "Aurora likely at mid-high latitudes"
- A live world aurora forecast map, plus your own chance of seeing one overhead
- The Sun right now, from NASA SDO and the SOHO coronagraph
- Charts of solar wind, Kp and solar flares over the past day and week, and NOAA's latest alerts
- A beginner's guide: what auroras are, where and when to see one, and what every number means

Your location is remembered as you move between pages, so you only type it once.

## Why it's useful

It connects space science to things you can see for yourself: when the station will pass over you, what NASA has photographed, and whether tonight's sky might glow. Calculations are kept simple and their assumptions are explained alongside the results.

## Getting started

You need Python 3.10 or newer.

```bash
pip install -r requirements.txt
```

```bash
streamlit run main.py
```

The app opens in your browser at http://localhost:8501. No API keys are needed.

**Optional:** if you have a free key from [api.nasa.gov](https://api.nasa.gov), put it in `.streamlit/secrets.toml` as `NASA_API_KEY = "your-key"`. Picture of the Day will then use NASA's APOD API first. Without a key, it reads from NASA Science instead.

## Project structure

| File | What it does |
| --- | --- |
| `main.py` | App entry point and page navigation |
| `space_tracker.py` | ISS position, orbit map, observer check and crew |
| `photo_fetcher.py` | NASA image search and Astronomy Picture of the Day |
| `space_weather.py` | Space weather readings, aurora forecast, Sun images, charts and alerts |
| `common.py` | Shared networking, error handling and location input |
| `theme.py` | Dark space theme and starfield background |

## Data sources

All data comes from free, public services:

- **ISS position and orbit:** [Where the ISS at?](https://wheretheiss.at/w/developer)
- **People in space:** [Launch Library 2](https://thespacedevs.com/llapi) by The Space Devs
- **Images:** [NASA Image and Video Library](https://images.nasa.gov)
- **Astronomy Picture of the Day:** [NASA Science](https://science.nasa.gov/apod/) and the [APOD API](https://api.nasa.gov)
- **Space weather and aurora forecast:** [NOAA Space Weather Prediction Center](https://www.swpc.noaa.gov)
- **Sun images:** [NASA Solar Dynamics Observatory](https://sdo.gsfc.nasa.gov) and [ESA/NASA SOHO](https://soho.nascom.nasa.gov)

NASA and NOAA material is in the U.S. public domain; individual APOD pictures may be copyrighted by their photographers, who are credited in the app. The aurora verdict is a rule of thumb, not an official NOAA forecast.

**Built with:** Python, Streamlit, PyDeck, Altair, pandas and public space-data APIs.
