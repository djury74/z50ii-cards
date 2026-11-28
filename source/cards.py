"""Card content for the Z50II Field Cards. Body-specific facts follow Nikon's Z50II Reference Guide."""
import math

DECKS = ["Camera & Exposure", "Focus & Lenses", "Composition & Light", "Shooting Recipes"]


# ---------- components ----------
def lead(t): return f'<p class="lead">{t}</p>'
def p(t): return f'<p>{t}</p>'
def h2(t): return f'<h2>{t}</h2>'
def sec(title, *parts): return f'<section>{h2(title)}{"".join(parts)}</section>'
def m(t): return f'<span class="menu">{t}</span>'


def table(rows, head=None, wrap=False):
    h = "<tr>" + "".join(f"<th>{c}</th>" for c in head) + "</tr>" if head else ""
    b = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f'<div class="tw"><table class="t{" wrap" if wrap else ""}">{h}{b}</table></div>'


def tip(label, html): return f'<div class="tip"><b class="lab">{label}</b>{html}</div>'


def boxes(items, cols=3):
    return f'<div class="boxes" style="--cols:{cols}">' + "".join(f"<div><b>{a}</b>{b}</div>" for a, b in items) + "</div>"


def split(svg, *parts, w="13em"):
    return f'<div class="split"><div class="fig" style="width:{w}">{svg}</div><div>{"".join(parts)}</div></div>'


def fig(svg, w="100%"): return f'<div class="fig" style="width:{w};margin:0 auto;max-width:100%">{svg}</div>'


def scale(kind, name, note, vals, left, right):
    return (f'<div class="scale {kind}"><div class="name">{name}<span>{note}</span></div><div class="bar">'
            + "".join(f"<div>{v}</div>" for v in vals) + f'</div><div class="ends"><span>{left}</span><span>{right}</span></div></div>')


def steps(items): return '<ol class="steps">' + "".join(f"<li>{i}</li>" for i in items) + "</ol>"


# ---------- illustrations ----------
def svg_triangle():
    return ('<svg viewBox="0 0 300 250" role="img" aria-label="Triangle linking aperture, shutter speed and ISO">'
            '<polygon points="150,45 45,205 255,205" class="f-su s-fg" stroke-width="3" stroke-linejoin="round"/>'
            '<text x="150" y="150" text-anchor="middle" font-size="19" font-weight="700" class="f-fg">EXPOSURE</text>'
            '<circle cx="150" cy="45" r="13" class="f-a"/><circle cx="45" cy="205" r="13" class="f-s"/><circle cx="255" cy="205" r="13" class="f-i"/>'
            '<text x="150" y="22" text-anchor="middle" font-size="19" font-weight="700" class="f-a">Aperture</text>'
            '<text x="30" y="242" font-size="19" font-weight="700" class="f-s">Shutter</text>'
            '<text x="270" y="242" text-anchor="end" font-size="19" font-weight="700" class="f-i">ISO</text></svg>')


def svg_apertures():
    out = '<svg viewBox="0 0 400 96" role="img" aria-label="Lens openings from f/2 (large) to f/16 (small)">'
    for k, (f, r) in enumerate([("f/2", 27), ("f/4", 19), ("f/5.6", 13.5), ("f/8", 9.5), ("f/16", 4.8)]):
        x = 40 + k * 80
        out += (f'<circle cx="{x}" cy="36" r="32" class="f-fg"/><circle cx="{x}" cy="36" r="{r}" class="f-su"/>'
                f'<text x="{x}" y="90" text-anchor="middle" font-size="15" font-weight="700" class="f-fg">{f}</text>')
    return out + "</svg>"


def svg_hist():
    def hump(x0, mu, sig, clip=None):
        pts = [f"{x0},70"]
        for i in range(0, 101, 4):
            y = math.exp(-((i - mu) ** 2) / (2 * sig ** 2))
            if clip == "L" and i < 6: y = max(y, 0.95)
            if clip == "R" and i > 94: y = max(y, 0.95)
            pts.append(f"{x0 + i * 1.1:.1f},{70 - 58 * y:.1f}")
        pts.append(f"{x0 + 110},70")
        return " ".join(pts)
    out = '<svg viewBox="0 0 400 98" role="img" aria-label="Three histograms: too dark, good, too bright">'
    for k, (lab, mu, sig, clip) in enumerate([("Too dark", 12, 14, "L"), ("Good", 52, 20, None), ("Too bright", 90, 14, "R")]):
        x0 = 12 + k * 133
        out += (f'<rect x="{x0}" y="6" width="110" height="64" class="f-su s-ln" stroke-width="1"/>'
                f'<polygon points="{hump(x0, mu, sig, clip)}" class="f-dk"/>'
                f'<line x1="{x0}" y1="70" x2="{x0 + 110}" y2="70" class="s-fg" stroke-width="1.5"/>'
                f'<text x="{x0 + 55}" y="90" text-anchor="middle" font-size="14" font-weight="700" class="f-fg">{lab}</text>')
    return out + "</svg>"


def svg_thirds():
    return ('<svg viewBox="0 0 300 204" role="img" aria-label="Frame divided into thirds with the horizon on the lower line and the subject on the left line">'
            '<rect x="2" y="2" width="296" height="200" class="f-su"/>'
            '<rect x="2" y="135" width="296" height="67" class="f-dks"/>'
            '<circle cx="200" cy="68" r="14" class="f-a"/>'
            '<rect x="97" y="80" width="6" height="56" class="f-fg"/><circle cx="100" cy="72" r="22" class="f-dk"/>'
            '<g class="s-mu" stroke-width="1.2" stroke-dasharray="5 4"><line x1="100" y1="2" x2="100" y2="202"/><line x1="200" y1="2" x2="200" y2="202"/>'
            '<line x1="2" y1="68" x2="298" y2="68"/><line x1="2" y1="135" x2="298" y2="135"/></g>'
            '<g class="f-su s-fg" stroke-width="2"><circle cx="100" cy="135" r="5"/><circle cx="200" cy="135" r="5"/><circle cx="100" cy="68" r="5"/><circle cx="200" cy="68" r="5"/></g>'
            '<rect x="2" y="2" width="296" height="200" class="f-no s-fg" stroke-width="3"/></svg>')


def svg_lines():
    return ('<svg viewBox="0 0 400 150" role="img" aria-label="Left: a path leading to a figure. Right: a figure framed by an archway">'
            '<rect x="2" y="2" width="190" height="126" class="f-su"/><rect x="2" y="60" width="190" height="68" class="f-dks"/>'
            '<polygon points="40,128 120,60 128,60 150,128" class="f-mu" opacity=".45"/>'
            '<g class="s-fg" stroke-width="2"><line x1="40" y1="128" x2="120" y2="60"/><line x1="150" y1="128" x2="128" y2="60"/></g>'
            '<circle cx="124" cy="46" r="5" class="f-dk"/><rect x="121" y="51" width="6" height="12" class="f-dk"/>'
            '<rect x="2" y="2" width="190" height="126" class="f-no s-fg" stroke-width="3"/>'
            '<text x="97" y="146" text-anchor="middle" font-size="14" font-weight="700" class="f-fg">Leading lines</text>'
            '<rect x="208" y="2" width="190" height="126" class="f-su"/><rect x="208" y="84" width="190" height="44" class="f-dks"/>'
            '<circle cx="303" cy="70" r="6" class="f-dk"/><rect x="299" y="76" width="8" height="18" class="f-dk"/>'
            '<path d="M208 2H398V128H350V62A47 47 0 0 0 256 62V128H208Z" class="f-fg" opacity=".8"/>'
            '<rect x="208" y="2" width="190" height="126" class="f-no s-fg" stroke-width="3"/>'
            '<text x="303" y="146" text-anchor="middle" font-size="14" font-weight="700" class="f-fg">Frame within a frame</text></svg>')


def svg_dof():
    def row(y, lab, x1, x2):
        s = (f'<text x="0" y="{y - 22}" font-size="14" font-weight="700" class="f-fg">{lab}</text>'
             f'<rect x="{x1}" y="{y - 34}" width="{x2 - x1}" height="52" rx="4" class="f-dks"/>'
             f'<rect x="4" y="{y - 8}" width="30" height="20" rx="3" class="f-fg"/><rect x="34" y="{y - 3}" width="12" height="10" class="f-fg"/>')
        for x in (110, 170, 230, 290, 350):
            sharp = x1 <= x <= x2
            cls = "f-dk" if sharp else "f-mu"
            op = "" if sharp else ' opacity=".4"'
            s += f'<circle cx="{x}" cy="{y - 14}" r="7" class="{cls}"{op}/><rect x="{x - 5}" y="{y - 6}" width="10" height="20" rx="2" class="{cls}"{op}/>'
        return s + f'<line x1="0" y1="{y + 16}" x2="400" y2="{y + 16}" class="s-ln" stroke-width="1.5"/>'
    return ('<svg viewBox="0 0 400 150" role="img" aria-label="At f/2 only the subject is sharp; at f/11 most of the row is sharp">'
            + row(46, "f/2", 208, 252) + row(122, "f/11", 148, 372) + "</svg>")


def svg_crop():
    return ('<svg viewBox="0 0 300 200" role="img" aria-label="The DX sensor sees the central part of a full-frame view">'
            '<rect x="2" y="2" width="296" height="196" class="f-su s-mu" stroke-width="2" stroke-dasharray="6 4"/>'
            '<text x="12" y="22" font-size="14" class="f-mu">Full frame 36 × 24 mm</text>'
            '<rect x="53" y="36" width="194" height="129" class="f-dks s-dk" stroke-width="3"/>'
            '<text x="150" y="96" text-anchor="middle" font-size="16" font-weight="700" class="f-fg">DX (Z50II)</text>'
            '<text x="150" y="116" text-anchor="middle" font-size="14" class="f-fg">23.5 × 15.7 mm</text></svg>')


def svg_light():
    def sun(x, y, lab, ty):
        return (f'<circle cx="{x}" cy="{y}" r="11" class="f-a"/>'
                f'<text x="{x}" y="{ty}" text-anchor="middle" font-size="14" font-weight="700" class="f-fg">{lab}</text>')
    return ('<svg viewBox="0 0 300 240" role="img" aria-label="Top view: light from the front, side or back of the subject relative to the camera">'
            '<g class="s-mu" stroke-width="1.5" stroke-dasharray="4 4"><line x1="150" y1="50" x2="150" y2="98"/><line x1="52" y1="120" x2="126" y2="120"/><line x1="150" y1="142" x2="150" y2="170"/></g>'
            '<circle cx="150" cy="120" r="20" class="f-dk"/><text x="178" y="125" font-size="14" font-weight="700" class="f-fg">Subject</text>'
            + sun(150, 38, "Back light", 18) + sun(38, 120, "Side light", 150)
            + '<rect x="130" y="178" width="40" height="24" rx="4" class="f-fg"/><rect x="143" y="170" width="14" height="9" class="f-fg"/>'
            '<text x="150" y="220" text-anchor="middle" font-size="14" font-weight="700" class="f-fg">Camera</text>'
            + sun(238, 190, "Front light", 220) + "</svg>")


# ---------- cards ----------
CARDS = []
def card(deck, title, *parts): CARDS.append({"deck": deck, "title": title, "body": "".join(parts)})


# ===== Deck 1: Camera & Exposure =====
card(1, "Z50II at a Glance",
     sec("Controls you will use most", table([
         ["Mode dial", "AUTO, P, S, A, M, U1, U2, U3, SCN"],
         ["Main dial (rear)", "Aperture in A (your custom setting). Shutter speed in S and M. Program shift in P."],
         ["Sub dial (front)", "Aperture in M."],
         ["ISO button", "Hold + main dial: ISO. Hold + sub dial: Auto ISO on/off."],
         ["± button", "Hold + dial: exposure compensation, ±5 EV."],
         ["Fn1 (front)", "Hold + main dial: white balance."],
         ["Fn2 (front)", "Hold + main dial: focus mode. + sub dial: AF-area mode."],
         ["<i>i</i> button", "Quick menu: metering, AF, image quality, flash mode."],
         ["Picture Control", "Colour looks, with a live preview."],
         ["AE-L/AF-L", "Hold to lock focus and exposure."],
         ["DISP", "Cycles the shooting display."],
     ])),
     sec("The numbers", boxes([
         ("Sensor", "20.9 MP, DX format. Multiply focal lengths by 1.5."),
         ("ISO", "100 to 51,200, plus Hi settings."),
         ("Shutter", "30 s to 1/4000 s, plus Bulb and Time."),
         ("Burst", "Up to 11 fps. 15 or 30 fps in C15/C30 (JPEG)."),
         ("Flash", "Pop-up flash. Sync at 1/200 s."),
         ("Stabilisation", "None in the body. Only your 16–50mm has VR."),
     ])))

card(1, "Exposure Triangle",
     split(svg_triangle(),
           lead("Three settings share one job: how bright the photo is. Change one and another must move to compensate."),
           p('<b class="ca">Aperture</b> also sets how much is in focus.'),
           p('<b class="cs">Shutter speed</b> also sets how motion looks.'),
           p('<b class="ci">ISO</b> also sets how grainy the image is.')),
     sec("Each step is one stop: half or double the light",
         scale("sa", "Aperture", "size of the lens opening", ["f/2", "f/2.8", "f/4", "f/5.6", "f/8", "f/11", "f/16"], "Blurred background", "Everything sharp"),
         scale("ss", "Shutter speed", "how long the sensor sees light", ["1/15", "1/30", "1/60", "1/125", "1/250", "1/500", "1/1000"], "Motion blur, shake risk", "Action frozen"),
         scale("si", "ISO", "how much the signal is amplified", ["6400", "3200", "1600", "800", "400", "200", "100"], "Grainy", "Clean"),
         '<div class="arrow"><span>&larr; BRIGHTER</span><span>DARKER &rarr;</span></div>'),
     tip("The trade", "Move one setting a step darker, move another a step brighter, and the exposure stays the same. Only the look changes."
         '<div class="eq">f/8 · 1/125 · ISO 400 = f/5.6 · 1/250 · ISO 400 = f/8 · 1/250 · ISO 800</div>'),
     sec("Decide what matters most, set it first", boxes([
         ("Portrait", "Aperture first: f/2 to f/4 for a soft background."),
         ("Action", "Shutter first: 1/500 or faster to freeze it."),
         ("Landscape", "f/8 to f/11 and ISO 100, on a tripod."),
     ])))

card(1, "Aperture",
     lead("The opening in the lens. A small f-number is a big opening: more light and a thinner slice in focus."),
     fig(svg_apertures(), "26em"),
     sec("What to use when", table([
         ["f/1.7 to f/2.8", "Portraits, low light, soft backgrounds. Your 24mm and 35mm primes."],
         ["f/4 to f/5.6", "Everyday shooting, small groups, close-ups."],
         ["f/8 to f/11", "Landscapes and buildings. Most lenses are sharpest here."],
         ["f/16 and up", "Only for extra depth or sunstars. Fine detail softens (diffraction)."],
     ])),
     tip("On the Z50II", "Mode <b>A</b>, then turn the <b>rear dial</b> (your custom setting; the front dial by default). The camera picks the shutter speed. Watch that it does not drop too slow to hand-hold."),
     sec("Your lenses", table([
         ["24mm f/1.7", "Opens to f/1.7. Indoors, street, night."],
         ["35mm f/1.7", "Opens to f/1.7. Portraits, close-ups, everyday."],
         ["16–50mm", "f/3.5 at 16mm, shrinking to f/6.3 at 50mm. Daylight and travel."],
     ]), p("At 50mm the zoom lets in about four stops less light than a prime at f/1.7. For blur or dim rooms, change lens.")),
     sec("Sunstars and starbursts", p("Stop down to f/11 to f/16 with a point light in frame (the sun on a horizon, a street lamp) to turn it into a star.")))

card(1, "Shutter Speed",
     lead("How long the sensor is exposed. Fast speeds freeze movement. Slow speeds blur it, including your own hand shake."),
     sec("Starting speeds", table([
         ["1/2000", "Birds in flight, motorsport"],
         ["1/1000", "Field sports, running dogs"],
         ["1/500", "Children playing, cycling"],
         ["1/250", "People walking, candid portraits"],
         ["1/125", "Posed portraits, general hand-held"],
         ["1/30 to 1/60", "Panning with a moving subject"],
         ["1/4 to 2 s", "Silky water, on a tripod"],
         ["5 to 30 s", "Light trails, night scenes, on a tripod"],
     ])),
     tip("Hand-held rule for DX", "Keep the shutter at or faster than <b>1 ÷ (focal length × 1.5)</b>."
         '<div class="eq">16mm → 1/25 · 24mm → 1/40 · 35mm → 1/50 · 50mm → 1/80</div>'),
     boxes([
         ("VR: zoom only", "The 16–50mm has VR, which steadies your hands but not a moving subject. The 24mm and 35mm have none, so keep to the rule."),
         ("On the Z50II", "Mode <b>S</b>, then turn the <b>rear dial</b>. In M, hold the speed and let Auto ISO expose."),
     ], cols=2),
     sec("Beyond 30 seconds", p(f"Mode M offers Bulb and Time. Custom Setting d7 {m('Extended shutter speeds (M)')} allows timed exposures up to 900 s.")))

card(1, "ISO & Auto ISO",
     lead("ISO brightens the image after the light is captured. It rescues exposure at the cost of noise and colour."),
     sec("Rough quality guide for this sensor", table([
         ["100 to 400", "Cleanest. Use whenever light allows."],
         ["800 to 3200", "Very good. Fine for prints and cropping."],
         ["6400 to 12,800", "Visible grain. Good for screens and small prints."],
         ["25,600 and up", "Emergency only. Detail and colour fall away."],
     ]), p('<span style="color:var(--muted);font-size:.9em">A judgement call, not a Nikon figure. Test your own tolerance.</span>')),
     sec("Set up Auto ISO once", steps([
         f"Photo shooting menu → {m('ISO sensitivity settings')} → {m('Auto ISO sensitivity control')}: On.",
         f"{m('Maximum sensitivity')}: 6400 for everyday, 12,800 for indoor action.",
         f"{m('Minimum shutter speed')}: Auto, which follows your focal length. Nudge it towards Faster for moving subjects.",
     ])),
     boxes([
         ("Quick change", "Hold the <b>ISO button</b>: rear dial sets ISO, front dial switches Auto ISO on or off."),
         ("Tripod", "Switch Auto ISO off and set ISO 100. Let the shutter run long instead."),
     ], cols=2),
     tip("Remember", "A sharp, noisy photo is usable. A clean, blurred one is not. Raise ISO before you let the shutter drop too slow. "
         "Noise is worst when you brighten a dark file afterwards, so expose properly in camera."))

card(1, "Shooting Modes",
     lead("The mode dial decides who chooses aperture and shutter speed: you, the camera, or both."),
     table([
         ["A", "Aperture priority", "You set aperture, camera sets shutter. The everyday default."],
         ["S", "Shutter priority", "You set shutter, camera sets aperture. Action and panning."],
         ["M", "Manual", "You set both. With Auto ISO on, the camera still exposes for you."],
         ["P", "Programmed auto", "Camera sets both. Turn the rear dial to shift the pair."],
         ["AUTO", "Full auto", "Camera decides everything, flash included."],
         ["SCN", "Scene modes", "Presets such as Sports, Close up, Night landscape, Food."],
         ["U1–U3", "User settings", "Your own saved setups. See card 25."],
     ], head=["Dial", "Name", "What it does"]),
     sec("Two setups cover most days", boxes([
         ("A + Auto ISO", "Pick the aperture for the look. The camera handles the rest and keeps the shutter safe."),
         ("M + Auto ISO", "Pick shutter for the motion and aperture for the depth. ISO floats to fit."),
     ], cols=2)),
     tip("Check", "In A or P, glance at the shutter speed before you press. In S, check the aperture is not blinking at its limit. "
         "In M with Auto ISO, exposure compensation still works."))

card(1, "Metering & Exposure Compensation",
     lead("Metering is how the camera judges brightness. Exposure compensation is how you overrule it."),
     sec("Metering modes (i menu → Metering)", table([
         ["Matrix", "Reads the whole frame. Leave it here most of the time."],
         ["Centre-weighted", "Favours the middle. Steady results for portraits."],
         ["Spot", "Reads a small area at the focus point. Backlit faces, the moon."],
         ["Highlight-weighted", "Protects bright areas. Stage lights, spotlit subjects."],
     ])),
     sec("When the meter gets it wrong", table([
         ["Snow, beach, white walls", "+1 to +1.7", "The meter turns white to grey."],
         ["Backlit person", "+1 to +1.5", "Or use spot metering on the face."],
         ["Dark subject, dark background", "−0.7 to −1", "The meter turns black to grey."],
         ["Sunset, stage, neon", "−0.7 to −1", "Keeps colour in the highlights."],
     ], head=["Scene", "Dial in", "Why"], wrap=True)),
     tip("On the Z50II", "Hold the <b>± button</b> and turn a dial, up to ±5 EV. The viewfinder shows the change before you shoot. "
         "Set it back to 0 afterwards: it does not reset when the camera turns off."))

card(1, "Histogram",
     lead("A graph of the tones in the photo: shadows on the left, highlights on the right. It tells the truth when the screen is hard to judge in sunlight."),
     fig(svg_hist(), "26em"),
     sec("How to read it", table([
         ["Piled against the left", "Shadows are pure black. Add exposure: + compensation."],
         ["Piled against the right", "Highlights are pure white and cannot be recovered. Reduce exposure."],
         ["Gap on the right", "Underexposed. You are leaving quality unused."],
         ["Touches neither edge", "All tones captured. There is no single correct shape."],
     ], wrap=True)),
     boxes([
         ("Expose to the right", "Push the graph as far right as it goes without touching the edge. Shadows stay cleaner."),
         ("Protect highlights first", "Dark areas of a RAW file brighten well. Blown skies stay white."),
     ], cols=2),
     tip("On the Z50II", f"Press <b>DISP</b> to cycle the shooting display until the histogram shows. Custom Setting d19 chooses which displays are in the cycle. "
         "In playback, the histogram and highlights pages show after a shot once they are enabled in the playback menu's display options."))

card(1, "White Balance & Picture Controls",
     lead("White balance removes the colour cast of the light. Picture Controls set contrast, colour and sharpening."),
     sec("White balance (hold Fn1 + rear dial)", table([
         ["Auto", "Reliable outdoors. The default, and fine for RAW."],
         ["Natural light auto", "Auto tuned for daylight, sunrise to sunset."],
         ["Direct sunlight", "About 5200 K. Consistent colour across a series."],
         ["Cloudy / Shade", "Warmer, to counter blue light. About 6000 K / 8000 K."],
         ["Incandescent", "About 3000 K. Cools orange household bulbs."],
         ["Choose colour temp.", "Set Kelvin yourself, 2500 to 10,000 K."],
         ["Preset manual", "Measure from a white or grey card. Most accurate."],
     ])),
     tip("Kelvin logic", "Set a <b>higher</b> number to make the photo <b>warmer</b>, a lower number to make it cooler."),
     sec("Picture Controls (Picture Control button)", table([
         ["Standard / Auto", "Balanced. A safe default."],
         ["Vivid, Landscape", "More saturation and contrast."],
         ["Portrait, Rich Tone Portrait", "Gentler skin tones."],
         ["Neutral, Flat", "Low contrast, for editing later."],
         ["Monochrome", "Black and white, plus Flat and Deep Tone versions."],
     ], wrap=True)),
     p("<b>RAW</b> lets you change both afterwards. <b>JPEG</b> bakes them in."))

# ===== Deck 2: Focus & Lenses =====
card(2, "Focus Modes",
     lead("The focus mode decides whether the camera locks focus once or keeps adjusting while the subject moves."),
     table([
         ["AF-S", "Single", "Half-press locks focus. Still subjects: landscapes, posed portraits, products."],
         ["AF-C", "Continuous", "Keeps refocusing while you half-press. Anything that moves, people included."],
         ["AF-A", "Auto-switch", "Camera chooses AF-S or AF-C. Convenient, less predictable."],
         ["MF", "Manual", "Turn the lens ring. Macro, night sky, shooting through glass or fences."],
     ], head=["Mode", "Name", "Use for"]),
     tip("On the Z50II", "Hold <b>Fn2</b> and turn the <b>rear dial</b> for focus mode, the <b>front dial</b> for AF-area mode. Both are also in the <i>i</i> menu."),
     sec("Habits that keep focus honest", boxes([
         ("AF-C as a default", "With eye detection, AF-C tracks a person who sways. Many people leave it on for everything but tripod work."),
         ("Focus, then shoot", "In AF-S, recomposing after locking shifts focus at wide apertures. Move the focus point instead."),
         ("Zoom in to check", "In playback, press OK or the zoom button to check the eyes at full size."),
         ("Manual focus aids", "Magnify the view, and turn on focus peaking to outline what is sharp."),
     ], cols=2)),
     sec("Hold focus on demand", p("AE-L/AF-L locks focus and exposure while held. It can be reassigned in Custom Setting f2 "
                                   f"{m('Custom controls (shooting)')}, for example to AF-ON for back-button focus.")))

card(2, "AF-Area & Subject Detection",
     lead("AF-area mode decides where in the frame the camera looks. Subject detection decides what it looks for."),
     sec("AF-area modes", table([
         ["Pinpoint", "The smallest point. AF-S only. Macro and precise still work."],
         ["Single-point", "One point that you place. Landscapes, static subjects."],
         ["Dynamic-area S/M/L", "Your point plus helpers around it. AF-C or AF-A. Erratic subjects."],
         ["Wide-area S/L", "A box. The camera picks within it and finds eyes inside it."],
         ["Wide-area C1/C2", "A box whose size and shape you define."],
         ["3D-tracking", "Locks on and follows across the frame. AF-C or AF-A. Sport, pets."],
         ["Auto-area", "The camera chooses from the whole frame."],
     ])),
     sec("Subject detection options", p("Auto · People · Animal · Birds · Vehicle · Airplanes · Off. "
                                         "Leave it on Auto unless it grabs the wrong thing, then name the subject.")),
     sec("Which to pick", boxes([
         ("People and pets", "AF-C + Wide-area L + detection on. Put the box over them and the camera finds the eye."),
         ("Fast action", "AF-C + 3D-tracking. Start with the point on the subject, hold half-press, recompose freely."),
         ("Static scenes", "AF-S + Single-point. Put the point exactly where you want sharpness."),
     ])),
     tip("If it hunts", "Low contrast and dim light defeat autofocus. Aim at an edge or a contrasty detail at the same distance."))

card(2, "Depth of Field",
     lead("The zone that looks sharp, in front of and behind the point you focus on."),
     fig(svg_dof(), "26em"),
     sec("Four ways to blur the background more", table([
         ["Wider aperture", "f/2 instead of f/8."],
         ["Longer focal length", "35mm blurs more than 24mm at the same framing."],
         ["Closer to the subject", "Halving the distance has a large effect."],
         ["Background further away", "Move the subject away from the wall or hedge."],
     ])),
     p("Reverse all four for more depth: stop down, go wider, step back."),
     sec("How thin is it? Your 35mm, subject at 1.5 m", boxes([
         ("f/1.7", "About 12 cm sharp. Eyes yes, ears soft."),
         ("f/4", "About 30 cm. A whole head and shoulders."),
         ("f/8", "About 60 cm. Two people, one behind the other."),
     ])),
     tip("Landscapes", "Use f/8 to f/11 and focus roughly a third of the way into the scene, not on the horizon. "
         "Zoom in on playback to check both the foreground and the distance."))

card(2, "Focal Length & DX Crop",
     split(svg_crop(),
           lead("The DX sensor is smaller than full frame, so it sees the central part of the lens's view."),
           p("Multiply by <b>1.5</b> to compare with full-frame figures in guides and reviews."), w="14em"),
     sec("Your lenses", table([
         ["16mm", "24mm", "Zoom, wide end. Landscapes, architecture, interiors."],
         ["24mm f/1.7", "36mm", "Street, travel, environmental portraits, night."],
         ["35mm f/1.7", "52mm", "Natural perspective. Portraits, close-ups, everyday."],
         ["50mm", "75mm", "Zoom, long end. Tighter portraits and details in good light."],
     ], head=["On the lens", "Looks like", "Good for"])),
     sec("What your kit does not cover", table([
         ["Wider than 16mm", "Very tight interiors, sweeping skies."],
         ["Longer than 50mm", "Wildlife, birds, field sport, distant candids."],
         ["Fast and long", "Blurred-background portraits from a distance."],
     ])),
     boxes([
         ("Wide exaggerates", "Near things look big, far things small. Get close to a foreground. Keep faces away from the edges."),
         ("Long compresses", "Backgrounds look larger and closer. Flattering for faces, and it isolates a subject."),
     ], cols=2),
     tip("Zoom with your feet too", "Zooming changes the crop. Walking changes the relationship between subject and background. Decide the distance first, then the focal length."))

card(2, "Why Is It Blurry?",
     lead("Zoom in on the photo in playback. The kind of blur tells you the fix."),
     table([
         ["Everything smeared the same way", "Camera shake", "Faster shutter (1 ÷ focal length × 1.5), brace your elbows. VR on with the zoom."],
         ["Subject smeared, background sharp", "Subject movement", "Faster shutter: 1/500 or more. Raise ISO to pay for it."],
         ["Something else is sharp instead", "Missed focus", "Smaller AF area on the subject, or subject detection. AF-C if they move."],
         ["Only a thin slice is sharp", "Too little depth", "Stop down to f/5.6 or f/8, or step back."],
         ["Soft and grainy all over", "High ISO", "More light, wider aperture, or a slower shutter on a tripod."],
         ["Soft all over at f/16 or f/22", "Diffraction", "Open up to f/8 or f/11."],
         ["Hazy, low contrast", "Dirty or fogged lens", "Clean the front element. Use the hood against stray sun."],
     ], head=["What you see", "Cause", "Fix"], wrap=True),
     sec("Before an important shot", steps([
         "Shutter speed fast enough for the lens and the subject?",
         "Focus point on the thing that matters, usually the nearest eye?",
         "Enough depth of field for everyone in the frame?",
         "Take two or three frames. One is usually sharper.",
     ])),
     tip("On a tripod", "Use the 2 s self-timer so pressing the button does not shake the camera."))

# ===== Deck 3: Composition & Light =====
card(3, "Rule of Thirds & Balance",
     split(svg_thirds(),
           lead("Divide the frame into thirds. Put the important things on the lines or where they cross."),
           p("Off-centre subjects give the eye somewhere to travel."), w="15em"),
     sec("Use it", table([
         ["Horizon", "On the upper or lower line, never through the middle by default. More sky if the sky is the interest."],
         ["Eyes", "On the upper line in a portrait."],
         ["Space to move", "Leave room in front of a subject that is looking or moving somewhere."],
         ["Verticals", "A tree, person or tower on a vertical line, not dead centre."],
     ], wrap=True)),
     sec("Balance", p("A strong subject on one side wants something smaller on the other: a cloud, a boat, a shadow. "
                      "Bright, sharp, colourful and human elements carry the most visual weight.")),
     boxes([
         ("Break it on purpose", "Centre the subject for symmetry, reflections, and head-on architecture."),
         ("On the Z50II", "Turn on the framing grid in Custom Settings group d (Shooting/display) to see the lines as you shoot."),
     ], cols=2),
     tip("Level", "A tilted horizon spoils an otherwise good frame. The virtual horizon is one of the DISP displays."))

card(3, "Lines & Framing",
     lead("Lines steer the eye through a photograph. Frames hold it there."),
     fig(svg_lines(), "26em"),
     sec("Lines", table([
         ["Leading", "Roads, paths, fences, rivers. Start them near a bottom corner and end them at the subject."],
         ["Diagonal", "Energy and movement. Tilt your position, not the horizon."],
         ["Horizontal", "Calm and stability. Keep them level."],
         ["Vertical", "Height and strength. Try turning the camera upright."],
         ["Curves", "An S-shaped path or shoreline slows the eye down pleasantly."],
     ])),
     sec("Framing", p("Shoot through something: a doorway, an arch, overhanging branches, a window, a gap in a crowd. "
                      "A dark or blurred frame around a brighter subject adds depth and hides a dull sky.")),
     boxes([
         ("Triangles", "Three points of interest, or three faces at different heights, make a group feel stable."),
         ("Repetition", "A row of arches, posts or windows makes a pattern. One element that breaks it becomes the subject."),
     ], cols=2),
     tip("Check", "Follow the lines with your eye before you shoot. If they lead out of the frame, move."))

card(3, "Simplify & Perspective",
     lead("Most weak photos have too much in them. Decide what the picture is about, then remove the rest."),
     sec("Simplify", table([
         ["Fill the frame", "Step closer or zoom in until the subject dominates."],
         ["Background first", "Look behind the subject before you look at it. Move sideways to clear poles, signs and bright patches."],
         ["Check the edges", "Run your eye round the border for half-cut objects and stray limbs."],
         ["Negative space", "Plain sky, wall or water around a small subject gives it room and mood."],
         ["One idea", "If two things compete, take two photos."],
     ], wrap=True)),
     sec("Change your viewpoint", boxes([
         ("Get low", "Child or pet eye level. Low angles make subjects look bigger and clear the background into sky."),
         ("Get high", "Shows pattern and layout. Good for food, crowds, markets."),
         ("Get close", "A wide lens near a foreground object gives depth to a landscape."),
     ])),
     sec("Colour", p("Opposites stand out: orange against blue, red against green. A small patch of warm colour in a cool scene draws the eye first.")),
     tip("Habit", "After the obvious shot, take one from lower, one from closer, and one upright. One of them is usually better."))

card(3, "Natural Light",
     split(svg_light(),
           lead("Where the light comes from matters more than how much there is."),
           table([
               ["Front", "Even and safe, but flat."],
               ["Side", "Shows texture and shape."],
               ["Back", "Glowing edges or silhouettes."],
           ]), w="15em"),
     sec("By time and weather", table([
         ["Golden hour", "The hour after sunrise and before sunset. Warm, low and soft. Best for almost everything."],
         ["Blue hour", "Twenty to forty minutes after sunset. Cityscapes with lit windows."],
         ["Overcast", "A giant softbox. Flattering for portraits. Keep the white sky out of frame."],
         ["Midday sun", "Hard shadows, squinting. Move people into open shade, or put the sun behind them."],
     ], wrap=True)),
     sec("Backlight", boxes([
         ("Keep the face", "Add +1 to +1.5 compensation, or spot meter on the face. The background goes bright."),
         ("Make a silhouette", "Dial −1 to −2 and expose for the sky. Choose a clear outline."),
     ], cols=2)),
     tip("Indoors", "Turn off the room lights and use a window. Put the subject side-on to it, about a metre away. "
         "A white card or sheet on the shadow side lifts the dark half of the face."))

card(3, "Low Light & Flash",
     lead("When light runs short, spend your options in this order. Each one costs something."),
     steps([
         "<b>Fit a prime</b> and open to f/1.7: two to four stops more light than the zoom. Cost: less depth of field.",
         "<b>Slow the shutter</b> to the hand-held limit: 1/60 for people. The primes have no VR, so not much slower.",
         "<b>Raise ISO</b>, or let Auto ISO climb to 6400 or 12,800. Cost: noise.",
         "<b>Support the camera</b>: tripod, wall, table. Then ISO can come back down for still scenes.",
         "<b>Add light</b>: a lamp, a window, or flash.",
     ]),
     sec("Built-in flash", table([
         ["Raise it", "Slide the flash pop-up control. It will not fire in silent mode."],
         ["Reach", "Guide number 7 (m, ISO 100). Useful to about 2 to 4 m, not across a hall."],
         ["Sync speed", "1/200 s or slower."],
         ["Fill flash", "Daytime, backlit faces: lifts the shadows."],
         ["Slow sync", "Flash for the person plus a long exposure for the background. Hold steady."],
         ["Rear-curtain", "Flash fires at the end, so motion trails sit behind the subject."],
         ["Red-eye reduction", "Pre-flash shrinks pupils. Warn people it fires twice."],
     ])),
     tip("Softer flash", "Flash compensation runs from −3 to +1 EV. Try −1 for fill so it lifts shadows without looking lit. "
         "Flash mode and compensation are in the <i>i</i> menu."))

# ===== Deck 4: Shooting Recipes =====
def recipe(rows): return sec("Settings", table(rows))

card(4, "Portrait",
     recipe([
         ["Mode", "A, with Auto ISO (max 6400)"],
         ["Aperture", "f/1.7 to f/2.8 on the 35mm. Stop down to f/2.8 if only one eye is sharp."],
         ["Shutter", "1/125 or faster. 1/250 for children."],
         ["Focus", "AF-C, Wide-area L, subject detection: People. Check it has found the eye."],
         ["Metering", "Matrix. Add +0.3 to +0.7 for fair skin or bright backgrounds."],
         ["Picture Control", "Portrait or Rich Tone Portrait"],
         ["Lens", "35mm f/1.7 first. 24mm to include surroundings. Zoom at 50mm for a tighter face in good light."],
     ]),
     sec("Make it work", steps([
         "Find the light first: open shade, a window, or the sun low behind them.",
         "Move the subject well away from the background.",
         "Focus on the eye nearest the camera.",
         "Shoot at their eye level, or a little above for adults.",
         "Keep talking. Take a burst when they laugh.",
     ])),
     boxes([
         ("Groups", "f/5.6 to f/8 so both rows are sharp. Heads at different heights. Take five frames for blinks."),
         ("Posing basics", "Turn the body slightly away, face back to camera. Weight on the back foot. Give hands something to do."),
     ], cols=2))

card(4, "Landscape",
     recipe([
         ["Mode", "A"],
         ["Aperture", "f/8 to f/11"],
         ["Lens", "16–50mm at the wide end, or the 24mm for extra sharpness."],
         ["ISO", "100 on a tripod (Auto ISO off). Hand-held: Auto ISO."],
         ["Focus", "AF-S, Single-point, about a third of the way into the scene."],
         ["Release", "2 s self-timer on a tripod."],
         ["Picture Control", "Landscape, or Standard if shooting RAW."],
         ["Quality", "RAW, or RAW + JPEG, for the sky and shadows."],
     ]),
     sec("Make it work", steps([
         "Go at golden hour or blue hour. Midday light is flat.",
         "Put something in the foreground: rocks, flowers, a path.",
         "Horizon on a third, and level. Use the virtual horizon display.",
         "Check the histogram. Protect the sky with − compensation.",
         "Zoom in on playback: foreground and distance both sharp?",
     ])),
     boxes([
         ("High contrast", "Bracket three frames at −2, 0 and +2 EV and blend later, or expose for the sky and lift shadows in RAW."),
         ("Moving water", "1/4 to 2 s on a tripod for silk. A neutral density filter makes that possible in daylight."),
     ], cols=2))

card(4, "Action & Wildlife",
     recipe([
         ["Mode", "M with Auto ISO (max 12,800), or S"],
         ["Shutter", "1/1000. 1/2000 for birds in flight. 1/500 for children and pets."],
         ["Aperture", "Widest available"],
         ["Focus", "AF-C with 3D-tracking, or Wide-area L"],
         ["Detection", "Animal, Birds or Vehicle to match. People for sport."],
         ["Release", "Continuous H (extended): up to 11 fps"],
         ["Lens", "Zoom at 50mm in daylight. 35mm f/1.7 indoors or at dusk."],
     ]),
     sec("Make it work", steps([
         "With 50mm as your longest reach, get close: touchline, garden, park.",
         "Get down to the subject's eye level.",
         "Start tracking early and shoot short bursts through the peak.",
         "Leave space in front of the subject to move into.",
         "Watch the background: a step sideways can clean it up.",
     ])),
     boxes([
         ("Pre-Release Capture", "In C15 or C30 the camera saves frames from before you fully press. For take-offs and jumps. JPEG only; set in Custom Setting d3."),
         ("Panning", "Mode S at 1/30 to 1/60. Swing smoothly with the subject and keep swinging after the shot. The background streaks."),
     ], cols=2))

card(4, "Night & Long Exposure",
     recipe([
         ["Support", "Tripod. 2 s self-timer."],
         ["Mode", "M, Auto ISO off"],
         ["ISO", "100 to 400 for cityscapes and trails"],
         ["Aperture", "f/8 to f/11. Smaller apertures make sunstars from lamps."],
         ["Shutter", "1 to 30 s. Adjust until the histogram looks right."],
         ["Focus", "AF-S on a bright, distant light, then switch to MF to hold it."],
         ["Quality", "RAW. Night colour needs adjusting afterwards."],
     ]),
     sec("Starting points", table([
         ["City at blue hour", "f/8 · 4 to 10 s · ISO 100"],
         ["Car light trails", "f/11 · 10 to 30 s · ISO 100"],
         ["Fireworks", "f/8 · 2 to 6 s · ISO 100, MF at distance"],
         ["Stars as points", "24mm at f/1.7 · 10 to 12 s · ISO 1600 to 3200"],
         ["Hand-held street", "24mm or 35mm at f/1.7 · 1/60 · Auto ISO to 12,800"],
     ])),
     boxes([
         ("Star rule for DX", "Longest shutter before stars trail is roughly 300 ÷ focal length. 24mm: about 12 s. 16mm: about 20 s."),
         ("Longer than 30 s", "Custom Setting d7 extends timed speeds in M to 900 s. Or use Time: one press opens, one closes."),
     ], cols=2),
     tip("Meter by eye", "The meter is easily fooled at night. Shoot, check the histogram, adjust the shutter, repeat."))

card(4, "Close-up & Food",
     recipe([
         ["Lens", "35mm f/1.7. It is a close-focus (MC) lens, built for this."],
         ["Mode", "A, or M on a tripod"],
         ["Aperture", "f/5.6 to f/11. Depth of field is millimetres at close range."],
         ["Shutter", "1/250 hand-held, or any speed on a tripod with the self-timer."],
         ["ISO", "Auto hand-held. 100 on a tripod."],
         ["Focus", "AF-S with Pinpoint, or MF with the view magnified."],
         ["White balance", "Preset manual or a fixed setting, so a series matches."],
     ]),
     sec("Close-up", steps([
         "Find the lens's closest focus distance, then work just outside it.",
         "Keep the sensor parallel to the subject to make the most of thin depth.",
         "In MF, rock gently back and forth and shoot as it snaps sharp.",
         "Shade the subject from direct sun. Soft light shows detail.",
         "Outdoors, wind is the enemy: raise the shutter speed or shield the plant.",
     ])),
     sec("Food", boxes([
         ("Light", "One window, from the side or behind the plate. Room lights off. White card opposite to fill."),
         ("Angle", "Overhead for flat dishes and spreads. 45° for bowls and plates. Low for stacks and drinks."),
         ("Styling", "Wipe the rim. Odd numbers. Leave some empty table. Shoot quickly, before it wilts."),
     ])),
     tip("Scene modes", "SCN includes Close up and Food if you want the camera to set it up."))

card(4, "U1–U3 Presets",
     lead("The three user positions on the mode dial recall a complete setup in one turn. Three suggestions:"),
     table([
         ["Mode", "A", "M", "A"],
         ["Aperture", "f/5.6", "Widest", "f/8"],
         ["Shutter", "Camera sets", "1/1000", "Camera sets"],
         ["ISO", "Auto, max 6400", "Auto, max 12,800", "100, Auto off"],
         ["Focus mode", "AF-C", "AF-C", "AF-S"],
         ["AF-area", "Wide-area L", "3D-tracking", "Single-point"],
         ["Detection", "Auto", "Auto", "Off"],
         ["Release", "Single", "Cont. H (ext.)", "Self-timer 2 s"],
         ["Quality", "RAW + JPEG", "JPEG or RAW", "RAW"],
     ], head=["", "U1 Everyday", "U2 Action", "U3 Tripod"]),
     sec("Save a preset", steps([
         "Turn the mode dial to the mode you want as the base (A, S, M or P).",
         "Set everything the way you want it: exposure, focus, release, menus.",
         f"Setup menu → {m('Save user settings')} → {m('Save to U1')} (or U2, U3) → {m('Save settings')}.",
     ])),
     boxes([
         ("A built-in reset", "Turning the dial away and back to U1 restores what you saved, undoing any changes you made while shooting."),
         ("Start again", f"Setup menu → {m('Reset user settings')} returns a position to defaults."),
     ], cols=2),
     tip("Label them", "Write your three presets on the back of this card. It is easy to forget which is which."))
