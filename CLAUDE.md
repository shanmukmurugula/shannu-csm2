Build a complete, single-file (`index.html`), responsive, cinematic-level portfolio website for a Photographer, Videographer, Content Creator, Video Editor, and Digital Marketing Professional named **Shannu** (brands: `shannU_edits` // `CSM2`).

### 1. Visual Theme & Cinema Aesthetic
- **Color Palette:** Ultra-dark obsidian (`#050505` / `#0A0A0A`), deep charcoal glass cards, crisp ivory typography, and metallic gold (`#D4AF37` / `#F5D061`) accents with a subtle crimson REC indicator (`#E50914`).
- **Atmosphere:** Subtle animated SVG film-grain overlay, cinematic vignette, and a **Camera Viewfinder HUD** around the viewport (corner crop marks, REC dot, ISO/Aperture/Shutter metadata, and a live ticking **24FPS SMPTE timecode**).
- **Typography:** Editorial display serif/sans pairing (e.g., Cinzel or Syne for display headers, Inter for body, JetBrains Mono for HUD/timecode).

### 2. Full-Bleed "Camera & Me" Background + Live Framing Studio
- **Background Layer:** A full-bleed, low-key moody background photo of a photographer holding a camera, styled with slow Ken Burns drift and subtle mouse parallax.
- **Interactive "Director's Studio" Floating Dock (bottom-right, collapsible):** Allow me to live-customize the background right in the browser:
  - **Upload Custom Photo ("Camera & Me"):** File input (`FileReader`) to instantly swap the background with my own portrait holding a camera.
  - **Framing Controls:** Sliders for Zoom, Horizontal Offset (X), Vertical Offset (Y), Opacity, Vignette Darkness, and Atmosphere Blur.
  - **Cinema LUT Presets:** One-click CSS filter grades — *Obsidian Noir*, *Teal & Orange*, *Golden Hour*, and *Monochrome*.
  - **3D Scene Toggle & Speed Control.**
- Also add a quick **"Swap BG Photo"** button in the Hero HUD.

### 3. Real Three.js 3D WebGL Animation
- Load Three.js via CDN on a transparent full-screen WebGL canvas layered behind the UI and over the background photo.
- **3D Subject:** Build a procedural **3D Cinema Camera Rig** in obsidian and metallic gold (camera body, top handle, matte box, telephoto lens with optical glass sheen, gold focus/iris rings, rotating aperture blade ring, and a pulsing crimson REC tally LED).
- **Particles & Interaction:** Surround the rig with ~300 floating golden and silver dust particles. Use dynamic gold and cool steel-blue rim lighting. Make the 3D rig and particles smoothly react to mouse movement and scroll depth.

### 4. Page Sections & Interactive Features
1. **Hero Section:** Bold cinematic title, role ticker/subtitle (*Photography • Videography • Content Creation • Video Editing • Digital Marketing*), primary CTA ("Watch Showreel") and secondary CTA ("Start a Project").
2. **Five Pillars (Services Bento Grid):** 5 cards covering Photography, Videography, Content Creation (9:16 Reels & AI Visuals), Video Editing/Color Grading, and Digital Marketing/Ad Campaigns. Add **mouse-tracking 3D perspective tilt** and a moving metallic-gold specular sheen on hover.
3. **Filterable Portfolio Showcase:** Category filter tabs (*All, Photography, Videography, 9:16 Reels, Editing, Digital Marketing*). Mix **16:9 widescreen** and **9:16 vertical reel** cards with 3D tilt hover effects.
   - Clicking any project opens a **Cinema Lightbox Case Study Modal** (role, tools used, campaign/creative results, and preview frame).
   - Clicking "Watch Showreel" opens a **Dark Theater Showreel Modal**.
4. **Impact Metrics & Tech Stack:** Scroll-triggered animated counters (e.g., Projects Delivered, Views Generated, Brands Grown, Campaign ROI) and clean dark-glass tool/skill pills (Premiere Pro, After Effects, DaVinci Resolve, Photoshop, Meta Ads, Google Ads, AI Video Workflows).
5. **Contact / Booking Section:** Validated dark inquiry form (Name, Email, Service Needed, Budget/Timeline, Project Brief) with an animated **"Transmission Received"** confirmation state.

### 5. Technical Requirements
- Deliver everything in a single, self-contained `index.html` file (HTML, CSS, JS, Tailwind/Three.js via CDN) with zero build steps required.
- Ensure smooth 60fps performance, mobile responsiveness, and clean placeholder imagery that never breaks until I upload my own photo.
