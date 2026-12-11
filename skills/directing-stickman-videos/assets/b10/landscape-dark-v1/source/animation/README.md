# V18 Animation Source Files

Preserves V17 cool-white body while enhancing the tight pale-cyan contour glow. Two-layer glow blur radii are 10 and 4 character-coordinate units, night intensities 0.16 and 0.38, retaining 70% glow intensity during daytime. Body color and brightness remain unchanged.

`python3 -B render.py` renders a silent 16s, 1080 × 1920, 60 fps cut. The parent `build_video.py` composites the preserved original audio track.

`python3 -B render.py --frame 15.9 --output ending.png` outputs a still frame. See assets/fonts/OFL-Poppins.txt for font license.
