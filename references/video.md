# Find the location in video

Choose frames that show where a public scene is. A clear sign in one frame and a wider view of the surrounding buildings in another can be more useful together than either alone.

## Choose frames

- Start with the requested scene. Inspect the widest view, the clearest name or marker and a second angle on the place.
- Follow a fixed feature through a pan. Use a sign and a distant building together only when the footage connects them. At a cut, start a separate candidate set unless the new view shares distinctive fixed geometry.
- Pause before and after an overlay. A map inset might refer to a different place. Use only the area actually visible in both images for a comparison.
- For a reflected or reversed image, check legible physical text and an asymmetric feature before reading directions. A mirror can reverse just one part of the scene.
- Spoken place names and captions can suggest spellings. Confirm the depicted place from visible features and another view.
- Use the [location matching procedure](location-matching.md) for each distinct scene. When the same site appears from multiple angles, return a single place.

## Optional local frame selection

With Python 3.9+ and FFmpeg available, run the following from the skill folder on an authorized, self-contained video. Use an isolated decoder for untrusted material.

```sh
python3 scripts/location_frames.py --interval 0.5 -- /path/to/scene.mp4
```

Open the original at the values in `review_times_s` to look for clear location clues. The times are in seconds relative to the first decoded frame. They include regular samples, both ends and points near large visual changes. A fast pan can trigger several changes and a small sign can go unnoticed. Check promising regions at full resolution. Without the helper, step through the relevant shot in a local player.
