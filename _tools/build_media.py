"""Make every picture, film and font of the site from the source material.

    python3 _tools/build_media.py [shots|stills|films|font|icons]

Needs Pillow with WebP and AVIF, ffmpeg, and fonttools with brotli for the font.
A capture that is not there is skipped, and build.py leaves its place out until it exists.
"""
import os
import subprocess
import sys

from PIL import Image

SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SHOTS = os.path.expanduser(os.environ.get("SHOTS", "~/Developer/WeatherSwirl-Website-material"))
CLIPS = os.path.expanduser(os.environ.get("CLIPS", "~/Developer/WeatherJobs/WeatherJobs/Resources/Clips"))
ICON = os.path.expanduser(os.environ.get("ICON", "~/Developer/WeatherJobs/WeatherJobs/Assets.xcassets/AppIcon.appiconset/icon-1024.png"))
FONT = os.environ.get("FONT", "MonaSans[wdth,wght].ttf")

# Site name: capture. A clean new capture replaces its file name here.
CAPTURES = {
    "en-map-rain": "en-map-hurricane-rain", "en-map-radar": "en-map-hurricane-radar",
    "en-map-temperature": "en-map-hurricane-temperature", "en-map-wind": "en-map-hurricane-wind",
    "en-storms": "en-frost-hurricane-rain", "en-frost": "en-frost-clearNight-rain", "en-wind": "en-wind-clear-rain",
    "ro-map-rain": "ro-map-hurricane-rain", "ro-map-temperature": "ro-map-hurricane-temperature",
    "ro-frost": "ro-frost-clearNight-rain",
}
SHOT_WIDTHS = (360, 760)


def save(image, name, widths, quality=(56, 80)):
    for width in widths:
        small = image.resize((width, round(image.height * width / image.width)), Image.LANCZOS)
        small.save(f"{SITE}/img/{name}-{width}.avif", quality=quality[0], speed=4)
        small.save(f"{SITE}/img/{name}-{width}.webp", quality=quality[1], method=6)


def shots():
    for name, source in CAPTURES.items():
        path = f"{SHOTS}/{source}.png"
        if os.path.exists(path):
            save(Image.open(path).convert("RGB"), f"shot-{name}", SHOT_WIDTHS)
        else:
            print("no capture yet:", source)


def stills():
    def still(clip, box=None):
        image = Image.open(f"{CLIPS}/{clip}.jpg").convert("RGB")
        return image.crop(box) if box else image

    save(still("storm"), "storm-tall", (640, 860), (30, 58))
    save(still("storm", (0, 464, 1320, 2297)), "storm-wide", (1080,), (44, 70))
    save(still("topicCold"), "frost", (640,), (44, 70))
    save(still("topicWind"), "wind", (640,), (44, 70))
    save(still("topicRain"), "rain", (640,), (44, 70))
    save(still("night", (0, 0, 1320, 1500)), "night", (720, 1320), (40, 66))


def films():
    def film(name, filters, crf):
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{CLIPS}/storm.mp4", "-an", "-vf", filters, "-c:v", "libx264",
                        "-preset", "slow", "-crf", str(crf), "-pix_fmt", "yuv420p", "-g", "15", "-movflags", "+faststart",
                        f"{SITE}/media/{name}.mp4"], check=True)

    # A key frame every half second, so the slider can move through the film.
    film("storm-tall", "fps=24,scale=600:-2:flags=lanczos", 33)
    film("storm-wide", "fps=24,crop=1320:1833:0:464,scale=1080:-2:flags=lanczos", 33)


def font():
    from fontTools import subset
    from fontTools.ttLib import TTFont
    from fontTools.varLib import instancer

    face = instancer.instantiateVariableFont(TTFont(FONT), {"wdth": (100, 125), "wght": (400, 800)})
    options = subset.Options()
    options.flavor = "woff2"
    options.layout_features = ["kern", "liga", "mark", "mkmk", "ccmp", "locl"]
    cutter = subset.Subsetter(options)
    cutter.populate(unicodes=[*range(0x20, 0x7F), *range(0xA0, 0x100), 0x102, 0x103, *range(0x218, 0x21C),
                              0x2011, 0x2018, 0x2019, 0x201C, 0x201D, 0x201E, 0x2026, 0x2122])
    cutter.subset(face)
    face.flavor = "woff2"
    face.save(f"{SITE}/fonts/mona-sans.woff2")


def icons():
    icon = Image.open(ICON).convert("RGB")
    save(icon, "icon", (64, 128, 256), (60, 84))
    icon.resize((180, 180), Image.LANCZOS).save(f"{SITE}/apple-touch-icon.png", optimize=True)
    icon.resize((512, 512), Image.LANCZOS).save(f"{SITE}/img/icon-512.png", optimize=True)
    for size in (16, 32):
        icon.resize((size, size), Image.LANCZOS).save(f"{SITE}/favicon-{size}.png", optimize=True)
    icon.save(f"{SITE}/favicon.ico", sizes=[(16, 16), (32, 32), (48, 48)])


if __name__ == "__main__":
    parts = {"shots": shots, "stills": stills, "films": films, "font": font, "icons": icons}
    for part in sys.argv[1:] or parts:
        parts[part]()
