🚀 I built COSMOS: a live space-data app that puts NASA and NOAA in one place.

I wanted space science to feel like something you can step outside and check for yourself, not just numbers on a government website. So I built a web app that answers three questions:

🛰️ Where is the International Space Station right now, and will it pass over me?
• Live position, speed and altitude, refreshed every 10 seconds
• Its orbit track on a world map, with Earth's night side shaded
• Enter your location to get distance, elevation above your horizon and the next rise or set
• Everyone currently in orbit, with time in space and spacewalk records

🔭 What has NASA photographed?
• Search NASA's public image library with filters, related topics and shareable links
• Browse every Astronomy Picture of the Day since June 1995

🌌 Will I see the northern lights tonight?
• Live Kp index, solar wind and magnetic field data from NOAA, turned into a plain-English verdict
• A world aurora forecast map with your personal odds
• The Sun right now, from NASA's Solar Dynamics Observatory and the SOHO coronagraph

Under the hood:
⚙️ Python, Streamlit, PyDeck, Altair and pandas
⚙️ 6+ live public APIs behind one resilient HTTP layer with retries, back-off and caching
⚙️ Orbital geometry for visibility footprints and pass prediction
⚙️ State kept in the URL so any view can be shared, and no API keys needed to run it

What I learned: the hard part of working with real-world data isn't fetching it. It's handling rate limits, outages and messy responses gracefully, and explaining the result so anyone can understand it.

Swipe through the slides to see it in action 👉
Code: github.com/manavmistry30/COSMOS

I'd love your feedback, and I'm open to connecting with people working in software, data and space tech.

#Python #Streamlit #DataVisualization #NASA #SpaceTech #WebDevelopment #APIs #OpenData #Portfolio
