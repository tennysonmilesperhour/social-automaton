"""Original 12-second, 80 BPM instrumental. No samples, network or synthesis service."""
import array
import math
import random
import sys
import wave

def score(path, key):
    rate = 48000
    audio = [0.] * (12 * rate)
    rng = random.Random(key + 331)
    tau = 2 * math.pi

    def note(at, midi, duration, level, kind='bell'):
        freq = 440 * 2 ** ((midi + key - 69)/12)
        offset = int(at * rate)
        for i in range(min(round(rate * duration), len(audio)-offset)):
            t = i / rate
            p = tau * freq * t
            env = min(1, t*180) * math.exp(-4.8*t/duration) * min(1,(duration-t)*50)
            if kind == 'kick':
                v = math.sin(2*math.pi*(52*t+1.8*(1-math.exp(-55*t))))
            elif kind == 'shaker':
                v = rng.uniform(-1,1) * math.sin(17000*t)
            elif kind == 'bass':
                v = math.sin(p)+.18*math.sin(2*p)
            else:
                v = .74*math.sin(p)+.19*math.sin(p*2.01)+.07*math.sin(3*p)
            audio[offset+i] += level*env*v

    for bar, chord in enumerate([(50,57,64,66,69),(47,54,61,62,66),(43,50,57,59,62),(45,52,59,61,64)]):
        start=3*bar
        for i, pitch in enumerate(chord[1:]):
            note(start+i*.023, pitch, 2.55, .125)
        for beat in [0,1.125,2.25]:
            note(start+beat, chord[0]-12, 1.3, .27, 'bass')
        for beat in [0,1.5,2.625]:
            note(start+beat, 0, .36, .35, 'kick')
        for j in range(8):
            note(start + .375*j + (.02 if j%2 else 0), 0, .092, .042 if j%2 else .022, 'shaker')
        for j in [0.75,1.875,2.25]:
            pitch=rng.choice(chord[2:])+12
            note(start+j, pitch, .84, .19)
            note(start+j+.28, pitch, .7, .045)
    pcm=array.array('h',(int(30500*math.tanh(v*1.45)*min(1,(len(audio)-i)/5000)) for i,v in enumerate(audio)))
    if sys.byteorder != 'little':
        pcm.byteswap()
    with wave.open(str(path),'wb') as out:
        out.setparams((1,2,rate,0,'NONE','not compressed'))
        out.writeframes(pcm.tobytes())
