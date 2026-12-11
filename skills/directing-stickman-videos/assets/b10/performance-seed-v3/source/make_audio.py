#!/usr/bin/env python3
"""V2 local Foley patch. Reuse the approved V1 score and ambience bit for bit.

Only two small foot landings and a gentle live-leaf touch are synthesized.
This script never recomposes, normalizes or limits the original music.
"""
from pathlib import Path
import hashlib
import json
import subprocess

import numpy as np
from scipy import signal
from scipy.io import wavfile

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/'audio'
BASE = OUT/'basis'
SR, N = 48000, 864000
RNG = np.random.default_rng(202611150935)
EXPECTED = {
    'music.wav': '4cddd017b5f58bf5a51a021029ac1aff0a2f1a881b3253d490627710804e3805',
    'ambience.wav': 'cd65d278ea7aed7091122c00395809d0c50fe8b4cc840766876e1cb0304fa84d',
    'effects-v1.wav': '558086cec3f3409243c3f3f162bc6d4313f927321f1493365cdd9ba5fa958c08',
    'mix-v1.wav': '7794c969b4efffb0f5e80bf6b0f208084f0ff68f57b554413afa5a6bb22b3920',
}
NEW_EVENTS = [
    dict(name='small forward step lands', start_seconds=3.35, duration_seconds=.18,
         material='soft foot contact on terracotta balcony tile', gain=.115, pan=-.17,
         narrative='farfoot swings from 2.76s; landing at 3.35s'),
    dict(name='small return step lands', start_seconds=10.48, duration_seconds=.17,
         material='soft foot contact on terracotta balcony tile', gain=.100, pan=-.20,
         narrative='return step begins 10.05s; landing at 10.48s'),
    dict(name='fingertip gently touches live leaf', start_seconds=14.65, duration_seconds=.19,
         material='soft fresh-leaf and skin friction, not dry crunch', gain=.046, pan=.20,
         narrative='touch at 14.65s, release at 15.12s; no invented release click'),
]


def digest(path):
    digest = hashlib.sha256()
    with path.open('rb') as stream:
        for block in iter(lambda: stream.read(256 * 1024), b''):
            digest.update(block)
    return digest.hexdigest()


def load(path):
    sr, audio = wavfile.read(path)
    assert sr == SR and audio.shape == (N, 2), str(path)
    assert np.isfinite(audio).all(), str(path)
    return audio.astype(np.float64)


def noise(duration, low, high):
    sos = signal.butter(2,[low,high],btype='bandpass',fs=SR,output='sos')
    return signal.sosfilt(sos,RNG.normal(size=round(duration*SR)))


def fade(audio, attack=.002, release=.04):
    audio = audio.copy()
    a,r = round(attack*SR), round(release*SR)
    audio[:a] *= np.sin(np.linspace(0,np.pi/2,a))**2
    audio[-r:] *= np.cos(np.linspace(0,np.pi/2,r))**2
    return audio


def foot(duration, variant):
    t = np.arange(round(duration*SR))/SR
    # Small soft landing, not a hard shoe heel or a heavy stomp.
    body = (.66*np.sin(2*np.pi*(137+variant*9)*t)*np.exp(-37*t)
            + .19*np.sin(2*np.pi*(326+variant*13)*t)*np.exp(-65*t))
    contact = noise(duration,160,2850)*np.exp(-68*t)*.34
    sole = noise(duration,480,2600)*np.exp(-45*t)*.10
    return fade(body+contact+sole,.0012,.055)


def leaf(duration):
    t = np.arange(round(duration*SR))/SR
    # A smooth, short friction gesture. No brittle crack, glitter or magic pop.
    motion = np.sin(np.pi*t/duration)**1.7
    texture = noise(duration,850,4700)
    return fade(texture*motion*(.34+.11*np.sin(2*np.pi*21*t)**2),.013,.045)


def add(bus, mono, at, gain, pan):
    start = round(at*SR)
    angle = (pan+1)*np.pi/4
    bus[start:start+len(mono),0] += mono*gain*np.cos(angle)
    bus[start:start+len(mono),1] += mono*gain*np.sin(angle)


def measure(path):
    p = subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',str(path),'-vn',
        '-af','loudnorm=I=-16:TP=-2:LRA=9:print_format=json','-f','null','-'],
        capture_output=True,text=True,check=True)
    start = p.stderr.rfind('{')
    raw = json.loads(p.stderr[start:p.stderr.find('}',start)+1])
    return dict(integrated_lufs=float(raw['input_i']),true_peak_dbtp=float(raw['input_tp']),
        loudness_range_lu=float(raw['input_lra']),raw=raw,
        method='FFmpeg loudnorm input analysis, not normalized output')


def file_record(path):
    sr,a = wavfile.read(path)
    return dict(sha256=digest(path),frames=len(a),sample_rate=sr,channels=a.shape[1],
        duration_seconds=len(a)/sr,pcm_format=str(a.dtype),
        sample_peak_dbfs=float(20*np.log10(max(1e-12,np.max(abs(a))))))


def build():
    for name, expected in EXPECTED.items():
        path = BASE/name if name.endswith('-v1.wav') else OUT/name
        assert digest(path) == expected, f'Immutable V1 audio mismatch: {path}'
    music,ambience = load(OUT/'music.wav'),load(OUT/'ambience.wav')
    original_effects,original_mix = load(BASE/'effects-v1.wav'),load(BASE/'mix-v1.wav')
    additions = np.zeros((N,2),dtype=np.float64)
    for i,event in enumerate(NEW_EVENTS):
        sound = foot(event['duration_seconds'],i) if i < 2 else leaf(event['duration_seconds'])
        add(additions,sound,event['start_seconds'],event['gain'],event['pan'])
    # A single restrained balcony wall reflection; no long interior reverberation.
    direct = additions.copy()
    delay = round(.031*SR)
    additions[delay:,0] += direct[:-delay,1]*.025
    additions[delay:,1] += direct[:-delay,0]*.025
    wavfile.write(OUT/'effects-v2-additions.wav',SR,additions.astype(np.float32))
    wavfile.write(OUT/'effects.wav',SR,(original_effects+additions).astype(np.float32))
    # Patch the actual V1 mix, preserving all original samples outside new cues.
    wavfile.write(OUT/'mix.wav',SR,(original_mix+additions).astype(np.float32))
    mix = load(OUT/'mix.wav')
    effects = load(OUT/'effects.wav')
    patch = load(OUT/'effects-v2-additions.wav')
    measured = measure(OUT/'mix.wav')
    assert -17 <= measured['integrated_lufs'] <= -15, measured
    assert measured['true_peak_dbtp'] <= -2, measured
    mask = np.zeros(N,dtype=bool)
    for event in NEW_EVENTS:
        a = round(event['start_seconds']*SR)
        b = a+round(event['duration_seconds']*SR)+delay
        mask[a:b] = True
    records = {name:file_record(OUT/name) for name in
        ['music.wav','effects.wav','ambience.wav','effects-v2-additions.wav','mix.wav']}
    verification = dict(status='WAV_technical_checks_only',
        music_sha256_unchanged=digest(OUT/'music.wav')==EXPECTED['music.wav'],
        ambience_sha256_unchanged=digest(OUT/'ambience.wav')==EXPECTED['ambience.wav'],
        original_effects_unchanged_outside_new_windows=bool(np.array_equal(effects[~mask],original_effects[~mask])),
        original_mix_unchanged_outside_new_windows=bool(np.array_equal(mix[~mask],original_mix[~mask])),
        full_duration_seconds=N/SR,all_files_48khz_stereo=True,
        no_sample_clipping=all(r['sample_peak_dbfs'] < 0 for r in records.values()),
        maximum_stem_sum_error=float(np.max(abs(mix-music-effects-ambience))),
        maximum_patch_addition_error=float(np.max(abs(mix-original_mix-patch))),
        measured_cue_onsets=[], final_encoded_listening='not_checked',
        final_encoded_audio_measurement='not_checked; root will mux and measure AAC',
        limitation='Sample-level measurements cannot establish perceived audibility or actual listening quality.')
    for event in NEW_EVENTS:
        a = round(event['start_seconds']*SR)
        block = np.max(abs(patch[a:a+round(.05*SR)]),axis=1)
        first = int(np.flatnonzero(block>1e-7)[0])
        verification['measured_cue_onsets'].append(dict(
            name=event['name'],timeline_seconds=event['start_seconds'],
            first_sample_above_1e_7_seconds=(a+first)/SR,
            offset_ms=first/SR*1000))
    assert verification['music_sha256_unchanged'] and verification['ambience_sha256_unchanged']
    assert verification['original_effects_unchanged_outside_new_windows']
    assert verification['original_mix_unchanged_outside_new_windows']
    (OUT/'verification.json').write_text(json.dumps(verification,indent=2)+'\n')
    measurements = dict(status='WAV_measured_final_listening_not_checked',
        final_measurement=measured,target=dict(lufs_range=[-17,-15],true_peak_max_dbtp=-2),
        processing='Additive local Foley patch only; original music/ambience unchanged; no gain, limiter or normalization',
        original_common_master_gain_db=11.18,additional_v2_master_gain_db=0,
        stem_sum_max_absolute_error=verification['maximum_stem_sum_error'],
        final_encoded_audio_listening='not_checked',files=records)
    (OUT/'measurements.json').write_text(json.dumps(measurements,indent=2)+'\n')
    manifest = json.loads((BASE/'cue-manifest-v1.json').read_text())
    manifest['version'] = 'V2 local motion Foley patch'
    manifest['timing_authority'] = 'Root-approved V2 action timings: forward landing 3.35s, return landing 10.48s, leaf touch 14.65s; original contact times unchanged.'
    manifest['timeline_sha256'] = digest(ROOT/'timeline.json')
    for event in NEW_EVENTS:
        manifest['events'].append(dict(start_seconds=event['start_seconds'],
            end_seconds=event['start_seconds']+event['duration_seconds'],
            name=event['name'],layer='Foley V2 addition',material=event['material'],
            synchronization=event['narrative'],synthesis_gain=event['gain'],pan=event['pan'],
            source='Original local V2 procedural synthesis; 31ms reflection at -32dB'))
    manifest['review_state'] = 'local_patch_measured_not_sensory_checked'
    (OUT/'cue-manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
    sources = json.loads((BASE/'audio-sources-v1.json').read_text())
    sources['version'] = 'V2-local-motion-foley-patch'
    sources['original_synthesis_source'] = sources['synthesis_source']
    sources['original_synthesis_source']['archived_path'] = 'audio/basis/make_audio_v1.py'
    sources['synthesis_source'] = dict(path='source/make_audio.py',sha256=digest(Path(__file__)),
        deterministic_seed=202611150935,type='additive local patch, no music recomposition')
    sources['timeline'] = dict(path='timeline.json',sha256=digest(ROOT/'timeline.json'))
    sources['v2_changes'] = NEW_EVENTS
    sources['immutable_v1_audio_hashes'] = EXPECTED
    sources['retained_v1_events'] = 'All existing score, ambience and Foley timing/content retained; add only three new motion events.'
    sources['files'] = records
    sources['rights']['basis'] += ' V2 additions are newly synthesized from filtered noise and sinusoidal modes, with no external recordings.'
    sources['verification_path'] = 'audio/verification.json'
    sources['change_summary_path'] = 'audio/change-summary.md'
    sources['final_listening'] = 'not_checked'
    (ROOT/'audio-sources.json').write_text(json.dumps(sources,indent=2,ensure_ascii=False)+'\n')
    summary = f'''# V2 Local Audio Update

- Original score `music.wav` and ambience `ambience.wav` are reused bit-for-bit by file SHA-256 without re-synthesis, gain adjustment, limiting, or normalization.
- Only three additions: small forward step landing at 3.35s, return step landing at 10.48s, and gentle fingertip leaf touch at 14.65s. Footsteps are light contacts on terracotta balcony tiles and the leaf touch is soft fresh-leaf friction—no hard heels, heavy stomps, electronic clicks, or magic pops.
- Leg-swing starts at 2.76/10.05s add no extra sound; leaf release at 15.12s adds no fake contact sound. Original seed drop, soil press, paper packet, can grip, can lift, 7.40–8.92s water pour, and 9.75s can set-down are all retained.
- Added full-length stem `effects-v2-additions.wav`, summed with original SFX to produce `effects.wav`; `mix.wav` is the original mix plus local additions. Outside the new event windows, original SFX and mix samples are bit-exact unchanged.
- Final WAV: **{measured['integrated_lufs']:.2f} LUFS / {measured['true_peak_dbtp']:.2f} dBTP**; 18 seconds, 48 kHz stereo. Stem summation error of {verification['maximum_stem_sum_error']:.3g} is floating-point rounding.
- Historical V1 original SFX, original mix, source code, cues, and reports are preserved in `audio/basis/` to avoid treating older encoded measurements as V2 proof. No video rendering or muxing was performed here.
- These are local synthesis, hashes, and objective measurements; actual perceived listening and final AAC listening remain **not_checked**, with no listening pass claimed. Everything is local, unuploaded, and unpublished.
'''
    (OUT/'change-summary.md').write_text(summary)
    contract = ('''# V2 Audio Contract

The original music, ambience, and all original contact sounds continue to be reused. Two small foot-landing steps and one gentle leaf touch are added, strictly derived from confirmed V2 action nodes without inventing sounds for leg swings, captions, or finger releases. The new sounds feature a very short balcony-wall reflection—light, close, and dry—without altering the original musical tempo.

The `audio/music.wav` and `audio/ambience.wav` file SHA-256 hashes match V1 identically. `audio/effects-v2-additions.wav` contains only the added sounds; `audio/effects.wav` is the complete SFX track. Together with music and ambience, all are full-length 18-second, 48 kHz stereo float WAVs that sum linearly to reconstruct `audio/mix.wav` (with only floating-point rounding error). The original V1 basis and synthesis source code are archived in `audio/basis/`; the current `source/make_audio.py` performs only an additive local patch without rescoring.

''' + summary + '''
Detailed provenance, notes, cues, hashes, and measurements are in `audio-sources.json`, `audio/cue-manifest.json`, `audio/measurements.json`, and `audio/verification.json`. V1 historical audio provenance notes remain valid; V2 additions are likewise original procedural synthesis within this project, with no external audio sources or new attribution requirements. This does not imply platform Content ID clearance.
''')
    (ROOT/'audio-contract.md').write_text(contract)
    print(json.dumps(dict(mix=str(OUT/'mix.wav'),final_measurement=measured,
        music_sha256_unchanged=verification['music_sha256_unchanged'],
        original_samples_unchanged_outside_new_windows=verification['original_mix_unchanged_outside_new_windows']),indent=2))


if __name__ == '__main__':
    build()
